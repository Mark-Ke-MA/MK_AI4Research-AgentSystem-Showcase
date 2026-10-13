# Router facility

English | [简体中文](../../facilities/router/README.md)

Router coordinates authenticated message input into a persona's canonical runtime. Its own metadata separately manages alias/generation, input deduplication, ordered jobs, outbox, activity, reconciliation, and main epoch history.

The original [`layout/`](../../facilities/router/layout/) physically illustrates the separation of project source, immutable release artifacts, runtime state, and read-only interfaces, without real databases or sockets. Native GUI/Remote connects to the runtime through upstream capabilities, bypassing the custom message-bridge input queue.

Source and tests are in **MK_AI4Research-Router-Showcase**. This facility explains Router's place in the [overall architecture](../../docs_en/ARCHITECTURE.md); it does not copy endpoint bindings, media, or private configuration.
