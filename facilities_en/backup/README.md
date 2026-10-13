# Backup facility

English | [简体中文](../../facilities/backup/README.md)

The backup implementation underlying this excerpt creates **best-effort online tar snapshots** of selected roots for persona sources, runtimes, Router, MQElite, owner policy, Cleanup, and workspaces, while services remain running. Its guarantees are weaker than a database-consistent checkpoint.

A new archive is written as partial. Once tar succeeds, the old current rotates to previous and the new archive becomes current. Sockets, caches, temporary files, and the shared temporary inbox are excluded. Research materials are not discarded wholesale by type or size; project exclusions use explicit relative paths.

Scheduled and manual entry points coordinate with Cleanup and MQElite through a shared nonblocking maintenance lock. This prevents overlapping maintenance tasks, not all runtime writes. Deployments may stagger maintenance start windows; this edition does not publish specific time zones or start times.

The original [`snapshot/`](../../facilities/backup/snapshot/) retains physical placeholders for two archive generations, with no archive bytes. [POLICY](POLICY.md) is an adapted policy. The production backup script is not copied: its host paths and real data-copying operations add little to a public explanation of the mechanism.

Historical records verified the initial archive, readability, required roots, and rotation. They did not establish a recovery drill, content checksums, or point-in-time consistency. This edition retains those limitations.
