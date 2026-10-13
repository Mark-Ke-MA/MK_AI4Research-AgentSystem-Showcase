# ADS Bibliographic Client

[中文](../../../../../../facilities/workspaces/CodexSpace/Private_Muelsyse_Research/Citations/ADS/README.md) | English

`ads.py` provides agents with paper-identity search and complete BibTeX export. First check local cards under [ReadSpec](../ReadSpec.md). Use this tool when bibliography data needs retrieval or updating; [WriteSpec](../WriteSpec.md) governs writing it back.

*Showcase note: `ads.py` and `test_ads.py` are not included. This document preserves the original client's operating instructions.*

## Invocation

Requires Python 3.10 or newer and uses only the standard library. Commands below are relative to this directory; use the script's full path from other working directories. Replace uppercase argument placeholders with actual values.

```sh
python3 ads.py search --doi 'DOI'
python3 ads.py search --arxiv 'ARXIV_ID'
python3 ads.py search --bibcode 'BIBCODE'
python3 ads.py search --query 'ADS_QUERY' --limit 5
python3 ads.py export 'BIBCODE_1' 'BIBCODE_2'
```

- Choose one input method per `search` call. `--query` accepts ADS query expressions based on public bibliographic information. Up to 5 candidates are returned by default; `--limit` permits 1–50.
- `--arxiv` accepts identifiers with or without the `arXiv:` prefix and removes the version suffix when querying. Record the version actually read separately on the card.
- `export` accepts confirmed bibcodes, up to 50 per call, deduplicating repeated inputs. First query to check old identifiers or preprint/journal relationships; export with the target record's current bibcode.
- Requests time out after 20 seconds by default. Use `--timeout` before the subcommand to set 1–50 seconds. Each invocation makes one service request; the task determines retries after failure.

The client reads credentials internally. The public example uses `/example/credentials/service-token`, a synthetic path that does not point to actual credentials on a private device. The main agent and subagents assigned reading-card tasks use the same entry point; provide this README's path and authorized operational scope when delegating.

## Output and Integration

Service results are JSON on standard output. Operational errors are JSON containing `code` and `message` on standard error. The command-line parser explains argument errors.

| Result | Interpretation and handling |
| --- | --- |
| `status=ok`, exit code `0` | Completed normally; zero search matches is also normal |
| `status=partial`, exit code `2` | Export partially succeeded; retain successful entries and handle missing items by their individual errors |
| `status=error`, exit code `2` | Handle the reported cause, distinguishing service failure from missing literature |

Search returns total matches, returned count, and candidate titles, authors, years, identifiers, publication information, and ADS links. Use them to confirm identity and citation version, checking further if material ambiguity remains.

Export `results` contains per-paper status, `bibcode`, `bibtex_key`, complete `bibtex`, and `ads_url`; batch fields `source`, `retrieved_at`, and `export_settings` record provenance. After JSON decoding, `bibtex` preserves original ADS text, including newlines and LaTeX escapes. Entries are associated with requested bibcodes through keys; missing entries are reported individually, while unknown or duplicate keys produce errors.

Exports use complete author lists (`maxauthor=0`), bibcode keys (`keyformat=%R`), and input order (`sort="no sort"`); journal formatting follows ADS defaults. See the [ADS export service](https://github.com/adsabs/export_service#api) and [format documentation](https://adsabs.github.io/help/actions/export) for interfaces and formatting.

When writing back to a card:

1. Check the exported entry's paper identity, version, and shared bibliographic fields.
2. Put complete `bibtex` in the card's code block, updating `ads_bibcode`, `bibtex_key`, and related metadata. Outside the block, record source, settings, retrieval date, and selected version.
3. Update bibliographic verification status and maintenance date under WriteSpec, then run `citations.py check` for structural checks. Maintain scientific-content verification independently.

Specific writing tasks extract required entries from cards and determine the project's adopted citation versions and keys.

## Diagnostics and Maintenance

Use `python3 ads.py check` as needed to check credential existence, file attributes, and permissions. Add `--online` to verify actual authentication at the query endpoint. Verify the export endpoint by exporting a target paper.

| Failure | Handling |
| --- | --- |
| Missing credentials, invalid format or permissions, authentication failure (401) | Ask Doctor to maintain credentials through the interactive terminal's `configure` entry point |
| Access denied (403) | Check ADS account access eligibility |
| `network` | Check CLI networking authorization for the current turn and connectivity; this result cannot determine token validity |
| Rate limit (429) | Refer to returned limit information and handle unfinished items later |
| `missing_record`, `identity_mismatch` | Recheck the target version and current bibcode |
| Response-format, HTTP, or redirect errors | Check service status and interface before deciding whether to retry |

Credential directories use `0700` and files `0600`, and Git ignore rules exclude them. Handle credentials separately when migrating or sharing the tool. See the [official ADS authentication documentation](https://github.com/adsabs/adsabs-dev-api#access).

After modifying the client, run `python3 -B test_ads.py` for offline verification. For service-interaction changes, additionally verify actual queries and exports.
