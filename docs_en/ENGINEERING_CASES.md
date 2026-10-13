# Three Engineering Cases

[中文](../docs/ENGINEERING_CASES.md) | English

## 1. Maintaining Session Continuity Across Entry Points

**Problem.** The user works through both a native GUI and messaging clients, wanting continuous context without multiple app-servers contending for the same runtime state.

**Decision.** Use one canonical app-server per persona. Bind the message bridge to a protected main, and handle independent tasks in the native UI. Persist authenticated input, execution, and reply delivery separately. A timeout does not mean an external action did not happen; uncertain states need explicit handling.

**Implementation evidence.** Router’s architecture, state-machine, and main epoch-history documentation describes the queue/outbox, turn correlation, GUI activity leases, and generation-based identification of main. The companion Router repository retains relevant code and isolated tests.

**Recovery judgment.** Treat authentication failures separately from session identity. After restoring authentication and service readiness, verify the existing session first. A connection failure alone does not justify rotating main or pairing again. This account retains the recovery principle while omitting the incident history of private devices.

**Limitations.** Native inputs bypass Router’s queue, and owner rotation still requires input coordination. This does not demonstrate end-to-end exactly-once behavior across all clients or continuous availability.

## 2. Faithfully Preserving Interrupted Conversations and Main Rotations

**Problem.** Long-running tasks may encounter interruption, steering, restarts, or main-generation boundaries. Assuming every assistant output has a completion timestamp can lose evidence or invent timestamp precision.

**Decision.** Use canonical persisted turns and authoritative Router epoch intervals. Retain untimed text for the observed “interrupted without completion time” form, while strictly validating timestamps for ordinary terminal states. Recall precision follows source precision.

**Implementation evidence.** MQElite lifecycle documentation distinguishes stable user evidence in active turns, terminal-state extraction, interrupted outputs without timestamps, day boundaries, and source coverage. The writer deterministically reconciles canonical L2 and rebuildable indexes.

**Historical acceptance scope.** Prior acceptance covers synthetic lifecycle probes, isolated canaries, owner-reviewed archive repairs, idempotent reruns and subsequent recall, and extraction on both sides of main rotation. Public materials omit private timelines and real conversations.

**Limitations.** This is deterministic retention and lexical retrieval of eligible visible conversation text. It is not a lossless backup of all tools, media, or runtime content, nor semantic memory, model training, or a measured improvement in intelligence.

## 3. Establishing an Exit Mechanism for Finished Sessions

**Problem.** Archiving in the UI is insufficient grounds for deletion: retained forks may reference ancestors, memory writing may still need an old main, and uncertain deletions must not be blindly retried.

**Decision.** Maintain a ledger of when archives are first observed, apply a grace period (72 hours in the public model), group internal subagents with their parent session, and order deletion by references. Retained groups protect referenced ancestors. Current main, activity, unknown history, and insufficient memory coverage continue to block deletion.

**Implementation evidence.** The [extracted Cleanup model](../facilities/cleanup/cleanup/model.py) constructs the reference graph and ordering. Original tests cover grace-period boundaries, re-archiving, reference chains, cycles, active child sessions, failures, and pre-execution rechecks. A production adapter separately persists pending operations and calls the deletion protocol; it is not included in this pure-model extract.

**Operational meaning.** The grace period begins when a scan first observes the archive. After expiry, deletion still waits for another scan. First-observation time and user-action time are different facts. Scan frequency is a deployment parameter; this edition does not disclose private schedules.

**Limitations.** Zero candidates can be the correct protective result. Unknown historical identities require an owner decision, not guesses based on titles. Public tests do not delete real sessions.

## Design Evolution

Persona sources, runtimes, and workspaces were separated first, followed by persistent routing and main epoch history. Archival preserves evidence according to those lifecycle boundaries; backup and cleanup coordinate through a shared lock; a restricted observation protocol supports independent diagnostics.

This account retains the dependencies between design choices. Private deployment and incident dates are not published with the showcase, and it does not establish who implemented each line of code.
