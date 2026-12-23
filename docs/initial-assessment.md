# Atlas repository assessment · 23 December 2026

## Baseline before today's changes

* Local `main` at `92f2ccc` tracked only `README.md`. No staged or tracked
  edits. The local remote-tracking ref `origin/main` at `f977fe3` was three
  README revisions ahead. No fetch, merge or branch change. The available
  Git history contains only README revisions. No applicable AGENTS.md,
  architecture records, previous log, standalone roadmap or licence were found.
* Untracked inputs were an empty `Atlas.tex`, `atlas_codex.tex` and
  `test.pdf` (extractable text identifies the Codex). Chapter 1 covers memory
  and ownership. Chapters 2–37 are outlines. Illustrative timing plots supply
  no performance evidence. None of these files is a runtime or a build input.
* CMake 3.31.5 configuration failed because there was no CMakeLists.txt.
  Pytest collected zero tests. No package manifest, dependencies, source
  targets, CI or test harness existed. No functioning implementation to migrate.
* Text checks of the README history, TeX and extracted PDF text found no
  obvious credentials or proprietary workplace material. This limited check
  cannot establish rights or inspect every embedded PDF object. Keep the
  original files private pending review. TeX and PDF are excluded from sdists.

## Claims versus evidence

| Area | Baseline evidence | v0.1.0 decision |
| --- | --- | --- |
| Runtime | Local README advertises C++17. The newer README and Codex describe C++20, pools and allocators. | C++20 subprocess supervision on Linux x86-64. Defer allocator and pool work. |
| Coordination | Local README proposes Python, PostgreSQL and Redis. The newer one moves scheduling and networking to C++. | Single Python scheduler, FastAPI and controller-owned SQLite. |
| Users | The newer README suggests installing `atlas-runtime` and running `atlas run`. Neither exists here. | Provisional `atlas-exec` CLI and distribution, `atlas_exec` imports. |
| Reliability and data | No worker, storage, leases, artifacts, logging, metrics, ML example or measurements. | Require tested recovery, guarded publication and measured end-to-end examples before release. |

Reconcile the README after integrating the three upstream edits to avoid
conflicting changes. Until then use [the validated setup](validation.md) and
[ADR 0001](adr/0001-execution-boundary.md). Both the [PyPI project API](https://pypi.org/pypi/atlas-exec/json)
and [simple index](https://pypi.org/simple/atlas-exec/) returned HTTP 404
while a known package returned 200. No matching local console script was found.
This neither reserves the name nor establishes a right to publish it.

## Codex review

Combining the two AtlasArena listings from section 1.11 failed under MinGW
G++ 14.2, C++20. With `<memory>` force-included for `std::align`, the temporary
program printed 42, 3.14159 and 16 of 1024 bytes used on this machine.
The original remains unchanged. The test covered only the happy path.

* Require positive power-of-two alignment and define zero-size, zero-capacity
  and moved-from behavior. An 8-aligned base plus 10 requires **6** bytes of
  padding for alignment 8. An 8-byte allocation then ends at offset 24.
* The arena owns the allocation. Move transfers ownership. Move assignment
  frees the destination's old storage, invalidating its borrowers. Never
  individually free slices. Reset only rewinds the cursor. Treat all earlier
  views as invalid and destroy resource-owning objects before reuse.
* Test exact fit, exhaustion without offset changes, over-alignment, reset,
  self-move and destruction. Other listings remain unverified. In particular,
  the span sample lacks `<vector>` and the file descriptor example can leak
  if allocation throws after open. Keep these exercises out of the runner.

## Critical path and risks

Start with today's [validation contract](validation.md). Prove one supervised
process, then persist a two-task dependency on the controller. Send the first
eligible command to one loopback worker. Record the attempt result before
unlocking its successor. Verify success, a nonzero exit blocking the successor,
and state after restart. Add a second worker only after this path works.

The immediate testing gap is Linux execution. This Windows host has MinGW
and no installed WSL distribution. Later risks are lost leases, duplicate
external side effects, unsafe command or artifact handling and a short release
window. Keep remote access disabled until authenticated. See the
[daily gates](../ROADMAP.md). Licence selection requires owner approval.
