# Citations

[中文](../../../../../facilities/workspaces/CodexSpace/Private_Muelsyse_Research/Citations/README.md) | English

A working research-literature library for locating papers, assessing the claims they support, and extracting accurate citation entries. Each paper is stored as a maintainable Markdown card. Card conclusions link to evidence locations, with reading scope and verification status clearly visible.

## Task Entry Points

| Task | Entry point |
| --- | --- |
| Find papers, seek evidence for writing, read existing cards | [ReadSpec.md](ReadSpec.md) |
| Add cards, verify or correct content, record findings from rereading | [WriteSpec.md](WriteSpec.md) |
| Create a card skeleton | [CARD_TEMPLATE.md](CARD_TEMPLATE.md); WriteSpec defines fields |
| Configure ADS, search bibliographic identity, obtain BibTeX | [ADS/README.md](ADS/README.md) |

Enter the relevant specification for the current task. When persistent updates are needed, enter the writing workflow within the scope authorized for the workspace.

## Organization

- `papers/<initial>/<paper_id>.md`: paper cards, filed under A–Z by the Latinized initial of the first author's surname or group-author name; create directories as cards require them.
- `ReadSpec.md`: reading and search protocol.
- `WriteSpec.md`: card schema, maintenance protocol, and write checks.
- `CARD_TEMPLATE.md`: filling skeleton corresponding to the schema.
- `citations.py`: local read-only search, layered reading, and BibTeX extraction tool; usage is in ReadSpec.
- `ADS/`: ADS bibliographic client, configuration, and usage documentation; supplies verifiable exported entries for cards.

Cards are the maintained source of literature records. Search results and tool-generated indexes are derived views. A project's bibliography stores its adopted citation versions; its task determines when to update them.

## Specification Responsibilities

WriteSpec centrally maintains fields, statuses, and content-update rules. ReadSpec describes how to perform reading tasks using them; the template stays aligned with the schema. Higher-level workspace rules enter the literature library through this README.

*Showcase note: the documented `citations.py` and ADS client scripts are not included in this snapshot.*
