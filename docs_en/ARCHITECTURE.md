# Architecture and Responsibilities

[中文](../docs/ARCHITECTURE.md) | English

## Three Distinct Kinds of State

| Layer | Authoritative source | Change process and lifecycle |
| --- | --- | --- |
| Persona source | Reviewed shared rules and role sources | Human review, compilation, and deployment; distinct from chat history |
| Runtime | Each persona’s Codex home and app-server | Upstream authentication, sessions, tool execution, and native state |
| Workspace | Materials in CodexSpace with explicit role ownership | Frequently changing task outputs and project updates |

Router manages message delivery and session-control metadata. MQElite manages canonical archives and rebuildable recall state. Neither replaces the runtime or persona definitions.

```mermaid
flowchart LR
    Human[User] --> Desktop[Native desktop / mobile Remote]
    Human --> Bridges[Telegram / Feishu]
    Desktop --> Runtime[One canonical Codex app-server per persona]
    Bridges --> Router[Custom Router: authentication, persistence, queuing]
    Router --> Runtime
    Runtime --> Tools[Upstream tool execution and sandbox]
    Tools --> Workspace[Authorized workspaces]
    Runtime --> Model[External model service]
    Source[Reviewed persona sources] --> Instructions[Rendered instructions]
    Instructions --> Runtime
    Router --> Epochs[Read-only main epoch history]
    Epochs --> Writer[MQElite writer]
    Runtime -->|Persisted turns| Writer
    Writer --> Archive[Canonical L2 / cold archives]
    Archive --> Index[Rebuildable lexical index]
    Index --> Recall[Persona-scoped MCP recall]
    Recall --> Runtime
```

Native Remote connects to the existing runtime through upstream capabilities. Its input does not pass through the custom message-bridge queue. Router observes runtime activity and coordinates it under existing policies; this does not constitute a unified transaction across all entry points. GUI and messaging platforms may display different chat histories even when they address the same protected main.

## Two Routes for an Input

The message bridge authenticates the endpoint, normalizes the content, and writes it to Router’s persistent queue. Router resolves the protected main, coordinates with runtime activity, and starts a precisely correlated turn. Results enter the outbox before delivery to the platform. Execution and delivery states are stored separately. Uncertain external effects require reconciliation; persistence alone does not provide an end-to-end, cross-platform exactly-once guarantee.

The native GUI/Remote uses Codex directly for session selection, forks, streaming output, and tool execution. Router’s canonical alias keeps the message bridge routed to the protected main. Main rotation is a separate owner operation that requires quiescence checks and records an epoch. Creating a new GUI task does not implicitly rotate main.

The runtime uses deployed persona instructions to execute tools within the current permission profile, placing outputs in authorized workspaces. MQElite subsequently reads eligible persisted conversation evidence using main-history intervals. Recall returns bounded historical evidence without automatically rewriting history semantically.

## Custom Components and Upstream Boundaries

| Implemented or integrated by this system | Provided externally |
| --- | --- |
| Router adapter/control layer, queue/outbox, guardian, epoch-history interface | Codex app-server, Remote frontends, and session/tool protocols |
| Persona-source composition, deployment process, workspace rules, and handoffs | Model inference and the upstream agent execution loop |
| Permission templates, directory validation, and owner-operation workflows | Codex sandbox, macOS, and filesystem permissions |
| MQElite extraction/reconciliation, L2 archival, lexical index, and recall interfaces | SQLite/FTS5 and source turns persisted by the runtime |
| Cleanup reference graph and memory-coverage checks, backup coordination, Observer protocol | launchd, tar, OpenSSH, and Tailscale transport |

Personas in the reference deployment share one OS login account. These policy and data boundaries have practical effects but do not provide OS isolation against malicious tenants. The system supports long-term personal work, not a multi-tenant platform.

## Scale and Dependencies

The reference system contains five regular roles and a separate synthetic-test agent on an always-on macOS host, with a laptop and phone as clients. Network connectivity and model authentication remain external dependencies. An independent laptop assistant and Observer provide another diagnostic route, but cannot guarantee recovery when the host loses power or network access.

Machine roles and connections illustrate the reference architecture, without disclosing private device identifiers or a live deployment inventory. Public materials describe the design, not current deployment health.
