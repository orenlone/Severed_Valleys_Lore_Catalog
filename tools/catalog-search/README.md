# Offline Catalog Search

Open `index.html` directly in a web browser. The page works from a local
`file://` path, requires no server or installation, and cannot modify catalog
data.

## What the interface provides

- full-text search across routing fields and maintained record details;
- record-type, editorial-status, adventure-stage, play-mode, location,
  faction, deity, and playable-level filters;
- honest incremental result counts in groups of 24;
- compact result cards and complete human-readable record sheets;
- stable deep links that work with browser Back and Forward navigation;
- clickable locations, participants, factions, deities, items, relationships,
  and reverse references;
- clickable, keyboard-focusable sidebar facets that launch a related search or
  apply the matching play-mode filter;
- exact tag and keyword result facets from both the human and complete-data
  views;
- an in-app Markdown manuscript viewer with Back-to-record navigation, document
  metadata, a table of contents, subject links, and reverse catalog links;
- lazy-loaded token and image previews with links to original assets;
- type-specific adventure, NPC, location, creature, deity, and asset layouts;
- a complete structured-field fallback for every record type; and
- direct access to source YAML and copyable stable IDs.

The YAML catalog remains the authoring authority. `catalog-data.js` is a
generated, disposable browser snapshot containing the maintained routing
records, full structured detail records, reverse stable-ID links, and asset
file lookup metadata. The internal snapshot also carries the 23 maintained
Markdown manuscript bodies and front matter so the viewer remains fully
offline.

## Refreshing the internal snapshot

After any catalog or index change, rebuild from the repository root:

```powershell
.\.validation-venv\Scripts\python.exe tools\build_catalog_search.py
```

The validator rejects a missing, altered, stale, incomplete, or non-internal
maintained snapshot.

## Controlled publication profiles

The builder recognizes `internal`, `gm`, `player`, and `product` profiles. The
maintained local page uses `internal`, which contains the complete authoring
view. Restricted profiles:

- include only records with editorial status `canon`;
- enforce the record's visibility level;
- strip authoring provenance and other internal fields;
- exclude raw source manuscripts from restricted publication snapshots;
- remove references to records excluded from that profile;
- require a separate output path; and
- refuse to build while the required publication or product assignment is
  `None`.

Those safeguards prepare the interface for later controlled GM, player, and
product editions without creating a second source of truth or silently
publishing the current draft catalog.
