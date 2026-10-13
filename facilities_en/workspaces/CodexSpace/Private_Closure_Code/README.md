# Private_Closure_Code

English | [简体中文](../../../../facilities/workspaces/CodexSpace/Private_Closure_Code/README.md)

The private workspace where Closure and Doctor maintain code, engineering documentation, and debugging collaboration materials.

This is not a persona definition or Codex runtime. Formal research code lives in `Projects/`, long-term engineering knowledge in `CodeDocs/`, and long-text exchanges in the two top-level channel files.

## Where to start

1. Read `STRUCTURE.md` to determine where files belong.
2. Read `WORKFLOW.md` for permissions, risks, and validation requirements for this turn.
3. Enter the target project and read its README.
4. Consult `CodeDocs/` when cross-file background, design intent, or historical decisions are needed.

The following synthetic project names illustrate entry-point structure only:

- `Projects/example-stage/README.md`
- `CodeDocs/README.md`
- `CodeDocs/example-stage/README.md`

## Long-text communication channels

- `USER2AGENT.md`: Doctor supplies Closure with long requirements, materials, or context unsuitable for the chat box.
- `AGENT2USER.md`: Closure delivers long analyses, drafts, or material needing paragraph-by-paragraph review to Doctor.

These files are working channels, not abandoned placeholders or a knowledge base. Write them only when Doctor explicitly requests channel use. The current task determines subsequent cleanup, archiving, or replacement.

## Current boundaries

- `Projects/example-stage/` is a migrated research-stage code snapshot currently without Git history.
- Large research data, MCMC chains, logs, and regenerable results mainly live on external data storage.
- Static reconstruction of documentation is not execution of research code and does not establish passing runtime or scientific regression.
- Known code risks and verification status are in `CodeDocs/example-stage/architecture/VerificationMatrix.md`.
