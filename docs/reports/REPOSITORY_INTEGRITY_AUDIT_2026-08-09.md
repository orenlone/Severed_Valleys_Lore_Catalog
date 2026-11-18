# Severed Valleys Repository Integrity Audit — 2026-08-09

## Scope

This audit covers the complete working repository after the initial lore, NPC,
and token ingestion. It excludes Git's internal object store, the ignored local
`.validation-venv/`, and ignored Python cache files because those are execution
state rather than repository content.

Baseline commit: `860da8725cf46b365dd7f7c8e68be5b94e427b52` on `main`.
Remote: `origin` at
`https://github.com/orenlone/Severed_Valleys_Lore_Catalog.git`.

## Audit method

The audit mechanically read every in-scope file and checked:

- UTF-8 text decoding and YAML/JSON parseability;
- JSON Schema, taxonomy, template, manuscript, ingestion-record, index,
  relationship, location-ancestry, and stable-reference integrity;
- unique record IDs and one-to-one index coverage;
- case-insensitive path collisions, unsafe path length, zero-byte residue, and
  exact duplicate payloads;
- local Markdown link targets;
- asset-record paths, byte sizes, SHA-256 values, image signatures, dimensions,
  subject references, and reverse asset links;
- unrecorded media, processed intake residue, temporary files, and ignored
  cache behavior;
- obvious committed credential and private-key patterns;
- Git branch, remote reachability, upstream divergence, LFS availability, and
  object-reference integrity; and
- every README's description of the populated repository.

## Final inventory

| Maintained content | Count |
| --- | ---: |
| Catalog records | 704 |
| Adventures | 228 |
| NPCs | 149 |
| Creatures | 44 |
| Deities | 2 |
| Locations | 168 |
| Asset records | 86 |
| Token images | 86 |
| Other catalog record types | 29 |
| Source manuscripts | 23 |
| Ingestion records | 1 |
| JSON Schemas | 18 |
| YAML templates | 14 |
| Maintained indexes | 2 |
| README files after this audit | 18 |

All 704 catalog records and all 23 manuscripts remain `draft`.

## Corrections made

1. Updated every existing README to describe its current populated contents,
   responsibilities, and ingestion boundary. Added a routing README for the
   existing `docs/reports/` directory.
2. Removed the obsolete root statement that no lore had been imported and that
   indexes were empty.
3. Added an explicit ingestion-only default mandate to `AGENTS.md`. Future
   agents must use the established schemas, templates, taxonomy, indexes, and
   directories unless the operator separately authorizes architecture work.
4. Reconciled two duplicate cross-type extraction stubs. Gar De Shah and the
   White Stag had each been represented simultaneously as an NPC and a creature
   in the same adventures. Their redundant draft NPC stubs were removed,
   precise source citations were preserved, and all adventure, manuscript, and
   index references were normalized. This was a
   data-ingestion correction, not a canon promotion or lore rewrite.
5. Updated the completed ingestion record's resulting catalog counts after the
   duplicate-stub reconciliation.
6. Applied the operator's subsequent classification ruling. Gar De Shah is now
   a non-actor deity/patron rather than a creature, Keesha has a minimal deity
   record without invented lore, and the White Stag remains only a beast whose
   magical significance is unresolved. Adventure deity links are searchable
   but excluded from scene participants.
7. Added a read-only offline catalog search page generated from the maintained
   canon index. Validation now rejects a missing or stale browser snapshot, so
   the interface cannot silently drift from the YAML routing authority.

## Validation results

The maintained validator passed after the corrections:

```text
schemas: 18
templates: 14
records: 704
manuscripts: 23
ingestion_records: 1
indexes: 2
warnings: 0
errors: 0
RESULT: PASSED
```

All six validator unit tests also passed.

The repository-wide supplemental checks found:

- no malformed YAML or JSON;
- no broken local Markdown links;
- no meaningful exact duplicate files;
- no case-insensitive path collisions;
- no unrecorded production media;
- no asset hash, size, dimension, path, subject, or reverse-link mismatch;
- no processed payload remaining in `dump/`;
- no accidental credential or private-key pattern; and
- no file large enough to violate GitHub's individual-file limit.

## Non-blocking state

- The catalog is a structured authoring and search repository, not yet a
  dedicated query application.
- Advanced adventure play metadata remains uneven because source material does
  not always supply level, duration, party-size, or session estimates.
- No Foundry or publication output exists because all downstream assignments
  remain `None`.
- Git's local object store contains unreachable blobs and temporary-object
  residue from prior uncommitted work. Referenced history passes integrity
  checks; the unreachable objects are not repository content and will not be
  pushed. They were left intact to avoid deleting potentially recoverable local
  data.

## Canon context used

- Preexisting canonical record IDs: none; current ingested entity records are
  `draft`.
- Canonical manuscript paths: none; all current source manuscripts are
  `draft`.
- Relevant open conflict IDs: none.
- Operator ruling used:
  `docs/logs/canon-decisions/decision-20260809-npc-token-identity-and-grouping.md`.
- Mandatory governance and routing context: `AGENTS.md`,
  `CATALOG_METADATA.md`, `README.md`,
  `docs/GOVERNANCE_AND_ORGANIZATIONAL_PROCESS.md`,
  `docs/architecture/CANON_DISCOVERY_PROTOCOL.md`, `schemas/taxonomy.yaml`,
  `indexes/canon-index.yaml`, and `indexes/location-index.yaml`.
- Baseline catalog commit:
  `860da8725cf46b365dd7f7c8e68be5b94e427b52`.
- Material gaps: downstream product, game, runtime, publication, handoff, and
  consumer assignments remain `None`; incomplete adventure play-profile data
  was not invented.
