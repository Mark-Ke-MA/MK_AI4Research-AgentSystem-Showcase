# Literature Reading Protocol

[中文](../../../../../facilities/workspaces/CodexSpace/Private_Muelsyse_Research/Citations/ReadSpec.md) | English

This file defines search, progressive reading, and citation assessment. See [WriteSpec.md](WriteSpec.md) for field and status meanings.

## 1. Derive the Search Target from the Task

When seeking support for writing, first identify the claim and its applicability conditions, then derive search concepts such as objects, physical processes, methods, or observables.

When finding a remembered paper, prioritize clues such as author, year, identifiers, title fragments, and distinctive results. Initial-letter directories support manual browsing; search covers all of `papers/`.

Map task terminology to existing topic tags and common aliases. If no candidates appear, vary word forms, synonyms, or combinations of conditions. Results describe matches to the current query, not a definitive judgment about whether the literature exists.

## 2. Enter Three Content Layers as Needed

### Layer One: Metadata and Search Summary

Read paper identity, topic terms, reading and verification status, the one-sentence description, citation uses, and key limitations. Use these to shortlist a few candidates before deciding which require deeper reading.

Search output should retain stable identifiers, file paths, matching evidence, and statuses so the next step can directly locate the cards. Present a small set of the most relevant results by default; expand further as the task requires.

### Layer Two: Core Card

For candidates intended for actual use, read the methods, data, conclusions, conditions, and evidence locations relevant to the claim, and confirm the paper version. Extract BibTeX when citation entries are needed.

The support offered by a card conclusion is limited to its evidence and conditions. Full-text reading status describes coverage; verification status describes how thoroughly the recorded content has been checked. Actual claims must still correspond to specific evidence.

### Layer Three: Supplementary Question Records

Default search may return matching question identifiers and titles; expand answers as needed. Read a record when it relates to the current question, a citation use points to it, or the first two layers are insufficient.

If records differ in version or conditions, judge them against the source and applicability conditions needed for the current claim.

## 3. Rereading Sources and Assessing Citations

When existing cards provide clear conclusions, conditions, and locations, use that information to complete the task. Reread necessary source sections when evidence locations are missing, a card still needs verification, the source version has changed, or the current question exceeds recorded coverage.

Begin with relevant sections, figures, tables, or appendices. Read the full text when the task requires comprehensive understanding, using the reading division of work in WriteSpec.

Distinguish source conclusions, inferences, and plans in writing. Match statement strength to the source's evidence type, model assumptions, sample, and uncertainties. Topic matches shortlist candidates; specific evidence supports claims.

When extracting BibTeX, confirm identity and version match the intended paper. Retain traceable identifiers when delivering citations, and evidence locations for precise numbers, technical conditions, or important qualifications.

When local bibliography data is absent or needs reacquisition, locate the record and export it through the [ADS client](ADS/README.md). After checking identity and version, integrate it into the card under WriteSpec. Continue to use `citations.py bib` for local extraction of existing entries.

A writing handoff includes paper identity, complete BibTeX, card key, bibliographic verification status, and evidence supporting the current claim. The project checks existing entries by DOI, arXiv, or ADS bibcode, determines the key actually used within the project, and then uses it in manuscript citations. The card key is the key of the extracted entry; the project workflow determines its own key and update process.

When rereading yields reusable knowledge or reveals errors in an old card, use WriteSpec to determine what to add or correct, and maintain it within the authorized scope.

## 4. The Search Tool's Reading Contract

Search tools default to matching and returning metadata and search summaries. Supplementary question identifiers and titles participate in discovery; answer text is read through explicit selection. When broadening scope to core-card content or other layers, distinguish the searched scope and hit location.

Reading local files and supplying content to the conversation are separate layers: tools may inspect many files, while output retains task-relevant candidates and passages. Present metadata matches, topic matches, and factual support separately for the reader's judgment.

Search views are extracted from cards. Commands, ranking, and index implementation evolve with the tool; this protocol governs reading scope, traceability, and output granularity.

## 5. Local Script Usage

The entry point is `citations.py` in the same directory. It requires Python 3.10 or newer and PyYAML. It reads local cards and outputs JSON, building an in-memory search view from the cards on each invocation. Default paths resolve relative to the script directory, independently of the caller's working directory.

*Showcase note: `citations.py` is not included. The commands below document its original usage.*

The commands assume `Citations/` as the current directory; replace `PAPER_ID`, `QUERY`, and `KEY` with actual values:

```sh
python3 citations.py search "QUERY"
python3 citations.py show PAPER_ID --section summary
python3 citations.py show PAPER_ID --section core
python3 citations.py show PAPER_ID --section questions
python3 citations.py show PAPER_ID --section Q001
python3 citations.py bib PAPER_ID
python3 citations.py check
```

- `search` defaults to metadata, search summaries, and supplementary-question titles, returning at most 5 candidates. Multiple term arguments must all match by default; use `--match any` for any-term matching. Text inside quotes is matched as one contiguous phrase.
- Filters are `--author` (first-author surname fragment), `--year` (four-digit year), `--key` (exact BibTeX key), and `--topic` (topic tag). Filters intersect and can be combined with search terms; `--limit` adjusts result count. With no query conditions, candidates are listed.
- `--scope core` adds the core card to default scope; `--scope questions` adds supplementary answer text; `--scope all` adds both. Search ignores case, Latin accents, and punctuation differences. Tags, aliases, or query expansion connect synonymous concepts.
- Candidates include identity, card key, verification status, one-sentence description, citation uses, and matched fields. Long snippets are truncated with ellipses; use `show` for complete content. Scores indicate only lexical-match ranking.
- `show` defaults to the search summary. `questions` lists only question identifiers and titles; specifying an identifier such as `Q001` reads its answer. `all` explicitly reads the entire card body.
- `bib` accepts multiple `PAPER_ID` values, returning each complete entry, identity, key, and verification status. Newlines and backslashes are JSON-encoded; the decoded `bibtex` field preserves the original text inside the code block. Use this field when writing to a project, rather than truncated search snippets.
- `check` checks fields and types, structure, identifier uniqueness, and BibTeX-key consistency. Scientific verification still follows the reading protocol.

The global `--root` option, placed before the subcommand, selects another literature-library root. Normal results go to standard output; structural or lookup errors go to standard error with exit code 2. An empty library or no matches produces an explicit zero count.
