# Templates

Templates are authoring examples for schema version 2. Copy the nearest typed
template rather than starting from the generic record.

`adventure.yaml` is suitable for a seed and keeps all later structure in the
same record. Advancing its `development_stage` requires the gates in
`docs/architecture/ADVENTURE_INFORMATION_MODEL.md`.

Every template includes common source references, claims, full provenance, and
publication fields. Empty arrays mean no supported value is currently known;
they are not permission to invent one.

`manuscript.md` and `ingestion-record.md` use validated YAML front matter.

## Current state and use

The directory contains 14 typed YAML templates plus the maintained Markdown
templates for manuscripts, ingestion records, continuity conflicts, and canon
decisions. These templates match the schema-version-2 architecture used by all
current records.

Future agents should copy the nearest template during ingestion. They must not
redesign templates or create a parallel template system unless the operator
explicitly commissions structural work.

Use `deity.yaml` only for non-actor cosmological patrons. Do not place a deity
ID in a scene participant list; link it through an adventure's `deity_ids`.
