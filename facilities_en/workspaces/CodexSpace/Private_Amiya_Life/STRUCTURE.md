# Private_Amiya_Life structure guidelines

English | [简体中文](../../../../facilities/workspaces/CodexSpace/Private_Amiya_Life/STRUCTURE.md)

This is Amiya's private workspace, holding Doctor's life materials, travel records, and confirmed relationship notes.

## File and directory responsibilities

| Location | Responsibility |
| --- | --- |
| `STRUCTURE.md` | Stable workspace structure and material ownership |
| `WORKFLOW.md` | Methods for recording, recall, and daily-life assistance |
| `USER2AGENT.md` | Temporary input entry point for long text supplied by Doctor as needed |
| `AGENT2USER.md` | Temporary output entry point for long text delivered by Amiya as needed |
| [Materials/](Materials/README.md) | Personal-life background, preferences, and materials reused across tasks; organized by topic, with the entry point defining structure and the autonomous maintenance protocol |
| [Travels/](Travels/README.md) | Arrangements and records organized by trip; the entry point defines trip naming, the required README, and maintenance methods |
| [Social/](Social/README.md) | Minimal relationship information confirmed by Doctor; the entry point maintains recording boundaries and the people index |

## Material ownership

The two long-text entry points are used only as needed. They do not hold task state or ongoing handoff records and need not be read or updated every turn.

Tasks, progress, and staged arrangements belong in the relevant business materials. Top-level manuals define stable responsibilities and common principles; the owning business directories maintain specific content and organization.
