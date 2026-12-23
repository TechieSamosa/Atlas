"""Workflow definitions shared by the CLI and future controller."""

from graphlib import CycleError, TopologicalSorter
from typing import Annotated, Self, TypeVar

from pydantic import BaseModel, BeforeValidator, ConfigDict, Field, StringConstraints, model_validator

TaskId = Annotated[str, StringConstraints(pattern=r"^[A-Za-z0-9_][A-Za-z0-9_-]{0,63}$")]
T = TypeVar("T")
# Copy YAML/Python lists into immutable tuples. Strict mode rejects unordered
# collections, so a set can never accidentally choose the executable.
Ordered = Annotated[
    tuple[T, ...], BeforeValidator(lambda value: tuple(value) if isinstance(value, list) else value)
]


class Task(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True, strict=True)

    id: TaskId
    argv: Ordered[str] = Field(min_length=1)
    needs: Ordered[TaskId] = ()

    @model_validator(mode="after")
    def validate_command(self) -> Self:
        if not self.argv[0].strip() or any("\0" in arg for arg in self.argv):
            raise ValueError("expected a nonblank executable and NUL-free arguments")
        if len(set(self.needs)) != len(self.needs):
            raise ValueError("duplicate dependency")
        return self


class Workflow(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True, strict=True)

    tasks: Ordered[Task] = Field(min_length=1)

    @model_validator(mode="after")
    def validate_graph(self) -> Self:
        graph = {task.id: task.needs for task in self.tasks}
        if len(graph) != len(self.tasks):
            raise ValueError("duplicate task id")
        # TopologicalSorter silently creates nodes for unknown predecessors.
        for task in self.tasks:
            for parent in task.needs:
                if parent not in graph:
                    raise ValueError(f"task {task.id} needs unknown task {parent}")
        try:
            TopologicalSorter(graph).prepare()
        except CycleError as exc:
            raise ValueError("dependency cycle") from exc
        return self
