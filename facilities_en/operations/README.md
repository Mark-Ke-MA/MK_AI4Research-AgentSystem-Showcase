# Operations, testing, and recovery

English | [简体中文](../../facilities/operations/README.md)

The reference host uses launchd to supervise persona services and scheduled maintenance. The original facility's physical [`release-review/`](../../facilities/operations/release-review/), [`validation/`](../../facilities/operations/validation/), [`recovery/`](../../facilities/operations/recovery/), and [`schedules/`](../../facilities/operations/schedules/) directories express different operational responsibilities. Their contents are adapted documents and structural placeholders, not installed service configuration.

[WORKFLOW.md](WORKFLOW.md) describes the process from evidence and implementation through acceptance and recovery. Source checkouts, build artifacts, and actual running state are separate objects. Some facilities run immutable release artifacts, while the small Cleanup project runs reviewed project source as documented. This edition preserves that distinction.

A persistent test role first supplies integration evidence using synthetic materials; its [test workspace](../workspaces/CodexSpace/Private_ZOOT_Test/README.md) is separate from real tasks. This release contains offline excerpt tests; historical live acceptance is explicitly distinguished.

When a frontend loses contact, first distinguish client/network problems, authentication, runtime processes, and the canonical thread. For authentication failures, restore authentication and verify the existing runtime/main first. Creating a replacement conversation does not itself resolve authentication.
