# Development Responsibilities and Engineering Scope

[中文](../docs/CONTRIBUTIONS.md) | English

The project uses human–AI collaborative development. The owner defines requirements, chooses architectural tradeoffs, guides AI-assisted implementation, reviews behavior, performs owner-only deployment and recovery operations, and iterates through daily use.

AI assistants contribute code, tests, documentation, and diagnostics. The source code is a collaborative result, not a claim that a human wrote every line manually.

| Capability | Verifiable evidence | Accurate scope |
| --- | --- | --- |
| Agent runtime integration | [Architecture](ARCHITECTURE.md), Router queue and history, separation of persona runtimes | Custom infrastructure around an upstream runtime |
| Stateful failure handling | [Cases 1 and 2](ENGINEERING_CASES.md), persisted uncertain states, interruption semantics | Single-host persistence and lifecycle engineering, not distributed consensus |
| Data lifecycle | Canonical L2 and derived indexes, archive generations, [Cleanup](../facilities_en/cleanup/README.md) | Retention of eligible visible text within explicit coverage boundaries and bounded lexical recall |
| Permission and operational boundaries | [Permissions](../facilities_en/permissions/README.md), [Observer](../facilities_en/observer/README.md) | Owner-controlled capability boundaries on a host with a shared login |
| Testing and diagnostics | Synthetic tests, historical operational acceptance, staged releases, recovery cases | Verification with explicit scope and dates, without invented reliability metrics |
| Resource coordination | Shared maintenance lock, bounded state, and retention policies | Local coordination, not cluster quotas, scaling, or preemption |
