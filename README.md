# Severed Valleys Lore Catalog

## Front metadata summary

| Metadata | Current value |
| --- | --- |
| Repository | `Severed_Valleys_Lore_Catalog` |
| Role | Authoritative Severed Valleys world-information library |
| World ID | `severed-valleys` |
| Primary collection | `severed-valleys` |
| Product ID | `None` |
| Intended games | `None` |
| Game | `None` |
| Runtime target | `None` |
| Publication target | `None` |
| Handoff target | `None` |
| Consumer relationship | `None` |

`None` means currently unassigned, not unsupported or removed. See the
machine-readable and human-facing [Catalog Metadata](CATALOG_METADATA.md) page.

`Severed_Valleys_Lore_Catalog` is the canonical authoring repository for
Severed Valleys lore and source assets. It holds structured records,
manuscripts, maps, portraits, tokens, continuity relationships, and the
provenance needed to publish consistent content.

This README is a human-facing orientation. Agent behavior and permissions are
governed by `AGENTS.md`.

The creative handoff workspace, game, runtime target, publication target, and
consumer relationship are currently `None`. The fields and controlled
workflows for assigning those relationships remain intact.

This is not itself a Foundry module. It therefore does not contain a
`module.json`, runtime scripts, or LevelDB Compendium packs. Its preserved
controlled publication workflow may later transform approved records and
assets for an assigned Foundry module or compatible content module.

## Authority model

Repository location establishes authority; each record's `status` establishes
whether its claims are currently canon.

| Status | Meaning |
| --- | --- |
| `canon` | Approved Severed Valleys world truth. |
| `draft` | Work in progress inside the authoritative repository. |
| `disputed` | Conflicting or uncertain material awaiting a ruling. |
| `deprecated` | Former material deliberately superseded and retained for history. |

Content in `dump/`, exports, generated indexes, logs, and any future assigned
creative workspace is not canon by location alone.

## Repository map

```text
catalog/          Structured entity, deity, adventure, event, concept, and relationship records
manuscripts/      Long-form lore, stories, dialogue, and read-aloud prose
assets/           Canonical binary source and delivery assets
schemas/          Record schemas and controlled taxonomy
indexes/          Lightweight routing indexes for canon discovery
dump/             Temporary queue for unprocessed source material
ingest-records/   Batch-level provenance and processing records
templates/        Reusable record and continuity-log templates
tools/            Catalog validation and the offline local search interface
docs/             Architecture, curator guides, and continuity records
exports/          Controlled derived output; never the authoring authority
```

## Working pipeline

```text
unorganized source material
→ dump/<dated-batch>/
→ inventory, hashing, source-family review, and concept/entity reconciliation
→ stable records, manuscripts, and assets
→ index, relationship, event, and provenance updates
→ retrospective reconciliation, validation, and continuity review
→ canon decision when required
→ optional Dev proposal or Foundry publication handoff
```

After an intake batch is completely processed, the batch's content files have
been moved out of `dump/`. The ingestion record and Git history retain
provenance.

## Current catalog population

The current checkout contains 485 schema-version-2 records: 361 `canon` and
124 `draft`. The 1 November 2026 intake adds eight locked map records whose
complete synopses and approved backstories are stored directly on those
records, with links to related NPCs, locations and other entities.

| Record type | Count |
| --- | ---: |
| Adventures | 0 |
| Assets | 168 |
| Concepts | 3 |
| Creatures | 50 |
| Deities | 2 |
| Events | 1 |
| Factions | 11 |
| Items | 11 |
| Locations | 34 |
| Maps | 8 |
| NPCs | 157 |
| NPC hirelings | 5 |
| Relationships | 34 |
| Stories | 1 |

`indexes/canon-index.yaml` routes all 485 records and
`indexes/location-index.yaml` routes all 34 locations. The map intake is
documented in [its ingestion record](ingest-records/ingest-20261101-veys-dungeon-maps.md).
No new manuscript or map-art copy was needed. Older records still reference
manuscripts absent from this checkout; overall Catalog validation retains 335
pre-existing errors. The map intake introduces no new validation errors.

The catalog can be searched now by stable ID, record type, title, alias,
status, Area, specific location, faction, deity, participant, tags, keywords, source
manuscript, and adventure facets. Deities are non-actor patrons and are never
scene participants. For an offline visual interface, open
`tools/catalog-search/index.html`; its checkboxes and selectors filter the
maintained snapshot, its cards open complete human-readable record sheets, and
stable relationships navigate between records and linked assets. Source YAML
remains available from every sheet. Tags and keywords open exact result views,
while source manuscripts open as rendered Markdown documents inside the app
with navigation back to their catalog record. The interface requires no server
and does not modify the catalog. There is not yet a hosted query service, Foundry
package, or assigned publication export. Those are downstream consumers, not
the source of truth.

## Start here

1. Read `AGENTS.md`.
2. Read `CATALOG_METADATA.md`.
3. Read `docs/GOVERNANCE_AND_ORGANIZATIONAL_PROCESS.md` for the complete
   repository operating model.
4. Read `docs/architecture/CANON_DISCOVERY_PROTOCOL.md`.
5. Read `schemas/taxonomy.yaml` and `indexes/canon-index.yaml`.
6. Use `docs/guides/DUMP_AND_INGESTION_WORKFLOW.md` for new source material.
7. For adventures, also read
   `docs/architecture/ADVENTURE_INFORMATION_MODEL.md` and
   `docs/guides/ADVENTURE_INGESTION_AND_RECONCILIATION_PROTOCOL.md`.
8. Use `docs/guides/CONTENT_CURATOR_GUIDE.md` for normal catalog work.
9. Run `python tools/validate_catalog.py` after installing
   `requirements-validation.txt` and before reporting a catalog change
   complete.

Run validation before and after every ingestion change. Content remains draft
until the operator explicitly approves canon promotion.
