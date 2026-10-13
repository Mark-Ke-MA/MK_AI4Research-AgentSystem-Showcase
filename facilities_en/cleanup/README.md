# Reference-aware session cleanup

English | [简体中文](../../facilities/cleanup/README.md)

The [original facility](../../facilities/cleanup/) retains the original pure planning model and synthetic tests. The production collector, persistence adapter, and thread-deletion client are not included, so these tests cannot access a real session service.

The model groups internal subagents with their parent sessions, records the first-observed archive marker, waits for the model's grace period (72 hours in this excerpt), and propagates protection along retained references. Candidates are ordered by reference topology, deleting referrers before ancestors. Each group is rechecked before execution; a failed group blocks its ancestors while independent groups may continue.

The production adapter adds checks for the current main, activity, historical identity, and MQElite coverage of old mains. It saves pending-delete before the remote operation, then verifies actual absence. Unresolved results remain protected. A successful callback in the pure model is not itself evidence of durable deletion.

```sh
# Run from the repository root; uses only the original pure-model tests.
(cd facilities/cleanup && python3 -B -m unittest discover -s tests -v)
```

The original [`state/`](../../facilities/cleanup/state/) is an empty structural placeholder without an owner ledger. Periodic scanning combined with first-observation timing means that expiry of the grace period still requires waiting for the next scan. The deployed frequency is not disclosed here. See [engineering cases](../../docs_en/ENGINEERING_CASES.md).
