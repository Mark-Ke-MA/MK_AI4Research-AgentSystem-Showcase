# Literature Writing and Maintenance Protocol

[中文](../../../../../facilities/workspaces/CodexSpace/Private_Muelsyse_Research/Citations/WriteSpec.md) | English

This file defines the card schema and maintenance rules. Use [CARD_TEMPLATE.md](CARD_TEMPLATE.md) to create cards; reading procedures are in [ReadSpec.md](ReadSpec.md). Additions and edits stay within the task scope authorized for the workspace.

## 1. Paper Identity and Directories

Maintain one card per paper, confirming identity through DOI, arXiv identifier, ADS bibcode, title, authors, and related information. Link preprint and journal versions of the same work in the same card; separately record the versions used as reading evidence and bibliographic sources.

Card paths are `papers/<initial>/<paper_id>.md`. The directory initial comes from the Latinized first-author surname or group-author name, with accented letters mapped to their base letters. File identity takes the form `<FirstAuthor><YYYY>_<ShortTitle>`, consisting of letters, numbers, and underscores. Generate it at creation from known authorship, bibliographic year, and a short title, extending the title identifier if names collide.

Keep `paper_id` stable after creation; express publication-information and BibTeX-key updates in their respective fields. If identity or path genuinely needs correction, update references to it within the library as well.

## 2. YAML Metadata

Store metadata as YAML front matter at the start of the file. Retain the fields listed in the template. Use `null` for unknown scalars and `[]` for empty collections. Dates use quoted `YYYY-MM-DD`; use consistent YAML quoting for strings.

| Field | Definition |
| --- | --- |
| `schema_version` | Current structure version, integer `1`; identifies field or structural changes |
| `paper_id` | Stable card identifier, matching the filename stem |
| `title` | Current bibliographic title |
| `first_author` | First-author surname or group-author name; complete authorship is retained in BibTeX |
| `year` | Year of the currently cited version, preferably the formal publication year |
| `doi`, `arxiv`, `ads_bibcode` | Paper identifiers; the specific version actually read is recorded in the body |
| `bibtex_key` | Key of the card's BibTeX entry, independent of `paper_id` |
| `topics` | Short, reusable topic tags; prefer existing tags and lowercase hyphenated English |
| `aliases` | Common aliases, abbreviations, or wording in another language that helps search; fill as needed |
| `reading_scope` | Reading coverage represented by existing records; values below |
| `bib_status` | Bibliographic verification status; values below |
| `content_status` | Scientific-content verification status; values below |
| `created`, `updated` | Card-creation and latest substantive-maintenance dates |

Values of `reading_scope`:

- `metadata`: bibliographic information only.
- `abstract`: scientific content based on the abstract.
- `targeted`: based on selected body text, figures, tables, or appendices.
- `fulltext`: an explicit complete-reading record exists.

This field summarizes accumulated reading coverage. Specific versions, locations, and evidence belong under Reading Basis. Later targeted rereading can supplement an earlier full reading; version-specific records indicate whether a newer version was read in full.

Values of `bib_status`:

- `pending`: bibliographic identity or fields still need checking.
- `verified`: identity and fields have been checked against a recorded ADS export or an entry confirmed by Doctor.

Values of `content_status`:

- `unverified`: recorded scientific content has not yet been fully checked against its basis, or scientific content has not yet been established.
- `partial`: some content is verified and the unverified portions are explicitly marked.
- `verified`: all existing source conclusions, conditions, and locations in the card have been checked against their recorded basis.

Maintain bibliographic and scientific-content verification independently. Content verification means fidelity to the card's sources, not independent empirical validation of the paper's conclusions. Keep bibliographic information shared by search metadata and BibTeX consistent when updating it.

## 3. Three-Layer Body Schema

Cards use the level-two headings Search Summary, Core Card, and Supplementary Question Records in that order, together with the template's level-three headings, for human and tool navigation.

*Translation note: these English heading names translate the Chinese schema labels. The original tool's parser is not included or adapted here; this English template does not establish compatibility with it.*

### Search Summary

- **One-Sentence Description**: summarize the scientific question and main contribution.
- **Citation Uses**: list concise claims the paper can support, pointing to conclusion identifiers in the core card or supplementary-question identifiers. Mark uses still awaiting verification.
- **Key Limitations**: retain the conditions most important to candidate selection and citation assessment; put detailed limitations in the core card.

The search summary should independently support candidate selection, with a basis in the body for every scientific statement. Topic tags aid discovery; citation uses express specific evidential purposes.

### Core Card

- **Reading Basis**: record source links or locatable materials, version, check date, and reading scope. Consolidate repeated readings by version and coverage, retaining information needed to explain current conclusions.
- **Scientific Question and Methods**: explain the research question, data or simulations, key methods, and assumptions, at the detail needed for citation assessment.
- **Key Conclusions**: use stable identifiers `C001`, `C002`, and so on. Record each conclusion, applicability conditions, evidence location, and verification status. Evidence locations must identify at least a section, figure, table, equation, or appendix; specify the version when several exist.
- **Applicability Boundaries and Research Connections**: add inference scope and important limitations. Explicitly label connections to other research and your own inferences as interpretation, and identify the results supporting them.
- **BibTeX**: retain one complete `@type{key, ...}` entry for the paper in a single `bibtex` code block. Metadata `bibtex_key` must match the entry key. Outside the block, record source, export settings, and version or check date. The consuming project determines display style; the library retains full bibliographic information.

A card may initially contain only bibliography data. Leave scientific-content sections empty and let statuses reflect actual coverage. Favor reusable summaries and evidence locations in the body; information value determines length.

### Supplementary Question Records

This section may be empty when a card is created. Consider adding or updating a record only when the existing card cannot answer a task question and rereading the source for that purpose yields reusable information.

Each record uses this structure:

```text
### Q001｜<Question title>
- Check date:
- Source and version:
- Answer:
- Evidence location:
- Applicability boundaries:
```

Question identifiers remain stable and unique. Titles must be independently useful for search. Answer and applicability boundaries together must not exceed 300 Chinese characters or 180 English words; list identifiers, dates, and evidence locations separately. Use the dominant language's limit for mixed-language text.

For further investigation of the same question, prefer updating the existing record, retaining version or condition notes needed to understand changes. If the source does not answer the question, record that only when the explicit search scope and finding have reusable value. Distinguish “not explained in the examined scope” from a conclusion demonstrated by the paper.

Promote broadly applicable new understanding into the core card and search summary. Correct errors at the relevant location and in corresponding citation uses; supplementary records retain question-specific elaboration.

## 4. Routine Maintenance Workflow

1. **Confirm identity and task scope**: locate an existing card or establish the need for a new one; clarify the bibliography information or scientific question required now.
2. **Choose the necessary reading scope**: use abstract, targeted, or full-text reading according to the task, recording the actual basis.
3. **Fill or update relevant content**: maintain stable identifiers, evidence locations, and statuses; place corrections and additions in the appropriate layers under the rules above.
4. **Check consistency across layers**: search summary, conclusions, supplementary records, and BibTeX must each be accurate and their connections valid.
5. **Complete write checks**: check structure, references, and change scope, and update the substantive-maintenance date.

Update dates and records for substantive additions, corrections, or verification. Simply opening a card, citing an existing conclusion, or reconfirming the same information leaves the existing record unchanged.

### Division of Work for Full-Paper Reading and Card Creation

**When a task requires reading a complete paper and generating a card, delegation to a subagent is mandatory.** Doctor has preauthorized this type of delegation; dispatch it directly. If the main agent genuinely needs to read the entire paper itself, explain why the current task requires the full original in the main context. Handle ordinary card searches, bibliography maintenance, and targeted checks according to actual needs.

Delegate with the minimum necessary context, supplying a standalone task brief containing:

- **Objective and materials**: paper identity, target version, material paths or source links, and the scientific questions to answer; include the existing card path and necessary context when maintaining a card.
- **Specification entry points**: explicit paths to ReadSpec, WriteSpec, and CARD_TEMPLATE, requiring actual coverage in the reading basis and evidence locations for conclusions.
- **Operational scope**: authorized reading, networking, and writing scope, and the specific delivery path. For batches, assign nonoverlapping card-write scopes; the main agent maintains shared specifications.
- **Completion criteria**: cards or review-ready content to deliver, verification priorities, and unresolved questions to return when materials or evidence are insufficient.

The subagent creates or updates cards at the authorized target location. If saving to disk has not been authorized, specify review-ready content or another approved delivery method before dispatch. Use these materials as context for the independent task; inheriting the entire main conversation is unnecessary.

On normal completion, the subagent briefly returns card paths, the actual versions and scope read, verification status, key findings, and open issues to the main agent. Detailed conclusions remain in the delivered cards, which the main conversation reads as needed.

The main agent checks card structure, statuses, and citation-entry consistency, and verifies conditions and evidence locations for task-critical conclusions. Resolve doubts through targeted rereading or follow-up with the subagent. After acceptance, report results and remaining matters to Doctor.

Reading materials, saving files, and other operations follow the current task and workspace authorization. The preauthorization above covers subagent delegation for full-paper reading and card creation.

### Bibliographic Data and Project Citations

Use ADS Export Citation's BibTeX export as the canonical bibliographic source, or an entry confirmed by Doctor. Locate the ADS record by paper identity, check preprint versus journal versions, and retain the original export and its source. If the source has not yet been obtained, leave the BibTeX area empty and keep `bib_status` at `pending`; maintain scientific content independently according to actual reading progress.

ADS export settings affect author lists and keys. Use settings that retain the complete author list in the ADS record, record the key format, and copy the returned key into metadata. Follow the [official ADS API documentation](https://github.com/adsabs/adsabs-dev-api) and [export instructions](https://adsabs.github.io/help/actions/export) for interface and authentication implementation; retain export settings in the entry's provenance record.

See [ADS/README.md](ADS/README.md) for client configuration, commands, and export integration. After successful retrieval, check paper identity, version, and shared fields before determining bibliographic verification status. Record export source, settings, and retrieval date outside the BibTeX code block.

When updating bibliography data, check identity and shared fields. Stable card identity, ADS bibcode, and BibTeX key serve distinct lookup and citation purposes; distinguish entries sharing a key through paper identifiers.

When supplying citations to a specific project, select its required entries and maintain its bibliography with explicitly adopted keys and citation versions. Card updates and project updates are determined by their respective tasks.

## 5. Write Checks

- Filename, directory, and `paper_id` follow identity rules; metadata fields, types, and status values are valid.
- Reading scope, versions, and verification statuses are accurate; content awaiting verification is identifiable.
- Claims in the search summary resolve to valid `C` or `Q` identifiers, with conditions consistent with the body.
- Conclusions have evidence locations; source conclusions and interpretation are clearly distinguished; supplementary records meet their trigger conditions and length limits.
- BibTeX key, identifiers, and shared bibliography information agree with metadata, and sources are traceable.
- Related links remain valid after changes, and the modification scope matches the current task.
