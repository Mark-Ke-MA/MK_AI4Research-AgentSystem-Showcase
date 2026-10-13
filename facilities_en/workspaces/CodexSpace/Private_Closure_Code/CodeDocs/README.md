# CodeDocs

English | [简体中文](../../../../../facilities/workspaces/CodexSpace/Private_Closure_Code/CodeDocs/README.md)

Closure's long-term code knowledge base. It is neither a source mirror nor a conversation log. It retains design, scientific intent, data contracts, source boundaries, and verification state that become clear only across files.

## Organization

CodeDocs is first partitioned by research stage, matching `Projects/`:

```text
CodeDocs/
├── README.md
├── CodeDocs_Dashboard.base
└── example-stage/
    ├── architecture/
    ├── pipelines/
    ├── paper1/
    ├── paper2/
    ├── paper3/
    └── history/
```

Future `example-next-stage/`, completed `example-prior-stage/`, and similar directories should sit alongside `example-stage/`, rather than mixing paths, dependencies, and scientific assumptions from different stages into one set of cards.

## Authority boundaries

- Current behavior: source, configuration, and actual data formats take precedence.
- Current operations: project-adjacent READMEs take precedence.
- Cross-module explanations: active CodeDocs.
- Past events: `history/`, for traceability only.

When CodeDocs conflicts with source, do not paper it over with compatibility explanations. Mark the conflict and correct the documentation or open a separate code task.

## Metadata

Active references use:

```yaml
doc_role: canonical | guide | reference
status: active
science_basis: published-manuscript | submitted-manuscript | working-project | mixed
science_source: "short source identity"
science_reviewed_at: YYYY-MM-DD | null
static_verified_at: YYYY-MM-DD | null
runtime_verified_at: YYYY-MM-DD | null
science_verified_at: YYYY-MM-DD | null
verified_against:
  - Projects/...
code_paths:
  - Projects/...
```

Use `science_basis`, `science_source`, and `science_reviewed_at` only when a document provides scientific explanation. They identify its basis and when it was read; they do not claim independent validation of paper results. History uses `doc_role: history` and `status: historical`. Empty runtime/science verification dates mean no verification and cannot be inferred from static or source review.

## Retrieval

Read the research-stage README first, then enter architecture, pipeline, or Paper material. The current scale does not require a separate RAG deployment. With clean metadata, paths, and responsibilities, full-text retrieval or an embedding index can later be generated mechanically without dictating documentation structure.

`CodeDocs_Dashboard.base` is an optional Obsidian Bases view. It does not participate in documentation authority order, with or without Obsidian.
