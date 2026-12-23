import argparse
from importlib.metadata import version
from pathlib import Path

import yaml
from pydantic import ValidationError

from .workflow import Workflow

MAX_BYTES = 1024 * 1024


class _WorkflowLoader(yaml.SafeLoader):
    """Accept only the three YAML types used by the workflow schema."""

    def compose_node(self, parent, index):
        event = self.peek_event()
        if event.anchor is not None or event.tag is not None:
            raise yaml.YAMLError("anchors, aliases and explicit tags are unsupported")
        node = super().compose_node(parent, index)
        if node.tag not in ("tag:yaml.org,2002:map", "tag:yaml.org,2002:seq",
                            "tag:yaml.org,2002:str"):
            raise yaml.YAMLError("unsupported YAML type")
        return node

    def construct_mapping(self, node, deep=False):
        mapping = super().construct_mapping(node, deep)
        if len(mapping) != len(node.value):
            raise yaml.YAMLError("duplicate key")
        return mapping


def read_workflow(path: Path) -> Workflow:
    with path.open("rb") as stream:
        data = stream.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES:
        raise ValueError("workflow exceeds 1 MiB")
    try:
        document = yaml.load(data.decode("utf-8"), Loader=_WorkflowLoader)
    except (yaml.YAMLError, UnicodeError, RecursionError, ValueError) as exc:
        # Parser diagnostics can include command arguments from the input.
        raise ValueError("invalid YAML (use unique keys, lists and quoted strings)") from exc
    try:
        return Workflow.model_validate(document)
    except ValidationError as exc:
        error = exc.errors(include_input=False)[0]
        location = ".".join(
            str(key) if isinstance(key, int) or key in ("tasks", "id", "argv", "needs") else "?"
            for key in error["loc"]
        ) or "workflow"
        raise ValueError(f"{location!r} - {error['msg']}") from exc


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="atlas-exec", allow_abbrev=False)
    parser.add_argument("--version", action="version", version=f"%(prog)s {version('atlas-exec')}")
    commands = parser.add_subparsers(required=True)
    validate = commands.add_parser("validate", help="check a YAML workflow without executing it")
    validate.add_argument("workflow", type=Path)
    args = parser.parse_args(argv)
    try:
        workflow = read_workflow(args.workflow)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(f"Valid workflow ({len(workflow.tasks)} tasks)")
    return 0
