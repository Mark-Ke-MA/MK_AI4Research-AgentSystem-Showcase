# Private_Theresa_Career — Workspace Map

[中文](../../../../facilities/workspaces/CodexSpace/Private_Theresa_Career/STRUCTURE.md) | **English**

This file defines stable information ownership; [WORKFLOW.md](WORKFLOW.md) defines reading and maintenance protocols. Specific entries, subdirectories, versions, and current status are maintained by their owning directories.

## Top-Level Structure

```text
Private_Theresa_Career/
├── STRUCTURE.md
├── WORKFLOW.md
├── plan.md
├── USER2AGENT.md
├── AGENT2USER.md
├── Materials/
│   ├── Experiences/
│   ├── Research/
│   └── Phrasing/
├── Writings/
├── Jobs/
├── Website/
└── Life/
```

## Information Ownership

| Location | Responsibility |
| --- | --- |
| `plan.md` | Current phase, sequence of near-term actions, pending items, and constraints affecting arrangements |
| `USER2AGENT.md` / `AGENT2USER.md` | One-off handoffs, cleared after incorporation |
| `Materials/Experiences/` | The Doctor's identity, education and career experience, personal contributions, status of results, and supporting evidence |
| `Materials/Research/` | Scientific content, research context, evidence boundaries, and original sources |
| `Materials/Phrasing/` | Downstream expressions of experience facts, reusable for forms and wording |
| `Writings/` | Reusable general-purpose documents and their corresponding outputs |
| `Jobs/` | Opportunity searches, assessments, contact, application coordination, role-specific writing, and submission records |
| `Website/` | Personal website project |
| `Life/` | Everyday affairs and private projects outside the career focus |

Materials holds the canonical information about the Doctor's academic and career profile. Restore context starting with Experiences, then enter Research for scientific questions; use Phrasing for expression tasks. The Doctor retains supporting documents and supplies them when a specific application requires them.

Complete documents in Writings and Jobs derive from Materials. Publicly released and submitted artifacts preserve their respective purposes and version relationships.

## Local Entry Points

Each directory requiring work across multiple files maintains a short entry point describing current contents, editing locations, and necessary links. An entry point changes only with its own content; root files record responsibilities rather than enumerating subprojects.

- Experiences, Research, and Phrasing under Materials each use `0-INDEX.md` as their entry point; the experience timeline is `Experiences/0-TIMELINE.md`.
- Writings identifies the current text, output, and review status within each document's directory.
- Jobs is organized by track. Track entry points locate strategy, search sources, and opportunity indexes; individual opportunity records contain details and application materials.
- Website and Life maintain their own internal organization and are read only for related tasks.

## Internal Jobs Protocol

The following categories are neutral examples for the public showcase; they do not indicate personal job-search directions or regions.

```text
Jobs/
├── References/             Application scheduling and referee coordination
├── Category_A/             A: Example category A
├── Category_B/             B: Example category B
├── Category_C/             C: Example category C
└── Category_D/             D: Example category D
```

Each track uses the following file responsibilities:

| File | Responsibility |
| --- | --- |
| `tracker.md` | Short opportunity index, priorities, status summaries, and detail entry points |
| `strategy.md` | Principles for screening, contacting, and progressing this track |
| `sources.md` | Search sources and the scope, date, and results of the latest scan |
| `guide.md` | Role systems and terminology of lasting reference value, created as needed |

Entries requiring independent maintenance use `<category>_P<priority>-<action-batch>_<name>/`. Organize each entry by the responsibilities below, creating files and subdirectories as actual content requires:

```text
entry/
├── tracker.md             Current status, requirements, assessment, next steps, and key events
├── research.md            Longer institutional/research-fit analysis, split out as needed
├── sources/               Job description, official templates, and necessary original material
├── writing/               Writing, source material, and outputs specific to this application
└── submitted/<date>/      Files actually submitted on that occasion and the submission record
```

`tracker.md` is the entry point and links to other material. An institution may initially be maintained as an entry; if multiple actual applications arise, create separate application subdirectories within it using the same responsibilities and sharing the institutional background.

This structure defines predictable reading and writing locations. New entries, materials, or local fields update only their owning entry points.

## Application and Referee Coordination

`Jobs/References/applications.xlsx` is the canonical spreadsheet maintained by Theresa.

Opportunities still under observation remain in their corresponding trackers. Once they enter the application queue, scheduling, actual submission dates, and referee-coordination status are centralized in the workbook. Opportunity trackers cover role requirements, application decisions, overall progress, and substantive correspondence.

Column headings, worksheets, sharing formats, and the current application list are maintained by the workbook and its local instructions. Use exports for external sharing. If the canonical medium changes later, explicitly transfer the maintenance entry point.

## Extending the Structure

Place new entries and subdirectories under the nearest appropriate responsibility and update local entry points. Modify STRUCTURE or WORKFLOW only when directory responsibilities, information ownership, or cross-layer protocols change.
