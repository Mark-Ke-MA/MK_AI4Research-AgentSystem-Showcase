# Permissions and owner policy

English | [简体中文](../../facilities/permissions/README.md)

The reference implementation distinguishes task authorization, declared filesystem/network capabilities, and actual OS/sandbox enforcement. Technical write access does not imply authorization to modify files in the current turn.

The base profile permits the persona's own workspace and shared work roots; owner-reviewed, exact read/write roots extend access when needed. Installed toolchains are readable/executable, while outputs and temporary caches go to authorized locations. `persona-networked` retains filesystem boundaries and allows command access to public network destinations while still restricting local and private-network targets. Built-in web search is a separate capability.

Message bridges use the base profile and cannot wait for interactive approval; the native GUI can host owner review. User preference configuration is separate from Router permission overrides. The reference implementation automatically rejects file-change approvals that it cannot reliably handle, failing closed. This is a compatibility measure, not a universal limitation of all Codex environments.

The original [`owner-policy/example-role/`](../../facilities/permissions/owner-policy/example-role/) contains synthetic examples of exact directory lists in the line-by-line format described by the private runbook. `/example/operator` represents a hypothetical owner home; additional writable paths stay within that home. These paths are intentionally not deployable: they show structure, not installation steps. Actual rendering and validation remain in private Router tooling.

Observer is a separate boundary: its SSH key forces fixed read-only operations. An independent assistant must also be isolated from the owner's full-access private keys, SSH agent, and reused connections. See [Observer](../observer/README.md).
