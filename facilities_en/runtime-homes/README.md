# A separate runtime home for each persona

English | [简体中文](../../facilities/runtime-homes/README.md)

The original physical [`homes/`](../../facilities/runtime-homes/homes/) directories show the runtime boundaries of each formal role and the independent test agent, retaining locations for instructions, configuration, sessions, and plugins. They are structural placeholders, not a file-by-file mirror of Codex's private database structure or bootable homes.

Each persona has one canonical app-server serving native clients and message adapters. Separate homes prevent confusion between authentication, thread state, configuration, and persona context. Separate directories under one OS account do not provide isolation against a malicious user.

Codex provides execution, native persistence, tools, and Remote. This system supplies reviewed runtime policy, service configuration, and lifecycle integration. User preferences are seeded only initially and then preserved, while Router release/owner policy maintains permission overrides separately. Permission refreshes therefore do not overwrite GUI preferences.

The directories contain no real authentication, threads, sockets, or home configuration. See [permissions](../permissions/README.md) and [operations](../operations/README.md).
