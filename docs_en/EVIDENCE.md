# Sources and Reading Boundaries

[中文](../docs/EVIDENCE.md) | English

This repository contains three kinds of material:

| Material | Source and purpose |
| --- | --- |
| Persona sources and workspace rules | Documents used in practice, retaining non-sensitive source text after targeted sanitization; help readers understand responsibilities, collaboration, and material organization |
| Facility descriptions and engineering cases | Accounts based on implementation and operational experience, explaining mechanisms, tradeoffs, and limitations |
| Selected code and synthetic tests | The pure Cleanup model, restricted Observer, and persona-instruction renderer; intended for code reading, with test scope in the [running guide](VERIFICATION.md) |

Personal background, device identifiers, private activities, and deployment examples have been replaced or omitted. Empty directories express the organizational structure. Some references in the source documents point to business files or tools that are not included. Rule documents are showcase materials; reading them does not authorize executing their commands.

Non-sensitive source text retains its historical context—for example, some files still use an earlier persona count. The surrounding architecture documentation explains system relationships without presenting older wording as current runtime state. The English edition translates these materials while preserving that context.

Backup documentation retains the consistency limitations of live snapshots. Recovery capabilities that have not been demonstrated are not treated as established. Public code and synthetic tests support inspection of the corresponding mechanisms; they are not a complete service installation package or evidence of live deployment health.
