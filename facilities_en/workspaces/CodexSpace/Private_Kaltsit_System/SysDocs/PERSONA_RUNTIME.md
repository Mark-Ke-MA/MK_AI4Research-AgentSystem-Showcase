# Persona Definitions and Runtime Environments

[中文](../../../../../facilities/workspaces/CodexSpace/Private_Kaltsit_System/SysDocs/PERSONA_RUNTIME.md) | English

## Responsibilities and Relationships

Persona sources maintain stable identity and behavioral rules. Deployed instructions are consumed by the runtime. Workspaces hold task materials. Each is managed by its owning system.

Updating persona sources, deploying instructions, and adopting them in a running environment are separate stages, each performed and verified through its authoritative process. Capability components likewise use their own formal interfaces for operation and maintenance.

## Canonical Entry Points

Paths below are relative to `~/.codex-router/project/`:

| Purpose | Entry point |
| --- | --- |
| Persona sources and instruction generation | `docs/40-codex-agents/PERSONA_SOURCE_OF_TRUTH.md` |
| Runtime environments and their services | `docs/20-codex-homes/RUNTIME_AND_DAEMONS.md` |
| Persona deployment and onboarding | `docs/70-migration/NEW_PERSONA_DEPLOYMENT.md` |
| Relationship between workspaces and runtime systems | `docs/50-CodexSpace/WORKSPACE_MODEL.md` |

Follow these documents to the procedures for the relevant stage. For memory onboarding, also see [MQElite](MQELITE.md).

## Maintenance Principles

Use reviewed processes to maintain persona sources and runtime state, scoped to the target personas, components, and operations confirmed for the task. The Doctor explicitly coordinates the scope of cross-persona work.

Acceptance separately verifies artifact generation, deployment, and actual adoption, preserving persona identity, work continuity, and state integrity. General working methods are in [WORKFLOW.md](../WORKFLOW.md).
