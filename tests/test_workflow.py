import pytest
from pydantic import ValidationError

from atlas_exec import Task, Workflow


def test_diamond_accepts_forward_references_and_preserves_arguments():
    argv = ["python", "-c", "print('a b')", "", "$HOME", "&&"]
    workflow = Workflow(tasks=[
        Task(id="join", argv=argv, needs=["left", "right"]),
        Task(id="left", argv=argv, needs=["root"]),
        Task(id="right", argv=argv, needs=["root"]),
        Task(id="root", argv=argv),
    ])
    expected = tuple(argv)
    argv.clear()
    assert workflow.tasks[0].argv == expected
    with pytest.raises(ValidationError):
        workflow.tasks[0].id = "changed"


@pytest.mark.parametrize(("edges", "message"), [
    ([], "at least 1"),
    ([("a", []), ("a", [])], "duplicate task"),
    ([("a", ["b"])], "unknown task b"),
    ([("a", ["b", "b"]), ("b", [])], "duplicate dependency"),
    ([("a", ["a"])], "cycle"),
    ([("root", []), ("a", ["b"]), ("b", ["a"])], "cycle"),
])
def test_invalid_graph(edges, message):
    with pytest.raises(ValidationError, match=message):
        Workflow(tasks=[dict(id=name, argv=["x"], needs=parents) for name, parents in edges])


def test_chain_longer_than_python_recursion_limit():
    tasks = [Task(id=str(i), argv=["x"], needs=[str(i - 1)] if i else []) for i in range(2000)]
    assert len(Workflow(tasks=tasks).tasks) == 2000


@pytest.mark.parametrize("overrides", [
    {"id": "../path"}, {"id": ""}, {"argv": []}, {"argv": "echo unsafe"},
    {"argv": [" "]}, {"argv": ["x", "bad\0arg"]}, {"argv": ["x", 2]},
    {"argv": {"python", "script"}}, {"argv": [b"x"]}, {"argv": ["x"], "shell": True},
])
def test_malformed_task(overrides):
    with pytest.raises(ValidationError):
        Task.model_validate({"id": "a", "argv": ["x"]} | overrides)
