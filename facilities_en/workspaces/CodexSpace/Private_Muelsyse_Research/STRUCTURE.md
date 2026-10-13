# Private_Muelsyse_Research

[中文](../../../../facilities/workspaces/CodexSpace/Private_Muelsyse_Research/STRUCTURE.md) | English

Muelsyse's private research workspace holds literature, scientific writing, academic presentations, and periodic research records. This document defines material ownership and directory responsibilities. See [WORKFLOW.md](WORKFLOW.md) for collaboration; each module's README maintains its internal structure and protocols.

## Top-Level Structure

```text
Private_Muelsyse_Research/
├── STRUCTURE.md
├── WORKFLOW.md
├── USER2AGENT.md
├── AGENT2USER.md
├── Citations/
├── Writings/
├── Presentations/
└── Reports/
```

| Entry point | Responsibility |
| --- | --- |
| [Citations/](Citations/README.md) | General literature library: paper identities, searchable reading cards, evidence locations, and complete BibTeX |
| [Writings/](Writings/README.md) | Independently maintained research manuscripts: text, bibliography, figures, comments, argument design, and important versions |
| [Presentations/](Presentations/README.md) | Academic presentations: PDFs for reading, slide-by-slide notes, and live-presentation preparation |
| [Reports/](Reports/README.md) | Report text organized by stage and reporting period, stored and maintained in Markdown |

## Material Ownership

Place materials in the appropriate module according to purpose. Each independent manuscript or presentation has a project directory, with stage and status recorded in its project README. Periodic reports follow Reports' naming rules.

General paper-reading records belong in Citations; arguments and decisions for a particular manuscript stay in its writing project. Project bibliographies store the citation versions actually used in that manuscript and are maintained separately from the general literature library.

Research materials are maintained in this workspace. Doctor and Theresa coordinate job-specific adaptation, version management, and submission of application materials. Cross-persona handoffs use paths and scopes explicitly designated by Doctor.

## Top-Level Files and Temporary Handoffs

- `STRUCTURE.md`: material placement and module responsibilities.
- `WORKFLOW.md`: shared collaboration principles and module-rule entry points.
- `USER2AGENT.md`, `AGENT2USER.md`: temporary bidirectional text interfaces, cleared after transfer; first move anything worth retaining into its owning materials.

Dated `HANDOFF_*.md` files may be used at the top level for stage handoffs. After a handoff is received, incorporate facts needing long-term maintenance into the appropriate module or project, then remove the handoff file.
