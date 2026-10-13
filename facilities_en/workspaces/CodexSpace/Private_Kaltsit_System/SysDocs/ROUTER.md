# Router: Routing and Service Maintenance

[中文](../../../../../facilities/workspaces/CodexSpace/Private_Kaltsit_System/SysDocs/ROUTER.md) | English

## Responsibilities and Relationships

Router coordinates routing between persona runtimes and interaction entry points, and manages session continuity and the lifecycle of related services.

During maintenance, distinguish engineering source, release artifacts, and actual runtime state. Router’s canonical documentation governs each and the processes connecting them.

## Canonical Entry Points

Engineering root: `~/.codex-router/project/`. Paths below are relative to this root:

| Purpose | Entry point |
| --- | --- |
| Overview and further navigation | `README.md`, `docs/README.md` |
| Recorded state and verification evidence | `docs/00-governance/CURRENT_STATE.md` |
| Usage and owner operations | `OWNER_AND_AGENT_GUIDE.md` |
| Service maintenance and recovery | `docs/60-operations/SERVICE_LIFECYCLE.md` |
| Development and releases | `docs/60-operations/DEVELOPMENT_AND_RELEASE.md` |

## Maintenance Principles

Locate problems through task-relevant documents and necessary read-only observations. Follow the current operations manual to handle continuity, service dependencies, verification of activation, and recovery during changes.

The Doctor controls main lifecycle operations through the owner entry point. Other actions follow task authorization. General working methods are in [WORKFLOW.md](../WORKFLOW.md).
