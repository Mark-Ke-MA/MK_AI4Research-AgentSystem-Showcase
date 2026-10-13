# Writings

[中文](../../../../../facilities/workspaces/CodexSpace/Private_Muelsyse_Research/Writings/README.md) | English

A workspace for research-writing projects. This file defines project structure, text maintenance, literature use, and delivery protocols. Shared collaboration and authorization boundaries follow the top-level [WORKFLOW.md](../WORKFLOW.md). Each project README maintains its specific status and operational entry points.

## Project Structure

Use one project directory for each independently maintained manuscript. Keep directory names stable and record project stage in the project README.

```text
<project>/
├── README.md
├── MAIN/
│   ├── .git/
│   ├── .gitignore
│   ├── main.tex
│   ├── reference.bib
│   ├── comments/
│   └── graphs/
├── renders/
├── snapshots/
├── abstract/
└── others/
```

| Location | Responsibility |
| --- | --- |
| `README.md` | Project purpose, current stage, manuscript entry point, compilation method, and necessary open issues |
| `MAIN/main.tex` | Editing and compilation entry point for the current manuscript |
| `MAIN/reference.bib` | Complete bibliographic information and project citation keys used by the manuscript |
| `MAIN/comments/` | Collaborator or reviewer comments, responses, and handling records, retaining sources and associations |
| `MAIN/graphs/` | Figures used in the manuscript |
| `renders/` | Rendered outputs such as compiled PDFs and page previews |
| `snapshots/` | Older manuscript snapshots corresponding to meaningful milestones |
| `abstract/` | Narrative, outline, argument design, and necessary scientific-decision records |
| `others/` | Other supporting materials, organized by purpose or source |

`MAIN/` collects compilation inputs, including project-specific templates and style files. Compile from `MAIN/`, using paths relative to that directory; reference all figures through `graphs/`. Record software dependencies and compilation methods in the project README.

## Manuscript Text and Collaboration

Work from Doctor's designated files and task scope. Read relevant manuscript text, project records, and evidence as needed, understanding the scientific objective and each paragraph's function before adjusting expression.

Keep completed work, current results, inferences, and future plans distinct. Explain the evidence for changes affecting scientific meaning, numerical values, personal contributions, or the strength of conclusions. Revisiting confirmed content should be driven by new evidence, actual errors, or the need for coherence across the manuscript.

During paragraph-by-paragraph collaboration, discuss a recommended version, write it within the authorized scope after Doctor's confirmation, and check the actual changes. Preserve the author's natural expression, with semantic accuracy and narrative clarity as the standard.

Preserve received comments verbatim with their sources. Record responses and handling decisions separately, with traceable links to the corresponding comments or manuscript text. Handoffs focus on the current manuscript, key decisions, and open issues.

Doctor controls coordination between local and Overleaf versions. Compare or merge versions supplied by Doctor for each requested operation; use the currently designated materials in routine work.

## Git and Snapshots

Only `MAIN/` is a Git repository. Version tracking covers manuscript text, bibliography, comments, and necessary compilation configuration. Ignore the entire `graphs/` directory through `.gitignore`, along with build outputs. Figures travel with project materials; a complete compilation package includes both Git-tracked files and required figures.

Unless Doctor explicitly requests otherwise, leave each round of edits in the working tree without committing automatically. Doctor controls commit timing. Suitable save points include completion of substantive revisions, manuscript delivery, or entry into a new work stage. When the context clearly suggests a worthwhile save point, briefly remind Doctor and ask whether to commit before making further changes.

Use `snapshots/` for older drafts at important milestones, with names expressing the date or stage and its significance. Snapshots allow direct inspection of important versions; Git handles routine edit history. To reproduce a particular delivery version, retain its corresponding compilation inputs as part of that task.

## Literature and Citations

Enter literature work through [Citations/README.md](../Citations/README.md). Its protocols govern searching, evidence assessment, rereading, and card maintenance; Writings applies confirmed literature and evidence to a specific manuscript.

Identify the claim needing support and its conditions before selecting literature. For precise results or important qualifications, retain locatable evidence and use it to determine the strength of manuscript statements.

After extracting complete BibTeX from Citations, maintain the project bibliography as follows:

1. **Match entries by paper identity.** Check paper and version using DOI, arXiv, ADS bibcode, title, and authors; keys serve only as project-local citation identifiers.
2. **Keep project keys.** If the paper already has an entry, reuse its key. Name new entries under the project's existing convention. For a new project, use first-author surname and year, adding a short title identifier for collisions. Verify identity before resolving naming conflicts.
3. **Update versions as the task requires.** The project retains the citation version currently adopted. When updating bibliography entries, also check their relationship to the evidence used in the manuscript. Update Citations and the project bibliography separately.
4. **Retain complete information.** Keep original BibTeX in the library. Adjust keys and LaTeX representation in project copies only as needed for compilation. Preserve full author lists and metadata; leave presentation formatting to the project's citation style.
5. **Keep manuscript and bibliography consistent.** Use the project's final keys in the text, checking entry identity, key uniqueness, and citation resolution. If useful, add a brief comment beside an entry recording its card identifier or source.

`reference.bib` itself maps paper identities to project keys. If the literature library needs additions or corrections, follow Citations' maintenance protocol within the authorized scope.

## Compilation and Delivery

Let compilation frequency follow the impact of changes and the current task. Perform appropriate compilation and visual checks for changes to figures, equations, citations, or layout, and when finishing a deliverable manuscript.

Use a temporary build directory for intermediate files; place outputs to deliver or retain in `renders/`. Base renders on a clearly identified source version, and confirm source/output consistency at delivery. If the sources have not been recompiled, describe the existing PDF as the last successfully rendered version.

Compilation checks cover file dependencies, citation resolution, and typesetting notices. Visual checks cover readability, figure/text correspondence, and page completeness. State the scope completed and remaining issues accurately, retaining the basis for scientific-content verification separately.

## Project Records and Rule Maintenance

Keep project READMEs brief, maintaining only the facts and entry points needed to resume work. Put detailed arguments in `abstract/`, comment handling in `MAIN/comments/`, and attachments in their appropriate material directories.

This file maintains stable rules shared by all writing projects. Project-specific templates, commands, status, and material arrangements belong in project READMEs. Maintain changes to general rules in their owning specifications and connect related entry points with links.
