# MK · AI4Research — Organizing AI Assistants as Long-Term Working Partners

[中文](README.md) | English

Using AI over the long term raises questions beyond the quality of an individual answer: how should research, code, career, and personal materials be kept separate? How can earlier records be retrieved after changing conversations? Which files may an assistant modify, and how can the system recover from a failure?

This repository presents a personal assistant system built around the **Codex CLI app-server**. Rules define roles, workspaces hold task materials, and custom infrastructure handles messages, conversation records, and routine maintenance. Here, a “persona” means a distinct set of responsibilities, communication style, and working boundaries—not a separately trained model.

The repository provides real rules with sensitive details removed, a concrete directory structure, engineering explanations, and a small amount of testable code. It is intended to help readers understand the design and adapt its organizational methods. **This is an engineering showcase, not a complete product that runs immediately after download.**

## Looking for Workflows and Persona Rules? Start Here

You can explore these documents without first learning about message routing or the memory system:

| Question | Direct entry point |
| --- | --- |
| How are authorization, verification, and handoffs defined? | [Shared behavioral rules: RULES.md](facilities_en/persona-source/source/RULES.md) |
| How are responsibilities and communication styles assigned? | [Team responsibilities: TEAM.md](facilities_en/persona-source/source/TEAM.md) and the [persona source directory](facilities_en/persona-source/README.md), including an [example SOUL.md](facilities_en/persona-source/source/kaltsit/SOUL.md) |
| How are research tasks, papers, and literature organized? | [Research workflow: WORKFLOW.md](facilities_en/workspaces/CodexSpace/Private_Muelsyse_Research/WORKFLOW.md) and [directory responsibilities: STRUCTURE.md](facilities_en/workspaces/CodexSpace/Private_Muelsyse_Research/STRUCTURE.md) |
| How are system maintenance and changes delivered? | [System workflow: WORKFLOW.md](facilities_en/workspaces/CodexSpace/Private_Kaltsit_System/WORKFLOW.md) |
| What do the other workspaces look like? | [Workspace overview](facilities_en/workspaces/README.md), covering research, code, careers, daily life, and system maintenance |

The system combines shared rules with each persona’s `SOUL.md` into the **`AGENTS.md`** read by the runtime. See the [composition and deployment guide](facilities_en/persona-source/source/REFRESH_AGENTS.md) for this arrangement. The [test assistant’s AGENTS.md](facilities_en/persona-source/source/zoot/AGENTS.md) is an example of a standalone file. Generated files from the private runtime environment are not included.

These English documents translate the non-sensitive source text retained in the Chinese edition; private examples have been sanitized. Assess their applicability to your own tasks and permissions before adopting them.

## How the System Works

The Codex CLI app-server is an assistant backend that other programs can connect to. This project uses its model interaction, tools, sessions, and sandbox capabilities, and adds organization and maintenance mechanisms for long-term collaboration.

```mermaid
flowchart LR
    A[User] --> B[Native desktop or mobile entry point]
    A --> C[Telegram / Feishu messaging entry point]
    B --> E["Codex CLI app-server<br/>Model interaction, tools, and sessions"]
    C --> D["Custom Router<br/>Routes messages to a designated session"]
    D --> E
    F[Persona rules and workspace conventions] --> E
    E --> G["Authorized workspaces<br/>Store task materials"]
    E --> H["Custom MQElite<br/>Stores and retrieves conversation records"]
    H -->|Historical evidence| E
```

Router handles message routing; MQElite handles records and retrieval. Native desktop and mobile entry points connect directly to the backend; messaging-platform entry points pass through Router. Backup, cleanup, permission management, and read-only diagnostics support ongoing maintenance. See the [architecture](docs_en/ARCHITECTURE.md) for the full relationships.

## What Is Custom-Built, and What Depends on Codex?

| Layer | Responsibility | When replacing the assistant backend |
| --- | --- | --- |
| **Upstream capabilities** | Codex CLI app-server supplies model interaction, tool execution, the session protocol, and sandbox capabilities | A replacement backend must supply equivalent capabilities; this project does not implement Codex itself |
| **Custom mechanisms** | Persona and workspace governance, message queuing and state records, conversation archival and retrieval, backup and cleanup policies | Organizational methods and some core logic can be reused or adapted |
| **Adapters and integration** | Connect Codex sessions, turns, and notifications to custom mechanisms and coordinate permissions and execution modes | Must be reimplemented and verified against the new backend’s interfaces and behavior |

**The transferable parts are the ideas and some of the logic, not a packaged general-purpose product.** The current implementation still depends on Codex protocols and the operating system. Changing a model service URL does not amount to completing a backend migration.

## Explore the Engineering

- [Facilities](facilities_en/README.md): persona sources, workspaces, runtime environments, routing, memory, permissions, backup, cleanup, read-only observation, and operations.
- [Three engineering cases](docs_en/ENGINEERING_CASES.md): decisions about message interruption, session replacement, and archived-session cleanup.
- [MK_AI4Research-Router-Showcase](https://github.com/Mark-Ke-MA/MK_AI4Research-Router-Showcase/blob/main/README_en.md): core code for message routing and long-lived session management.
- [MK_AI4Research-MQElite-Showcase](https://github.com/Mark-Ke-MA/MK_AI4Research-MQElite-Showcase/blob/main/README_en.md): conversation archival, retrieval, and an offline demonstration.

The latter two are independent showcase repositories. This repository explains the overall organization; reading them is not a prerequisite for understanding the rules.

## Reading and Running

Reading the rules and architecture requires no environment setup. To inspect code behavior, run the synthetic Cleanup and Observer tests; commands and environment limitations are in the [test guide](docs_en/VERIFICATION.md). Deployment scripts in the persona source tree are part of the showcased facility and need not be executed to understand its design.

## Sources and Public Scope

This edition was assembled on **2026-10-11** and describes a system for long-term personal use. A human leads requirements, architectural decisions, review, and acceptance, with AI assistance in implementation and documentation. The [contribution statement](docs_en/CONTRIBUTIONS.md) distinguishes these responsibilities.

Rule files come from documents used in practice, with targeted removal of sensitive details. Empty placeholders preserve the organizational structure; private task materials and runtime data are excluded. See [materials and reading boundaries](docs_en/EVIDENCE.md) for selection and scope. This repository introduces no blanket reuse license; upstream rights remain with their respective holders.
