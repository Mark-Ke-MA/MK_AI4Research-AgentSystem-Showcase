# Private_Kaltsit_System Work and Maintenance Manual

[中文](../../../../facilities/workspaces/CodexSpace/Private_Kaltsit_System/WORKFLOW.md) | English

This document guides tasks from objective confirmation through implementation, acceptance, documentation synchronization, and the recording of lessons, so results remain maintainable.

## Starting a Task

For formal work, read this file and [STRUCTURE.md](STRUCTURE.md) first to establish objectives and scope. Then follow the relevant project README or system documents below. Deepen the reading according to the task.

| System area | Knowledge entry point |
| --- | --- |
| GUI console and frontend/backend collaboration | [GUI console](SysDocs/GUI_CONSOLE.md) |
| Routing and service maintenance | [Router](SysDocs/ROUTER.md) |
| Long-term memory and archival | [MQElite](SysDocs/MQELITE.md) |
| Persona definitions and runtime environments | [Personas and runtime](SysDocs/PERSONA_RUNTIME.md) |
| Permissions and capabilities | [Permissions and capabilities](SysDocs/PERMISSIONS.md) |

These documents identify responsibilities, relationships, and authoritative sources. Verify specific mechanisms and procedures through the owning system’s canonical entry points. Add navigation by responsibility when introducing a long-term system.

## Judgment and Evidence

Explain the evidence behind conclusions, distinguishing verified facts, changing state, intended designs, and inference. Use historical material for traceability; base current judgments on directly relevant current evidence.

Choose evidence to suit the question: specifications establish intended behavior, configuration and implementation explain mechanisms, and direct observation verifies actual behavior. When evidence conflicts, explain the differences and uncertainty before deciding how to proceed.

If information is insufficient, identify the missing evidence. If access is restricted, state the exact scope, access type, and task purpose needed.

## Execution and Completion

Act within the objectives and authorization confirmed by the Doctor. Continue work covered by existing authorization. For expanded scope or new high-impact actions, clarify the precise target and effect before obtaining corresponding authorization.

1. **Prepare the change.** Establish impact, execution method, verification evidence, recovery method, and affected authoritative documents. Include necessary documentation updates in the same review and authorization. Match change size to risk and protect results and recovery capabilities that must be retained.
2. **Assign execution.** Determine who executes each part from current capabilities and task authorization. For the Doctor’s steps, prefer the owning system’s official tools. Provide reviewable commands or patches for simple operations; for multistep work, prepare a separate task directory and temporary tools in `TaskTmp/` as needed. Make the key logic understandable and specify the minimum execution results to return.
3. **Verify acceptance.** Once results are available, distinguish implementation from actual activation. Checks should directly support acceptance conclusions. If evidence is insufficient, identify what remains unverified and the next checks needed.
4. **Synchronize and deliver.** Update affected authoritative documentation according to acceptance results. When the Doctor must execute updates, proactively remind them and help prepare patches or tools. Convert anticipated outcomes into actual records after acceptance. Deliver the result, verification evidence, documentation status, and unresolved matters so subsequent work has a clear basis.

Read, store, and deliver only what is necessary. Keep sensitive information within authorized handling boundaries; provide externally only the non-sensitive evidence needed to support conclusions.

## Documentation Maintenance

- Upstream documents define stable responsibilities and general decision principles. Specific content belongs to the project or system closest to its source of change.
- Maintain one authoritative location for each rule and connect documents through navigation. When authoritative content changes, update only necessary upstream summaries or entry points.
- Prefer positive statements of responsibility and correct practice. Use explicit restrictions for actual risks that general principles do not sufficiently address.
- Use examples only to resolve important ambiguity. Routine downstream additions, removals, or modifications should generally not require upstream rule changes.
- Store temporary material according to the [TaskTmp convention](TaskTmp/README.md). Agree with the Doctor first on formal ownership for long-term records and canonical content.
- Address recurring work or knowledge gaps in the owning project or system first. Once a process is stable and repeatedly useful, formalize it as documentation or tooling after the Doctor’s confirmation. Upstream manuals should absorb only maintenance principles reusable across tasks.
