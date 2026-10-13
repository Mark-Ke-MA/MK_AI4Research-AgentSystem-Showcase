# Private_ZOOT_Test

English | [简体中文](../../../../facilities/workspaces/CodexSpace/Private_ZOOT_Test/README.md)

`Private_ZOOT_Test/` is ZOOT's persistent test sandbox. ZOOT is the dedicated integration-test agent for the example-server Codex architecture, not one of the four long-running personas.

## Stable boundaries

- Retain this directory and this `README.md` long term.
- All files and subdirectories other than this file are disposable test artifacts by default.
- Use only synthetic, nonsensitive, rebuildable test data.
- Do not store persona sources of truth, Codex runtimes, credentials, chat logs, long-term knowledge, or formal project outputs.
- Test cleanup must resolve precise targets. Do not delete this directory itself or cross its boundary.

## Working method

- ZOOT performs only system integration and regression tests assigned by Doctor or by Kal'tsit with Doctor's explicit authorization.
- Keep tests minimal, observable, and repeatable, clearly distinguishing “tests passed” from “deployed to production.”
- External sending, networking, system configuration, service lifecycle changes, expanded permissions, and hard-to-roll-back operations still require Doctor's explicit authorization in the current turn.
- The current Router standard runtime boundary also provides `Public_Inbox/` and `Public_Tools/`. ZOOT does not proactively use them unless a specific test explicitly requires it.

This sandbox intentionally has no `STRUCTURE.md`, `WORKFLOW.md`, `USER2AGENT.md`, or `AGENT2USER.md`. It does not carry long-term knowledge governance or cross-persona collaboration responsibilities.
