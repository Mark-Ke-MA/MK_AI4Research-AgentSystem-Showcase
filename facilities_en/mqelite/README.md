# MQElite facility

English | [简体中文](../../facilities/mqelite/README.md)

MQElite archives persisted canonical-main conversation evidence into strict daily L2 documents. It separates canonical hot data and active cold archives from rebuildable ingest/index state. Lexical search and bounded, persona-scoped MCP interfaces support recall; historical content is evidence and does not confer authority.

The original [`layout/`](../../facilities/mqelite/layout/) retains physical locations for versioned runtimes, configuration, and persona data, without real messages, digest keys, indexes, or production configuration. Empty directories represent storage responsibilities, not generated records.

The fleet writer's start time, day boundary, and time zone are configuration parameters; the task should run after the target window has closed. Daylight saving time is handled by calendar rules, so a daily window is not always 24 hours. Component defaults and DST tests are retained as algorithm examples, not statements about the private host's current settings. Codex native memory is a separate mechanism.

Selected implementation and tests are in **MK_AI4Research-MQElite-Showcase**. Earlier MemoquasarEterna work provides the archival design's lineage; the current implementation does not depend on the retired runtime. Precise attribution for the predecessor is documented in the component repository.
