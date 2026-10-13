# Snapshot policy — adapted example

English | [简体中文](../../facilities/backup/POLICY.md)

Back up the canonical configuration, source, and state needed for recovery. Identify disposable content by lifecycle and explicitly record exclusions. Write new archives under a partial name, promote them only after success, and retain two generations: current and previous.

Maintenance tasks use a shared lock; lock contention is distinct from a successful backup. Recovery requires suitable data sources, targets, and a consistency strategy. A readable archive does not establish reliable recovery of a running application.
