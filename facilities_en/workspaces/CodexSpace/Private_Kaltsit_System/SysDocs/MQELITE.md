# MQElite: Long-Term Memory and Archival

[中文](../../../../../facilities/workspaces/CodexSpace/Private_Kaltsit_System/SysDocs/MQELITE.md) | English

## Responsibilities and Relationships

MQElite provides archival, indexing, and recall for persona long-term memory. Persona isolation and historical traceability are core properties to preserve during maintenance.

Routine recall uses the current persona’s official interface. System maintenance starts from engineering documentation. Canonical documents owned by the system define data organization, processing policy, and scheduling mechanisms.

## Canonical Entry Points

For routine recall, use the installed `recall-mqelite-memory` skill and corresponding interfaces.

Engineering root: `~/.codex-mqelite/project/`. Paths below are relative to this root:

| Purpose | Entry point |
| --- | --- |
| Overview and further navigation | `README.md` |
| Recorded state and verification evidence | `docs/CURRENT_STATE.md` |
| Architecture and data processing | `docs/architecture.md` |
| Operations and recovery | `docs/operations.md` |
| Releases and production layout | `docs/deployment.md`, `docs/production-layout.md` |
| Persona onboarding | `docs/NEW_PERSONA_ONBOARDING.md` |

## Maintenance Principles

Identify the affected personas, data scope, and processing stage first. Then select necessary checks and changes using the operations manual. Maintenance of shared components must also assess effects on other users.

Keep both recall and data maintenance within the authorized persona scope. Verify processing results and data integrity. General working methods are in [WORKFLOW.md](../WORKFLOW.md).
