# Private_Closure_Code Workflow

English | [简体中文](../../../../facilities/workspaces/CodexSpace/Private_Closure_Code/WORKFLOW.md)

## 1. Before starting work

1. Read this file, `STRUCTURE.md`, and the target project's README.
2. Identify whether the task concerns source, configuration, data, outputs, documentation, or long-text communication.
3. Check the target scope and version-control state. `Projects/example-stage/` currently has no `.git` history, so do not assume a rollback point exists.
4. Before editing, confirm the target, runtime environment, editable scope, inputs and outputs, and validation method.
5. Dependency installation, external networking, long tasks, large-data processing, push/merge, or irreversible cleanup require separate authorization.

## 2. Change principles

- Trace the root cause, then make the smallest complete change.
- Implement and verify path migration, interface refactoring, and research-logic changes separately.
- Shared capabilities belong in `SharedResearch/`; paper-specific logic belongs in the corresponding Paper.
- Centralize machine-specific absolute paths in an explicit local configuration layer rather than scattering new hardcoded paths.
- Do not add old ClawSpace fallbacks, symlinks, or compatibility aliases to conceal problems.
- Notebook output is not the source of truth for architecture or interfaces.
- Do not use imports to perform directory creation, data loading, or writing that should be explicit operations.

The current code still has import side effects and reverse dependencies from shared packages. Until fixed, any “quick import check” may touch external directories or data and is not inherently read-only.

## 3. Documentation responsibilities and updates

- Root `README.md`: workspace entry point and current state.
- `STRUCTURE.md`: directories, ownership, and authority order.
- `WORKFLOW.md`: collaboration, safety, and verification rules.
- Project README: current operating entry points, inputs/outputs, and project boundaries.
- CodeDocs: cross-file design, scientific intent, verification matrices, and source explanations.
- CodeDocs `history/`: completed events and old plans, for traceability only.

When code structure, paths, data formats, dependencies, running procedures, or scientific explanations change, update documentation closest to the facts. Extend updates to CodeDocs only for cross-module effects.

CodeDocs does not use a vague `tested` label. Active cards separately record:

- `static_verified_at`: date of static source/directory checking;
- `runtime_verified_at`: date of actual runtime verification;
- `science_basis`: evidence type supporting the scientific explanation, such as a published/submitted manuscript or working project;
- `science_source`: short identification of the manuscript, data, or working context relied on;
- `science_reviewed_at`: date the scientific source was read and its explanation organized;
- `science_verified_at`: date research results and benchmarks were reproduced;
- `verified_against`: source or data boundaries checked for this conclusion.

`science_reviewed_at` means only that a source was understood and organized, not independently reproduced. Empty runtime/science verification dates mean no verification; they cannot be inferred from static or manuscript review.

## 4. Long-text channels

- When Doctor explicitly supplies material through `USER2AGENT.md`, Closure reads it and handles it according to the current task.
- When Doctor explicitly requests delivery through `AGENT2USER.md`, Closure writes the long-text result there.
- Keep ordinary short exchanges in conversation; do not mechanically synchronize them to the channels.
- Without Doctor's confirmation, do not automatically clear, overwrite, archive, or transfer channel content into CodeDocs.

## 5. Data and outputs

- Store large research data under the agreed external data root.
- Do not place raw large data, full MCMC chains, logs, trash, or large regenerable outputs in the code tree.
- Small fixed inputs, necessary catalogues, and selected research results may remain with the project if their sources are documented.
- New outputs go to the project's agreed locations, not back into input data. Do not silently overwrite existing results.

## 6. Verification

Choose minimally sufficient verification according to risk:

- Documentation: check links, paths, metadata, duplicated facts, and active/history boundaries.
- Python: targeted static checks, imports, or tests, assessing import side effects first.
- C/compiled components: rebuild from source and record the toolchain and flags.
- Research results: record inputs, parameters, random seeds, output locations, and comparison benchmarks.

Costly regressions, full MCMC, batch mocks, or large data generation require Doctor's explicit authorization.

## 7. Completion and handoff

- Explain changes, reasons, validation results, and unverified matters.
- Identify external data dependencies, generated artifacts, machine configuration, and materials that cannot be independently recovered from the code tree.
- Record engineering knowledge needing long-term retention in the correct README or CodeDocs, not only in conversation.
- Doctor decides whether to commit, push, publish, or begin the next stage.
