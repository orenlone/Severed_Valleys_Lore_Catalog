# AGENTS.md — Severed Valleys Lore Catalog

## Shared reusable tooling

Before creating or duplicating an executable developer tool, inspect
`C:\Users\david\Agro_Repos_General\Agro_Tools` and read its `AGENTS.md` and
`README.md`. Reusable offline automation that serves multiple products or
repositories belongs in `Agro_Tools` with tests and documentation. Logic that
encodes only this repository's private schema, packaging, migration, or release
contract may remain local.

Never import `Agro_Tools` from Foundry runtime code or create a private
cross-repository runtime dependency. Invoke shared tools only during explicit
development/build workflows; generated outputs remain owned and validated by
their destination repositories.

## Repository identity

- Repository root: `C:\Users\david\Agro_Repos_General\Severed_Valleys_Lore_Catalog`
- Role: the authoritative Severed Valleys world-information library for lore, continuity,
  characters, creatures, locations, factions, stories, adventures, encounters,
  items, relationships, and source assets.
- World ID: `severed-valleys`.
- Product, game, runtime, publication, handoff, and consumer relationships are
  currently `None`, meaning unassigned rather than unsupported.
- Material may be published from this repository through its preserved,
  controlled export and implementation process when targets are assigned.

Current operator instructions override this file.

## Absolute prohibition on Python and migration scripts for lore, curation, and metadata

Agents are **NOT** allowed to use Python (or any migration script) to migrate data, curate information, or determine answers to the operator's questions about lore and metadata.

- Never write or run Python scripts (`py -c`, `.py` helper scripts, or batch migration scripts) to migrate, transform, summarize, or curate lore, adventures, manuscripts, or catalog records.
- Never use Python scripts to answer questions about lore, manuscripts, or metadata; inspect the files directly using direct file-reading tools.

## Default mandate: ingest data, preserve the architecture

The default job of every future agent in this repository is to ingest,
reconcile, validate, and route Severed Valleys information through the
established catalog. Normal ingestion is content work, not repository-design
work.

Unless the operator explicitly requests an architecture change, an agent must
not:

- redesign the repository layout or create a parallel content hierarchy;
- add, remove, rename, merge, or repurpose record types;
- change schemas, taxonomy, templates, index formats, validation behavior, or
  stable-ID rules;
- weaken a validator or controlled vocabulary so malformed intake passes;
- replace structured YAML records with a relational database, application
  framework, runtime package, or generated export;
- treat an awkward source mapping as permission to invent new structural
  fields or directories; or
- mix Foundry/runtime implementation into the authoring catalog.

Normal ingestion may create or revise only the content and evidence required
by the supplied batch:

- records under the existing `catalog/` type directories;
- manuscripts under the established `manuscripts/` hierarchy;
- approved source assets and their records;
- the two maintained routing indexes;
- one batch ingestion record;
- continuity-conflict or canon-decision logs when the governing workflow
  requires them; and
- narrowly necessary README count/status corrections after the batch passes.

If supplied information genuinely cannot be represented, preserve and hash the
source, document the exact mapping gap in the ingestion record, leave the
material `draft` or unresolved, and ask the operator for a separate structural
decision. Do not solve the gap by changing architecture during ingestion.

Before completing an ingestion, inspect the diff specifically for unintended
changes under `schemas/`, `templates/`, `tools/`, `docs/architecture/`, and the
organizational portions of `AGENTS.md`. Revert or report any such drift unless
the operator explicitly authorized it. Validation must pass because the data
fits the established model, not because the model was relaxed.

## Mandatory front summary in every response

Every response concerning work in this repository must begin with this current
metadata summary before status, analysis, questions, results, or handoff text:

```text
Repository: Severed_Valleys_Lore_Catalog
Role: authoritative Severed Valleys world-information library
World ID: severed-valleys
Primary collection: severed-valleys
Product ID: None
Intended games: None
Game: None
Runtime target: None
Publication target: None
Handoff target: None
Consumer relationship: None
```

Read `CATALOG_METADATA.md` before responding and use it as the authority if any
of these assignments change. `None` means currently unassigned. It does not
authorize deleting or weakening the corresponding field, schema, template,
export, publication, handoff, runtime, or integration capability.

## Canon authority

The repository is authoritative, but not every file is canon.

- `canon`: approved Severed Valleys continuity and world truth.
- `draft`: content being developed inside the authoritative repository but not
  yet canon.
- `disputed`: contradictory or uncertain material awaiting an operator ruling.
- `deprecated`: formerly active material intentionally superseded and retained
  for history.

Files in `dump/`, generated indexes, exports, ingestion records, and continuity
logs are not lore merely because they are stored here. Material from an
external creative workspace remains a proposal unless this repository contains
a matching approved canonical record. The current handoff workspace is `None`.

The operator is the only authority who may resolve lore conflicts or promote a
record to `canon` when that choice changes product truth.

## Mandatory context and canon discovery

An agent must not decide which lore applies from memory, filenames, or its
first interpretation of the task. It must perform the following discovery
sequence before drafting, revising, classifying, or handing off content.

### Always read first

1. This `AGENTS.md` completely.
2. `CATALOG_METADATA.md`.
3. `README.md`.
4. `docs/GOVERNANCE_AND_ORGANIZATIONAL_PROCESS.md`.
5. `docs/architecture/CANON_DISCOVERY_PROTOCOL.md`.
6. `schemas/taxonomy.yaml`.
7. `indexes/canon-index.yaml`.

Read `indexes/location-index.yaml` whenever a task names, creates, places,
moves, visits, maps, or implies a place, Scene, route, region, dungeon, room,
settlement, or encounter location.

### Determine applicability mechanically

After reading the routing files:

1. Extract every explicit or implied subject from the task: names, aliases,
   IDs, locations, collections, factions, time periods, events, creatures,
   items, adventures, themes, and intended game consequences.
2. Match those subjects against every index entry's `id`, `title`, `aliases`,
   `collection_ids`, `location_ids`, `keywords`, `tags`, and `summary`.
3. Search `catalog/` and `manuscripts/` for the supplied terms and known
   aliases. On Windows, prefer `rg -n -i` and search exact phrases plus stable
   IDs. An empty index match does not end discovery.
4. Read every matched record completely.
5. Expand the context by reading every record listed in
   `canon_dependencies`. These are mandatory dependencies, not suggestions.
6. Follow stable relationships that can affect the task. Read relationship
   records involving the selected IDs and read linked records when the
   relationship changes identity, motive, chronology, geography, ownership,
   membership, knowledge, allegiance, or cause and effect.
7. For every selected location, read its complete location ancestry. Read
   connected or contained locations when the requested event crosses those
   boundaries or changes the containing area.
8. Read referenced canonical manuscripts and asset records when they supply
   facts, visual identity, spatial evidence, quoted material, or constraints
   needed by the task.
9. Search open continuity-conflict logs for every selected ID and alias.
10. Repeat dependency expansion until no new mandatory dependency is found.

Do not read the entire repository merely to appear thorough. Do not skip the
discovery sequence merely because a request appears small. The indexes and
explicit dependencies exist so an agent can load the complete relevant canon
without guessing or rereading unrelated material.

### If relevance remains uncertain

- State what was searched and which records were found.
- Treat unsupported additions as proposals in an assigned creative workspace,
  when one exists, or as `draft` here—never as canon.
- Do not fill a continuity gap from model memory.
- Ask the operator only when the unresolved choice would materially change
  canon or the requested product.

### Context declaration

Any blueprint, lore revision, substantial content proposal, or implementation
handoff must include a `Canon context used` section listing:

- canonical record IDs;
- canonical manuscript paths;
- relevant open conflict IDs;
- the catalog repository commit when available; and
- any material gap or proposed invention.

This declaration does not replace reading the records.

## Index integrity

- Every catalog record must have exactly one entry in
  `indexes/canon-index.yaml` in the same change.
- Every location must also appear in `indexes/location-index.yaml`.
- Renames update indexes, relationships, manuscripts, and asset references in
  one change. Stable IDs do not change merely because display names change.
- Index entries route readers; catalog and approved manuscript records contain
  the actual lore.
- If an agent discovers an unindexed record, it must not ignore it. Read it,
  report the index defect, and repair the index when edits are authorized.

## Stable records and references

- Use one structured YAML record per entity.
- Use stable IDs described in `docs/architecture/IDS_AND_FILENAMES.md`.
- Cross-reference stable IDs, not display names or filesystem positions.
- Use `canon_dependencies` for facts that must always be loaded together.
- Use relationship records for meaningful cross-entity facts.
- Keep substantial prose in `manuscripts/` and link it from the appropriate
  catalog record.
- Use asset records in `catalog/assets/` to describe binary files in `assets/`.

## Continuity conflicts

Never silently choose between contradictory sources.

When a conflict is discovered:

1. preserve both source statements;
2. create a report from `templates/continuity-conflict.md` under
   `docs/logs/continuity-conflicts/` when file edits are authorized;
3. identify every affected record and manuscript;
4. explain practical story, location, and implementation consequences;
5. mark proposed resolutions as suggestions only;
6. alert the operator in the final response; and
7. wait for the operator's ruling before rewriting canon.

If the current instruction forbids file edits, report the conflict and the
exact log that should be created without creating it.

Operator rulings are recorded under `docs/logs/canon-decisions/` and then
applied to the affected records and indexes.

## Intake queue

`dump/` is a temporary intake queue, not a content library.

- New material may arrive in dated batch folders.
- Inventory and hash originals before transforming them.
- Move processed files to canonical destinations; do not leave copied payloads
  behind in `dump/`.
- Record original name, checksum, assigned ID, final path, transformations,
  duplicates, and unresolved questions in an ingestion record.
- A completely processed batch leaves no content file in `dump/`.
- The tracked `.gitkeep` and explanatory README may remain.
- Unresolved material remains in its batch and is explicitly reported as not
  yet processed.

Follow `docs/guides/DUMP_AND_INGESTION_WORKFLOW.md` for the complete procedure.

## Assets and Git LFS

- Do not delete, overwrite, crop, recolor, convert, or rename a production
  asset unless the operator authorizes that transformation.
- Store portraits, tokens, maps, handouts, icons, audio, video, and source art
  in their approved asset folders.
- Large maps, audio, video, and source-art formats are managed through Git LFS
  by `.gitattributes`.
- Small web-ready portraits, tokens, handouts, and icons may remain normal Git
  objects unless individually placed under LFS before commit.
- Every asset used by canon should have a catalog asset record with provenance,
  allowed transformations, and links to the entities that use it.

## Repository boundaries

- `Severed_Valleys_Lore_Catalog` owns canonical authored world information and
  source assets.
- Agro 5e owns the authoritative runtime graphics for the single Blackwood Basin
  token set. This catalog keeps a synchronized physical copy under
  `assets/tokens/` plus asset records so visual identity can be reconciled with
  lore without hotlinking to the Game repository. When token depictions conflict
  with text, the rendered Agro 5e token is the locked visual source, followed by
  Master Asset Database 3.0, then this catalog's older descriptive text.
- The creative handoff workspace is currently `None`. When assigned, it owns
  non-canonical brainstorming, proposals, blueprints, and implementation
  handoffs.
- The game, runtime target, publication target, and consumer relationship are
  currently `None`. Their fields and workflows remain supported.
- Do not place Foundry runtime code, LevelDB packs, Tektos internals, or private
  cross-repository imports here.
- Do not treat a proposal from any creative workspace as a canon update.
- Publication into any future assigned target is one-way and controlled;
  generated runtime data does not silently overwrite authoring records.

## Search index compilation and Cloudflare Workers publication

The interactive search explorer is served remotely on `https://hub.agromancy.com/Severed_Valleys_Lore_Catalog/dist/index.html` via Cloudflare Workers (`Main_Hub_Wrangler`).

After completing a catalog ingestion batch, validation, or canon revision:
1. Rebuild the browser search snapshot:
   ```powershell
   py tools/build_catalog_search.py --output dist/catalog-data.js
   ```
2. Publish the updated snapshot to Cloudflare Workers (`hub.agromancy.com`):
   ```powershell
   cd ..\Main_Hub_Wrangler && npm run deploy
   ```
   Or run the one-click deployment batch script:
   ```cmd
   ..\Main_Hub_Wrangler\deploy.bat
   ```

## File and Git operations

- Preserve original source material and provenance.
- Use repository templates and schemas when adding records.
- Do not initialize Git, change remotes, stage, commit, or push unless the
  operator explicitly requests it.
- Do not use destructive Git commands.
- Do not move or remove unresolved intake files without recording where they
  went.

## Final response

State:

- records, manuscripts, assets, indexes, and logs created or revised;
- canon statuses affected;
- canon context read;
- intake files processed and any files still waiting;
- conflicts or missing authority requiring the operator; and
- whether Git or another repository changed.
