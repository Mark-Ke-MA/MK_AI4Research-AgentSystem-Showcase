# Persona sources — translations of redacted originals

English | [简体中文](../../facilities/persona-source/README.md)

[source/](source/) presents the structure of persona sources. Shared [USER](source/USER.md), [TEAM](source/TEAM.md), [ENVIRONMENT](source/ENVIRONMENT.md), and [RULES](source/RULES.md), the five personas' SOUL files, and ZOOT's standalone AGENTS are based on the original files. This English edition translates their full text rather than summarizing rules; the Chinese edition preserves the original wording apart from privacy redaction and synthetic environment examples.

Persona expression and existing older descriptions are preserved in translation. Personal details and account paths use placeholders; device roles use explicitly synthetic examples. These names and paths do not identify real reachable devices.

[REFRESH_AGENTS.md](source/REFRESH_AGENTS.md) and the original [refresh_agents_md.py](../../facilities/persona-source/source/refresh_agents_md.py) describe and implement manually triggered rendering, compilation, and deployment. They are facilities being showcased, not installation instructions for this repository. Deployment writes to the specified runtime environment; reading the design does not require running the script. The executable remains with the original sources; these English documents do not form a separate deployment source tree.

Each persona directory in the original facility retains empty `compiled/` and `releases/` placeholders to illustrate the relationship between source files and generated instructions. Browse workspace rules in the [workspace facility](../workspaces/README.md).
