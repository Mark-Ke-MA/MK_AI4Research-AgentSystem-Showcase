# Recovery decisions — adapted example

English | [简体中文](../../../facilities/operations/recovery/WORKFLOW.md)

Identify the failed layer before deciding whether to replace persistent state. A connection failure may originate in transport, authentication, runtime readiness, or the session lifecycle. Preserve evidence and choose precisely authorized recovery operations.

After recovery, check the original identity/context and relevant entry points. Record what was restored and what was not tested. A source version or an existing process does not independently prove end-to-end behavior.
