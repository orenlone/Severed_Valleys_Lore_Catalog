# Ingestion Records

Create one record per processed intake batch using
`templates/ingestion-record.md`. The record preserves original filenames,
checksums, outcomes, transformations, stable IDs, final paths, conflicts, and
unresolved items.

For adventure-bearing batches, the same record also preserves source families,
near-duplicate analysis, the provisional adventure-candidate registry,
identity outcomes, source contribution types, protected-source review, and
retrospective reconciliation. Do not create a separate permanent dossier for
those working decisions.

## Current state

One completed batch record is present:
`ingest-20260809-main-lore-npcs-tokens.md`. It accounts for all 109 supplied
inputs: 23 source documents and 86 token images. No payload from that completed
batch remains in `dump/`.

Future ingestion records must describe transformations into the established
catalog structure. They do not authorize schema, taxonomy, template,
validator, or directory redesign.
