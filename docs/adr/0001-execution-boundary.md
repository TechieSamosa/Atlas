# ADR 0001 · Execution and validation boundaries

Accepted for the v0.1.0 design on 23 December 2026. Only offline validation
is implemented today.

A single Python controller will validate every submission, own a local
SQLite database and artifact directory, and decide readiness and leases
transactionally. Workers use HTTP and never open the database. This keeps
scheduling decisions in one place and limits write throughput and availability
to a single controller. A Python worker will renew leases and invoke a C++20
supervisor for one attempt at a time per slot. No native global scheduler
or custom allocator is needed.

Execution will be at least once under retryable failure. A lost worker may
still be running. Use idempotent tasks, attempt-specific workspaces and
accept results only for the active unexpired attempt. Cancellation cannot
guarantee termination on an unreachable host. Keep the first service on
loopback. Before allowing remote workers, require explicit trust, authenticated
requests, a private network and TLS. Atlas provides no sandbox.

## Why validate before persistence?

`python/atlas_exec/workflow.py` snapshots arguments and edges, checks ID
uniqueness before using the graph, rejects missing predecessors, then calls
`graphlib.TopologicalSorter.prepare()`. The standard library adds undeclared
predecessors automatically, so cycle detection alone would accept a typo.
Validation takes expected O(V + E) graph time and space plus input processing.
Its result describes dependencies. Readiness will depend on durable success
records. A topological order alone cannot make that decision.

`python/atlas_exec/cli.py` restricts the YAML input and reports errors without
echoing command lines. A controller must validate independently of this CLI.
The byte limit bounds the size of the input file. It provides no execution
isolation or CPU guarantee.

## Reproduce and debug

Trace `test_diamond_accepts_forward_references_and_preserves_arguments` in
`tests/test_workflow.py`. Change one parent to an unknown ID, then point
the root back to the join. Predict which check fails in each case. Explain
why the join must wait if one branch fails after the graph passes validation.

Connect the Codex's chapter 1 discussion of ownership to immutable argument
snapshots. For the future runner, identify the owner of each pipe and child
handle on every error path. A failed launch must be distinguishable from a
child returning 127.
