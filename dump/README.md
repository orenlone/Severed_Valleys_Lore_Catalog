# Intake Queue

Place unprocessed source material in a dated folder directly inside `dump/`:

```text
dump/YYYY-MM-DD-short-batch-name/
```

Follow `docs/guides/DUMP_AND_INGESTION_WORKFLOW.md`. Files are moved out after
processing. The queue is not canonical content and is not a permanent archive.

Adventure-bearing batches also follow
`docs/guides/ADVENTURE_INGESTION_AND_RECONCILIATION_PROTOCOL.md`, including
source-family grouping, concept reconciliation, and the pilot approval gate.

## Current state

The queue currently contains no intake payload. The initial 23-document and
86-token batch has been processed into manuscripts, catalog records, and
canonical asset storage, with provenance retained in its ingestion record.

Future agents should process new operator-supplied batches through the existing
schemas, templates, indexes, and ingestion workflow. A difficult source mapping
is not permission to redesign the repository; preserve the source and record
the unresolved mapping for operator review.
