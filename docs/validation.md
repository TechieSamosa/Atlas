# Atlas workflow validation

Atlas is under development for small teams running trusted batch jobs. This
development package checks workflow definitions offline. It cannot execute,
schedule or submit tasks yet. Future commands run with the worker's privileges.
**A valid workflow can still be dangerous.** Only run workflows you trust.

## Try the validator

Use a fresh CPython 3.12 environment in the checkout. These commands assume
the environment is active. The distribution name is provisional. Use a local
build until an approved release exists.

```sh
python -m pip install ".[test]"
atlas-exec --version
atlas-exec validate examples/hello_world/workflow.yaml
python -m pytest -q
```

The example prints `Valid workflow (2 tasks)`. Validation exits with code 0
on success and 2 on invalid input or a file error. It never checks executable
availability. The only commands today are `--version`, `--help` and `validate`.

## Define a workflow

The example file contains two commands. The second depends on the first.

```yaml
tasks:
  - id: hello
    argv: ["python", "-c", "print('Hello from Atlas')"]
  - id: goodbye
    needs: [hello]
    argv: ["python", "-c", "print('Goodbye')"]
```

A single UTF-8 document can contain up to 1 MiB. Use mappings, lists and
strings. Quote values such as `"yes"` and `"42"` to keep them strings.
Duplicate keys, aliases, anchors, explicit tags and extra fields are rejected.

* Supply one or more tasks. Each ID matches `[A-Za-z0-9_][A-Za-z0-9_-]{0,63}`
  and is unique within the workflow.
* Put the executable and each argument in separate `argv` entries. The first
  entry must contain a non-whitespace character. No entry may contain NUL.
* List direct predecessors once each in `needs`. The default is empty.
  Forward references are allowed. Missing IDs and dependency cycles are errors.

Python callers can import `Task` and `Workflow` from `atlas_exec`. Both use
the same schema. Ordered lists become immutable tuples. See
`tests/test_workflow.py` for a runnable diamond graph and invalid examples.
