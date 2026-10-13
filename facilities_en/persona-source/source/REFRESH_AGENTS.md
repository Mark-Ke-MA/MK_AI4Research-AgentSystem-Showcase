# Rendering and deploying persona instructions

English | [简体中文](../../../facilities/persona-source/source/REFRESH_AGENTS.md)

`refresh_agents_md.py` is a manually triggered, deterministic release tool. Source files, release artifacts, and adoption in the runtime environment are accepted separately. The script generates files and deploys them atomically; the owning workflows manage service and session lifecycles.

## Input modes

The script explicitly registers supported personas and their input modes:

| Target | Mode | Canonical input |
| --- | --- | --- |
| kaltsit, muelsyse, theresa, closure, amiya | composed | Root USER.md, TEAM.md, ENVIRONMENT.md, RULES.md, plus the persona's SOUL.md |
| zoot | standalone | zoot/AGENTS.md |

Composed mode orders sections as “Understanding the user,” “Identity and persona,” “Persona team,” “Environment,” and “Working guidelines.” It removes each component's opening level-one heading, demotes internal headings by one level, preserves fenced code, and normalizes line endings to LF. SOUL holds identity, persona and expression, and the absolute paths to the persona's STRUCTURE and WORKFLOW; shared RULES holds common behavioral rules.

Standalone mode uses `STANDALONE_SOURCES` to explicitly identify a complete source file within the persona directory. After validation, it copies that file byte for byte, without composing shared layers or adjusting headings or line endings. Missing input is an error. A new agent's name and mode must be reviewed before registration in the script.

Both modes validate regular non-symlink files, current-user ownership, permissions that are not group/world writable, nonempty UTF-8, NUL characters, the 24 KiB output limit, and existing retired-framework markers. Source digests are derived from the data actually read in that run.

## Usage

Default deployment from the installed location:

```bash
python3 ~/.codex-agents/refresh_agents_md.py --agent kaltsit
```

| Argument | Behavior |
| --- | --- |
| `--dry-run` | Read, render, and validate; create no locks or other files and do not access the runtime |
| `--compile-only` | Save release and compiled files without accessing the runtime |
| `--check` | Read-only comparison of rendered source, compiled files, and runtime; return 0 if equal, 1 if different |
| None of the above | Save a release, update compiled files, back up unrecorded old runtime instructions, and atomically replace runtime AGENTS.md |
| `--homes-root /absolute/path` | Specify the parent directory containing each agent's runtime directory |

Input or execution errors return 2. Deployment requires the target runtime directory to be initialized already; the script does not create CODEX_HOME. Write modes serialize through a lock under the source root.

The formally installed script defaults to `~/.codex-homes/`. Deployment and `--check` from a working copy require an explicit `--homes-root`, making the test target visible. For isolated tests, first prepare source copies and initialized test homes in temporary locations, then use this argument. Do not target real runtimes for isolated tests.

## Releases and traceability

- After changing canonical inputs, preview, then compile and review, and finally deploy within authorization. Shared-layer changes affect all composed personas; ZOOT updates independently.
- `<agent>/releases/<release>/` retains AGENTS.md and a manifest; `compiled/` contains copies of the most recent compiled result. The manifest records the format version, input mode, source digests, and output digest.
- Reuse a release when both the artifact and provenance record match. A changed provenance record produces a new release. Existing history is retained.
- Output includes only the target, status, byte count, short digests, and release identifier. Review the content in the compiled file.
- `--check` proves on-disk consistency; actual adoption by a running system is confirmed through a new turn or the owning service's acceptance process.

Keep this script and its documentation updated together. System-level responsibilities and operational entry points are described in Router's `docs/40-codex-agents/PERSONA_SOURCE_OF_TRUTH.md`.
