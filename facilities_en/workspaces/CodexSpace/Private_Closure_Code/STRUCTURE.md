# Private_Closure_Code Structure

English | [简体中文](../../../../facilities/workspaces/CodexSpace/Private_Closure_Code/STRUCTURE.md)

This file is authoritative for workspace layout, documentation responsibilities, and placement rules.

## Top-level structure

```text
Private_Closure_Code/
├── README.md
├── STRUCTURE.md
├── WORKFLOW.md
├── USER2AGENT.md
├── AGENT2USER.md
├── CodeDocs/
│   ├── README.md
│   ├── CodeDocs_Dashboard.base
│   └── example-stage/
│       ├── README.md
│       ├── architecture/
│       ├── pipelines/
│       ├── paper1/
│       ├── paper2/
│       ├── paper3/
│       └── history/
└── Projects/
    └── example-stage/
```

## Area responsibilities

### `Projects/`

Formal code projects. A project README owns current run entry points, directory maps, dependencies, data boundaries, and output conventions; source code defines actual behavior.

The following stage and project identifiers are synthetic organizational examples, not personal research history. `Projects/example-stage/` contains:

- `SharedResearch/`: shared simulation, data-access, and plotting foundations across papers;
- `Paper_A/`: Paper 1 analysis, tables, and MCMC;
- `Paper_B/`: Paper 2 models, fitting, and results;
- `Paper_C/`: Paper 3 inference and production scripts;
- `graphs/`: figure outputs organized by paper.

### `CodeDocs/`

Closure's long-term code knowledge base, organized by research stage to match `Projects/`:

```text
CodeDocs/<research-stage>/
```

The example stage is `CodeDocs/example-stage/`. Future `example-next-stage/`, `example-prior-stage/`, and other stages may be added as peers, keeping stage-specific knowledge separate.

CodeDocs retains only cross-file design, data contracts, scientific intent, verification status, source boundaries, and non-obvious risks. Single-directory running instructions belong close to the code in project READMEs. Do not duplicate file-by-file source inventories in CodeDocs.

Documents in `history/` explain past events; they do not define current interfaces or running procedures.

### `USER2AGENT.md` and `AGENT2USER.md`

Bidirectional long-text communication channels between Doctor and Closure:

- `USER2AGENT.md`: Doctor to Closure;
- `AGENT2USER.md`: Closure to Doctor.

They may temporarily be empty; emptiness does not mean abandonment. Write channel content only with Doctor's explicit authorization. Doctor also decides whether to retain, overwrite, or archive it after the task.

## Documentation authority order

Resolve conflicts in this order:

1. Current source code, configuration, and real data formats;
2. README/parameter documentation beside the target project or component;
3. Active documents in `CodeDocs/<research-stage>/`;
4. `history/`, notebook Markdown, and saved notebook outputs.

Lower-priority materials must not silently override higher-priority facts. Record conflicts explicitly and correct the documentation.

## Placement principles

- Project source, tests, notebooks, and project-specific operating documentation belong in the relevant project.
- Cross-module design and long-term knowledge belong in the corresponding stage's `CodeDocs/`.
- Large data, full chains, logs, and regenerable outputs do not enter the code workspace by default.
- Do not create symlinks, fallbacks, or dual-path compatibility pointing to the old ClawSpace.
- Stable tools with a genuine cross-persona need belong in `Public_Tools/`, not this private area.
- Clearly mark historical records as historical rather than presenting them alongside active operating documents as current facts.
