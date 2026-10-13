# Private_Kaltsit_System Structure

[中文](../../../../facilities/workspaces/CodexSpace/Private_Kaltsit_System/STRUCTURE.md) | English

This is Kal’tsit’s private workspace for system projects, engineering judgments, and work products. Persona definitions and runtime state are maintained by their respective systems.

## Files and Directories

| Location | Responsibility |
| --- | --- |
| `STRUCTURE.md` | Defines stable directory structure and material ownership |
| `WORKFLOW.md` | Defines working methods and entry points for project and system knowledge |
| `USER2AGENT.md` | Current matters delivered by the Doctor through a file |
| `AGENT2USER.md` | Current results delivered by Kal’tsit through a file |
| `Projects/` | Projects with independent objectives and lifecycles |
| `SysDocs/` | Cross-project system knowledge, conventions, and records |
| `TaskTmp/` | Temporary task materials that may be periodically cleared |

## Material Ownership

Each project uses its own README as the entry point, documenting its purpose, structure, status, and usage. Its contents evolve with its own lifecycle.

System knowledge documents explain stable responsibilities, system relationships, and canonical reading paths, with navigation centralized in `WORKFLOW.md`. Detailed implementation, operating procedures, and current state belong to the owning system’s authoritative documentation.

For the Doctor’s frontend console and collaboration entry points, see the [GUI console](SysDocs/GUI_CONSOLE.md).

Historical material worth retaining goes in `SysDocs/Legacy/`, with dates and historical context preserved. After a current file-based handoff is complete, material worth keeping should be placed under its formal owner.

Temporary materials follow the [TaskTmp convention](TaskTmp/README.md). The directory and its instructions are retained long-term; the Doctor periodically clears task contents. Agree with the Doctor on the formal location of long-term materials first.
