from importlib.metadata import version
from pathlib import Path

import pytest

from atlas_exec.cli import MAX_BYTES, main

EXAMPLE = Path(__file__).resolve().parents[1] / "examples/hello_world/workflow.yaml"


def test_version(capsys):
    with pytest.raises(SystemExit) as result:
        main(["--version"])
    assert result.value.code == 0
    assert capsys.readouterr().out.strip() == f"atlas-exec {version('atlas-exec')}"


def test_validate_example(capsys):
    assert main(["validate", str(EXAMPLE)]) == 0
    assert capsys.readouterr().out == "Valid workflow (2 tasks)\n"


def test_validate_never_launches_commands(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    path = tmp_path / "check.yaml"
    path.write_text("""tasks:
  - id: marker
    argv: ["python", "-c", "from pathlib import Path; Path('marker').touch()"]
""", encoding="utf-8")
    assert main(["validate", str(path)]) == 0
    assert not (tmp_path / "marker").exists()


@pytest.mark.parametrize("data", [
    b"", b"\xff", b"tasks: [hidden-value", b"tasks: []\ntasks: [{id: a, argv: [x]}]",
    b"tasks: [{id: a, argv: [x], argv: [y]}]",
    b"tasks: [{id: a, argv: [2]}]", b"tasks: &loop [*loop]",
    b"tasks: [{id: a, argv: [x], extra: hidden-value}]",
    b"tasks: [{id: a, argv: [x], hidden-value: extra}]",
    b"!!python/object/apply:os.system ['hidden-value']",
    b"tasks: [{id: a, argv: [x], needs: [a]}]",
    b"---\ntasks: []\n---\ntasks: []",
])
def test_reject_invalid_yaml_or_schema(data, tmp_path, capsys):
    path = tmp_path / "bad.yaml"
    path.write_bytes(data)
    with pytest.raises(SystemExit) as result:
        main(["validate", str(path)])
    assert result.value.code == 2
    error = capsys.readouterr().err
    assert "error:" in error
    assert "hidden-value" not in error


def test_missing_and_oversized_file(tmp_path, capsys):
    path = tmp_path / "workflow.yaml"
    with pytest.raises(SystemExit, match="2"):
        main(["validate", str(path)])
    path.write_bytes(EXAMPLE.read_bytes() + b" " * MAX_BYTES)
    with pytest.raises(SystemExit, match="2"):
        main(["validate", str(path)])
    assert "1 MiB" in capsys.readouterr().err
