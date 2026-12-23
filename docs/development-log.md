# Atlas development log

## 23 December 2026 · Offline validation

**Starting point.** No runtime, manifest, tests or prior log. See the
[initial assessment](initial-assessment.md) for branch history, baseline
failures, Codex review and release risks.

| Proposed review unit | Acceptance and outcome |
| --- | --- |
| `docs: audit Atlas and set the January execution milestones` | Compared both README versions and the Codex to the tree. Recorded the execution boundary, blockers and [daily backlog](../ROADMAP.md). |
| `feat: validate immutable task definitions and DAGs` | A forward-referenced diamond and a 2,000-task chain pass. Invalid commands, duplicate IDs or edges, unknown dependencies and cycles fail. |
| `feat: package offline YAML validation and test the installed CLI` | Development wheel exposes version and validation. Example succeeds without launching tasks. Malformed input returns exit 2. Added Linux CI configuration. |

**Checks.** Windows x86-64, CPython 3.12.8, scikit-build-core 0.12.2,
Pydantic 2.14.4, PyYAML 6.0.5 and pytest 9.2.0 for the isolated uv run.
Built a source distribution, then a pure Python wheel from it. Inspected
both archives. Installed the wheel outside the repository, verified the
import under the new environment's site-packages with Python isolated mode
and checked dependencies. The console script reported `0.1.0.dev0` and
validated the example's two tasks. All 34 tests passed in both the editable
and wheel environments. Repeating the [pip instructions](validation.md) in
a third environment also passed all 34 tests. Linux CI has yet to run.

**What changed during testing.** One negative test initially failed because
Pydantic converted an unordered set into an argument tuple. Explicit list
conversion and strict typing now preserve order and reject sets and bytes.
The cost is a small schema adapter and a restricted YAML loader. Graph
validation uses the standard library and linear graph storage. Python 3.12
is the only tested minor version. Revisit the range with CI evidence.

**Next session.** Establish a Linux x86-64 build and CTest path. Supervise
one argv-based child and distinguish launch errors from child exit codes.
Reconcile upstream documentation before rewriting the README. Keep the
original Codex files untouched. No licence has been selected or release
approved.

**Study prompts.** Why would a topological sorter accept a misspelled
predecessor? Why does a successful validation say nothing about whether a
join can run now? Draw which process owns each end of a pipe and explain
when a reader can observe EOF.
