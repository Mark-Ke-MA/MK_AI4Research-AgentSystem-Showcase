# GUI and Mobile Remote Consoles

[中文](../../../../../facilities/workspaces/CodexSpace/Private_Kaltsit_System/SysDocs/GUI_CONSOLE.md) | English

This document helps Kal’tsit understand the Doctor’s frontend operations. Official definitions, interface observations, and unverified points are distinguished below. Maintenance focuses on object relationships and operational effects relevant to collaboration. This public copy uses synthetic device identifiers and omits private pairing inventories, verification dates, and recovery incidents. Interface observations refer to historical versions, not current device state.

## Runtimes, Projects, and Sessions

| Object | Meaning in the Doctor’s system |
| --- | --- |
| GUI client | The interaction and management interface on example-client; remote tasks execute in the connected runtime environment |
| Persona connection | Named by the Doctor; each connection accesses its persona’s Codex home |
| Remote project | Registers a name, remote host, and source folder, organizes related sessions, and offers a creation entry point; the observed edit window displayed these three fields |
| Session | Holds an independent conversation history; main and forks appear as ordinary GUI sessions, while Router manages main’s protected identity |

A new independent session starts with fresh context; a fork inherits conversation history before the branching point. Project registration and Router main binding are managed separately. Verify the mechanisms through the owner guide linked from [Router](ROUTER.md).

Official documentation states that projects organize related chats and files, new chats start from the primary folder, and remote projects currently support one folder. Actual access is sandbox-constrained. Pinning only changes sidebar placement; it adds neither context nor access rights. [Projects and chats](https://learn.chatgpt.com/docs/projects)

Pinning can make main quickly accessible; unpinning returns a session to its corresponding list. “No chats yet” may reflect how pinned or archived items are organized and should be checked against the specific connection.

Project hover cards show the connection, task count, connection status, and working directory. Session cards show the name, project, and “Work/Chat” label. The green dot on the project card was explicitly labeled “Connected.”

## ChatGPT and Codex Entry Points

The upper-left selector switches product entry points. Official documentation divides ChatGPT into Chat and Work, for conversation, research, and artifact creation, while Codex focuses on development. [Official quickstart](https://learn.chatgpt.com/docs/quickstart)

In the observed switch to ChatGPT, the remote main and current fork remained accessible and continued through multiple exchanges. The sidebar changed from connection grouping to project grouping, and the input prompt became “Use ChatGPT Work.” The Doctor confirmed that current remote persona sessions were all labeled “Work”; “Recents” contained local sessions labeled either “Work” or “Chat.”

Distinguish product entry point, session label, and execution location. This observation established interface changes and conversation continuity. Whether the two entry points change tools or other settings when sending requests was not verified. [Official remote-connection documentation](https://learn.chatgpt.com/docs/remote-connections)

## Entry Points for New Sessions

The Codex new-chat page allows selecting a registered remote project. After selecting the Kal’tsit project, the observed page explicitly displayed “Remote,” the connection name, and permission/model selectors. This is an observed entry point for creating an independent remote persona session; only the selection interface was inspected, with no test message sent.

The ChatGPT Work new-chat page offers “On your computer / In the cloud” and “Choose project”; Chat shows a simplified input box. Official documentation specifies that Work Cloud executes on OpenAI-managed infrastructure, distinct from a self-managed example-server remote connection. [Work Cloud execution](https://learn.chatgpt.com/docs/enterprise/chatgpt-work-cloud-security)

Officially, remote projects support work in an SSH host’s filesystem and shell, consistent with the observed Codex project selector. [Remote connections](https://learn.chatgpt.com/docs/remote-connections#connect-to-an-ssh-host) Whether the ChatGPT new-chat page can access these persona connections through projects remained unverified. This is separate from the verified ability to continue existing remote sessions.

For collaboration, use Codex → New chat → the corresponding remote project, then check the connection and directory before sending. Distinguish accessing an existing remote session from creating a new one.

## How the Doctor Creates Forks

The Doctor usually clicks “Branch into a new chat” below an assistant message. According to the Doctor, a separate session then appears under the corresponding remote connection, initially often retaining the original name with `(2)` appended. The GUI jumps to that branch and displays a continuation marker. An early screenshot showed wording equivalent to “Continued from chat.” The Doctor then renames it `猫毛 - <task objective>` (“cat hair” is the Doctor’s nickname for a fork).

Official documentation defines a fork as a new session created by copying existing history, and the current protocol supports branching through a specified turn. This matches the observed independent-branch behavior. [App Server session lifecycle](https://learn.chatgpt.com/docs/app-server#lifecycle-overview) The precise history cutoff used by the observed GUI action was not tested; the mapping between the button and current server behavior can be checked when needed. The Doctor confirmed that the new branch uses the same persona connection. Renaming identifies the task; Router still manages main identity.

## Operations Relevant to Collaboration

- **Finding and organizing work:** Session menus offer rename, pin, and mark-unread actions. Copy menus offer the working directory, deep link, and Markdown. These help locate tasks and deliver content; confirm the exact export scope when needed.
- **Archiving:** Official documentation says the project menu’s “Archive chats” action archives project sessions in bulk, and settings can restore archived sessions that still exist. This matches the observed menu. [Projects and chats](https://learn.chatgpt.com/docs/projects#organize-projects-and-chats) The Doctor’s system also has automatic cleanup; subsequent retention and deletion follow the Cleanup operations entry point, `../Projects/CodexGlobalCleanup/docs/OPERATIONS.md` (referenced source material, not included in this showcase). The interaction between project-wide actions and main protection was not tested.
- **Execution settings:** The composer displays permission profiles, model selection, and reasoning options. For changes, check the target and effective scope using [permissions and capabilities](PERMISSIONS.md) and [personas and runtime](PERSONA_RUNTIME.md).
- **Materials and outputs:** The composer has an attachment entry point; the right-hand panel displays outputs and sources, helping the Doctor inspect materials and results used in the session.

## Settings Entry Points and Scope

The button with three progressively shorter horizontal lines to the right of settings search provides a host filter. In the observed interface, “All settings” was selected by default and individual persona connections were available. The Doctor confirmed that it could access settings for each of the five personas. The default view mixed client preferences, account options, and runtime settings; determine each setting’s target from the selected host and page description.

| Task | Settings sidebar entry |
| --- | --- |
| Client display and interaction preferences | General, Appearance, Keyboard shortcuts |
| Accessing and managing remote instances | Connections; use the host filter to locate the settings scope |
| Runtime configuration and extensions | Configuration, Plugins; check the target host for the task |
| Finding archived sessions | Archived chats |

Official settings documentation covers categories such as General, Appearance, and Keyboard shortcuts, but the consultation did not locate specific rules for this host filter. Its description therefore remains based on screenshots and the Doctor’s account. [Settings reference](https://learn.chatgpt.com/docs/reference/settings) Verify displayed setting values separately from values actually adopted by the current session. No configuration was changed in this observation.

## Frontend/Backend Collaboration

Kal’tsit understands frontend state through interface information supplied by the Doctor. Troubleshooting first identifies the selected connection, project, session, and exact operation, then checks backend evidence. Screenshots need only cover the current issue.

The existing knowledge supports routine navigation and collaboration. Sharing, sections, project removal, and other controls can be investigated when a task requires them; update the document with confirmed findings.

## Mobile Remote and Same-Host Desktop Access

Pairing requires checking the target persona’s CODEX_HOME and background service. Local desktop sessions, persona connections paired with the desktop, and backend sessions paired directly with the phone are distinct access relationships. Whether an existing connection can be relayed must be tested on the relevant version; success through one entry point does not establish another.

Direct mobile-to-backend access depends on the background service, authentication, and Remote network path, not on keeping the desktop application open. This describes the access mechanism, without recording private device pairings or reachability.

Native Remote message content alone cannot reliably identify a phone or a particular desktop as its source. Rely on the Doctor’s explanation or trusted per-turn markers. Distinguish Telegram/Feishu Router markers from native entry points.

### Known Boundaries of Mobile Settings

- The relationship between Custom (config.toml) in the mobile permission menu and named configurations must be checked for the specific version. The display alone does not establish the exact effective configuration; verify actual permissions at turn boundaries. Do not equate Approve for me, Full access, and persona-networked.
- Whether and how Personalization settings such as tone, Custom instructions, and Fast answers are injected into existing persona Remote turns must be checked against the actual version.

### Quitting the Application Versus Signing Out of a Connection

Closing the desktop application here explicitly means macOS Quit (⌘Q). The connection menu’s “Sign out” action is a separate operation, not a substitute for quitting the application. Its authentication effects require independent verification.

Check frontend, authentication, and service state separately when a connection fails. An independent read-only observation channel can support a client-side maintenance assistant in preparing recovery instructions. The owner executes authorized authentication or service operations; after recovery, verify the original session’s response and other entry points separately. A successful recovery establishes only that failure path, not coverage of other failures.
