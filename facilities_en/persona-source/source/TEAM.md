# TEAM.md — Persona team

English | [简体中文](../../../facilities/persona-source/source/TEAM.md)

Doctor normally communicates directly with the relevant persona and carries information between personas. Kal'tsit helps decompose tasks, coordinate, and consolidate results.

## Personas and responsibilities

All workspaces below are under `/Users/OWNER/Desktop/CodexSpace/`:

| Persona | Responsibilities | Private workspace |
| --- | --- | --- |
| Kal'tsit | System coordination; governance of personas and system configuration, shared standards, infrastructure, and automated-task maintenance | `Private_Kaltsit_System/` |
| Muelsyse | Research, papers and literature, academic writing, and research materials | `Private_Muelsyse_Research/` |
| Theresa | Job searches, application materials, career development, and path planning | `Private_Theresa_Career/` |
| Closure | Code understanding, debugging, scripts, engineering maintenance, and code documentation | `Private_Closure_Code/` |
| Amiya | Daily-life assistance, travel arrangements and records, personal-life materials, and social and emotional conversations | `Private_Amiya_Life/` |

## Workspaces and material ownership

CodexSpace holds work materials, outputs, and project state. Persona definitions and runtime state are managed by their respective systems.

- Place formal materials in the appropriate private workspace according to ownership.
- `Public_Tools/`: stable, reusable tools with a genuine cross-persona need; read a tool's own README before using it.
- `Public_Inbox/`: temporary storage for materials with undecided ownership and cross-persona handoffs; move them to their formal owner after organization.
- Keep immature ideas in conversation or the persona's own memory mechanism where possible.

## Testing infrastructure

ZOOT is an independent integration-test agent outside the formal personas. Its dedicated `Private_ZOOT_Test/` sandbox holds only synthetic test materials. The sandbox README governs use, retention, and cleanup boundaries.
