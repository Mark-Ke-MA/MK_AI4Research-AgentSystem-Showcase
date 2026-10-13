# Relative maintenance scheduling

English | [简体中文](../../../facilities/operations/schedules/REFERENCE.md)

This document shows coordination principles. The private host's time zone, start times, and deployment dates are not published.

| Facility | Scheduling constraint | Coordination mechanism |
| --- | --- | --- |
| MQElite writer | Run after the target memory-day window closes | Nonblocking shared fleet lock |
| Backup wrapper | Choose a window staggered from other maintenance tasks | The same maintenance lock |
| Cleanup | Schedule periodic scans for candidates whose grace period has expired | The same maintenance lock |

A busy lock means a skip/block, not successful execution. Staggering reduces ordinary overlap; the lock provides mutual exclusion when tasks overrun. Runtime tasks continue independently. User LaunchAgents do not guarantee service availability before login.
