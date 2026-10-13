# CodexSpace

English | [简体中文](../../../facilities/workspaces/CodexSpace/README.md)

`~/Desktop/CodexSpace/` is the mutable workspace where the four personas work, maintain project state, and create outputs.

It is neither the persona source of truth nor the Codex runtime. Persona sources live under `~/.codex-agents/`, and each persona's runtime lives under `~/.codex-homes/`.

## Top-level structure

```text
CodexSpace/
├── README.md
├── Public_Inbox/
├── Public_Tools/
├── Private_Kaltsit_System/
├── Private_Muelsyse_Research/
├── Private_Theresa_Career/
├── Private_Closure_Code/
└── Private_ZOOT_Test/
```

## Shared areas

- `Public_Inbox/`: materials with undecided ownership, temporary cross-persona handoffs, or items awaiting organization. It is temporary storage, not a long-term knowledge base, memory system, or canonical documentation area.
- `Public_Tools/`: stable, reusable tools with genuine value across personas. Each tool's own README explains its entry point, dependencies, and safety boundaries.

A shared area does not imply unrestricted write access. Once ownership of a formal output is clear, it belongs in the appropriate private workspace or project.

## Private workspaces

- `Private_Kaltsit_System/`: Kal'tsit's system coordination, infrastructure, and system projects.
- `Private_Muelsyse_Research/`: Muelsyse's research, literature, knowledge base, and academic writing.
- `Private_Theresa_Career/`: Theresa's career development, application materials, and related planning.
- `Private_Closure_Code/`: Closure's code projects, engineering documentation, and debugging collaboration.

Private workspaces are isolated from one another by default. Other personas should not read or write private workspaces they do not own unless the user explicitly authorizes it for a specific task.

Before formal work, read `STRUCTURE.md` and `WORKFLOW.md` in the relevant private workspace. Project-specific knowledge comes from that project's own README, documents, and code facts.

## Testing infrastructure

- `Private_ZOOT_Test/`: ZOOT's persistent test sandbox. ZOOT is a dedicated integration-test agent, not a fifth long-running persona. The directory and its `README.md` are retained long term; other contents are disposable test artifacts by default. The directory's README defines the detailed boundaries.

## Placement and governance principles

- Do not mix persona definitions, runtime state, and work materials.
- Keep immature ideas in conversation or the persona's own memory mechanism where possible; write them to the appropriate workspace once they become formal work.
- Put shared rules directly in the top-level README or relevant tool documentation, without a duplicate shared-standards layer.
- The `CodexSpace/` root is not a single Git repository. Projects needing version control maintain it independently in their own directories.
