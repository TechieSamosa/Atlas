# Atlas v0.1.0 · Target 20 January 2027

[Assessment](docs/initial-assessment.md) · [Development log](docs/development-log.md) · [Current CLI](docs/validation.md)

Work in dependency order. Each day pairs an implementation with a testable
outcome. Dates are targets. Preserve correctness, safety and reproducibility
if the schedule slips. No automatic publication.

| Date | Priority work | Evidence required |
| --- | --- | --- |
| 23 Dec 2026 | Audit, Python package and offline DAG validation | Done locally. Clean wheel and 34 tests passed on CPython 3.12.8. Linux pending. |
| 24 Dec | CMake, C++20 Linux launch and wait | CTest checks literal argv, missing executable, exit 0 versus 127 and reaping. |
| 25 Dec | Bounded concurrent stdout and stderr, elapsed time | Flood both streams without deadlock. Distinguish truncation and failure. |
| 26 Dec | Timeout and cancellation of process groups | Kill a stubborn child and descendant, reap and check resource cleanup with sanitizers. |
| 27 Dec | Install runner in platform wheel and call from Python | Fresh Linux x86-64 install returns a structured result. Reconcile README with upstream. |
| 28 Dec | SQLite migration, workflow, edges and transition history | Atomic insert and rollback, foreign keys and reopen tests. |
| 29 Dec | Loopback FastAPI submission and status, Python client | Persist only valid workflows. Test malformed requests and bind defaults. |
| 30 Dec | Durable readiness, failure propagation and attempt IDs | Diamond join waits for both successes. Failed prerequisites block descendants. |
| 31 Dec | Register one worker, claim with a lease, report completion | Worker uses HTTP only. Reject stale or mismatched results transactionally. |
| 1 Jan 2027 | Connect worker to native supervisor | Two-task local workflow succeeds. Failed first task blocks second. |
| 2 Jan | CLI serve, worker, submit, status and local quickstart | Run from an installed wheel, inspect results, stop all processes. |
| 3 Jan | Worker capacity and capabilities | Race two workers for one task and run independent tasks concurrently. |
| 4 Jan | Heartbeats and renewal | Simulated clock separates worker liveness from lease ownership. |
| 5 Jan | Expiry and bounded retry | Interrupt a worker. Check recovery, exhaustion and late duplicate rejection. |
| 6 Jan | Restart and cancellation | Reopen during a lease and race cancel against success without terminal regression. |
| 7 Jan | Explicit remote trust, authentication, TLS guidance | Fail closed on missing or invalid credentials. Test redaction and unsafe binds. |
| 8 Jan | CLI workers, cancel, logs, doctor and metrics | Inspect queue, attempts, duration, retries and failures under interruption. |
| 9 Jan | Controller artifact storage and metadata | Enforce limits, reject traversal and symlinks, verify SHA-256 and publish atomically. |
| 10 Jan | Upload, download, references and artifacts CLI | Separate filesystems, corrupted transfer and stale publication tests. |
| 11 Jan | Optional seeded ETL, validation, partitions and Parquet | Record versions and fingerprints. Check split isolation and train-only fitting. |
| 12 Jan | Baseline and parallel CPU experiments | Select by validation, evaluate once on held-out data and retrieve model and metrics. |
| 13 Jan | One and multiple worker demonstrations, benchmark harness | Replay with worker interruption. Retain real outputs and recovery timing. |
| 14 Jan | Native sdist and wheel hardening | Clean Linux install outside checkout, inspect libraries, run CI and quickstart. |
| 15 Jan | Security, dependency, licence and naming review | Negative tests, owner-approved licence and rechecked name before release. |
| 16 Jan | Repeated sequential, process pool and Atlas comparisons | Raw timings, resource use and overhead at 1/2/4 workers. Label topology and hardware. |
| 17 Jan | Candidate, reference docs, tutorials and troubleshooting | Rerun documented examples and review limitations. Request independent feedback. |
| 18 Jan | Validate candidate and packaging | Full suite, failure injection, fresh install and TestPyPI only with explicit approval. |
| 19 Jan | Fix blockers and repeat gates | Record evidence, feedback, unresolved risks and explicit go/no-go decision. |
| 20 Jan | Conditional release | Only after all gates and explicit authorization for each public action. Verify public install. |

If any gate fails, record the blocker and keep the build private. No HA,
custom allocator, consensus, GPU scheduling or dashboard on the critical path.
