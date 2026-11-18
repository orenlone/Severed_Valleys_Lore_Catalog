---
schema_version: 2
batch_id: ingest-20261101-veys-dungeon-maps
status: complete
source_root: C:/Work/DungeonDraft/Maps
scope: Ingest the eight locked map synopses and approved backstories as information on peer map records, with supported reusable entities and relationships.
protected_source_paths:
- "C:/Work/DungeonDraft/Maps/docs/MAP_BACKSTORIES.md"
- "C:/Work/DungeonDraft/Maps/1/A/v3/1A-v3.synopsis"
- "C:/Work/DungeonDraft/Maps/1/B/v1/1B-v1.synopsis"
- "C:/Work/DungeonDraft/Maps/1/C/v1/1C-v1.synopsis"
- "C:/Work/DungeonDraft/Maps/1/D/v1/1D-v1.synopsis"
- "C:/Work/DungeonDraft/Maps/1/E/v1/1E-v1.synopsis"
- "C:/Work/DungeonDraft/Maps/1/F/v1/1F-v1.synopsis"
- "C:/Work/DungeonDraft/Maps/1/G/v1/1G-v1.synopsis"
- "C:/Work/DungeonDraft/Maps/1/H/v1/1H-v1.synopsis"
started_on: "2026-11-01"
completed_on: "2026-11-01"
---

# Ingestion Record: Vey's Dungeon Maps

## Authority and constraints

The owner approved and locked the supplied backstories and synopsis files,
renamed the former dwarf-fortress site to Vey's Dungeon, and authorized
ingestion and logical Git checkpoints. Map records remain peers of NPC,
location and other records. The backstory and complete synopsis belong on
the map record itself.

Source documents remain at their DungeonDraft paths. No source maps, artwork,
asset indexes, application settings or packs are modified. This batch creates
no separately maintained backstory entity, manuscript or duplicate compilation.
Only line endings are normalized within the two map text fields.

The existing map schema has two optional text fields added under map_data:
backstory and synopsis. Existing record identity, hierarchy, typed
relationships and other schemas are unchanged. The existing map tag is used.
The browser map page displays the backstory and full synopsis.

## Inventory

| Original path | Bytes | SHA-256 | Destination |
| --- | ---: | --- | --- |
| `C:/Work/DungeonDraft/Maps/docs/MAP_BACKSTORIES.md` | 3652 | `35239c40fd6ce7399f6d313ad54fa68d487789286461f44e061efe9094f16da5` | Eight map_data.backstory fields |
| `C:/Work/DungeonDraft/Maps/1/A/v3/1A-v3.synopsis` | 7902 | `a83f46203aba766037a584963effda512d32544ab1cfc5b3a404f7a41d866a4f` | map.severed-valleys.1a-v3 |
| `C:/Work/DungeonDraft/Maps/1/B/v1/1B-v1.synopsis` | 8627 | `95536dd500b80a1409e44ff39c80126e78d9f34a851a542dd3ecc01ae7ce5eee` | map.severed-valleys.1b-v1 |
| `C:/Work/DungeonDraft/Maps/1/C/v1/1C-v1.synopsis` | 9575 | `839f9c113e08915cb6e80173d85a53d4814b9d8780fcb95da12f64e51ef1c86e` | map.severed-valleys.1c-v1 |
| `C:/Work/DungeonDraft/Maps/1/D/v1/1D-v1.synopsis` | 8189 | `22753d119b1419cc9c82c01733d639262e9374d77237b44e8166ea7ac0672bfa` | map.severed-valleys.1d-v1 |
| `C:/Work/DungeonDraft/Maps/1/E/v1/1E-v1.synopsis` | 9103 | `c333752cb9beaffece4ea606d4a2d69305158df09919fd9891608db5d75143c8` | map.severed-valleys.1e-v1 |
| `C:/Work/DungeonDraft/Maps/1/F/v1/1F-v1.synopsis` | 8753 | `819f0a684ad632163c12b00e337513483701ec5a3ffd616634dd7be56c080d3c` | map.severed-valleys.1f-v1 |
| `C:/Work/DungeonDraft/Maps/1/G/v1/1G-v1.synopsis` | 8804 | `19f3c2570c5fdb96e8198c8cc1262ccea354ff7b58047c4501a2aea692b6accc` | map.severed-valleys.1g-v1 |
| `C:/Work/DungeonDraft/Maps/1/H/v1/1H-v1.synopsis` | 9234 | `be63859ade3022a3177eb17872269e9c68111a2a4c987c14fd7b8934c6736153` | map.severed-valleys.1h-v1 |

The synopsis compilation is an aggregation of the eight sources, not another
payload or independent source of authority. No unresolved payload is placed in
dump/, and no protected DungeonDraft original is moved.

## Source families and identity decisions

The eight version-folder synopses represent eight distinct map identities:
1A-v3, 1B-v1, 1C-v1, 1D-v1, 1E-v1, 1F-v1, 1G-v1 and 1H-v1. One approved
backstory paragraph belongs to each map. Public map titles retain these IDs
and versions.

Catalog/index searches found no existing Aurel Vey, Oakenheart, Unit-7 Axiom,
Vey's Dungeon, Counter-Sigil, Gatebreaker or corresponding syndicate identity.
Corren Vey and other existing similarly named people are not Aurel Vey.
The original eight texts are preserved in full rather than curated down to
selected story details.

## Outcomes

- Eight canon map records store the exact approved backstory paragraphs and
  complete synopsis texts.
- Four supported NPC records: Aurel Vey, Oakenheart, Unit-7 Axiom and Vey's
  captive fire elemental.
- One location record: Vey's Dungeon. Its containing world link is maintained
  without inventing a regional or Area assignment.
- One faction record: the syndicate occupying the upper rooms.
- Three shared item records: Counter-Sigil, Gatebreaker and Last Command.
- Nine map-connection relationships and three NPC/location relationships.
- Both maintained routing indexes and the browser search snapshot are updated.
- One operator canon decision records approval and controlling corrections.
- One conflict report records a pre-existing Gar De Shah representation
  inconsistency without changing those existing records.

All 29 new catalog records are indexed once. The new location also appears in
the location index; its parent world's child link is updated. No new
adventure, story, manuscript or media asset is created. Source-described
creatures, individual room keys, rewards, mechanics and production annotations
remain available in the complete map synopsis even when no separate reusable
record is needed.

## Claims and continuity review

The operator's connection correction controls: C connects to D and G;
G07 connects to H01; no direct C-to-H connection remains. H's obsolete
C-to-H stair text is retained in its locked source and explicitly identified
in H's visible source notes. The G-to-H sealed threshold and Gatebreaker
condition are preserved.

The Shroud is protective. Vey's current role and the captive elemental's
starting state are distinct from possible party outcomes. Rescue, liberation,
homecoming, opening routes and taking rewards are conditional. No unplayed
outcome becomes an event record or completed world state.

C's owner-shifted coordinates and other source construction coordinates are
not claimed as verified native geometry. Approval of map definitions does not
certify completed artwork or exports. Old descriptive working titles remain
GM source information, not public map names.

## Canon context used

- Starting Catalog revision: e3e7d9d9a16491a67b3ab55b05f6e9de37c4c242.
- Source rename: DungeonDraft commit 496a7e7.
- Canon records read: concept.severed-valleys.shroud;
  event.severed-valleys.shattering;
  location.severed-valleys.blackwood-basin;
  location.severed-valleys.blackwood-forest;
  location.severed-valleys.oakhaven.
- Relevant existing draft records read: concept.severed-valleys.agromancy;
  concept.severed-valleys.mathematical-structure-of-consciousness;
  faction.severed-valleys.agromancers;
  deity.severed-valleys.gar-de-shah;
  location.severed-valleys.severed-valleys;
  location.severed-valleys.unassigned.
- Relevant decisions: decision-20260814-scourge-and-shroud-current-authority
  and decision-20260809-deity-record-model-and-classifications.
- No relevant pre-existing open conflict report was present. This intake logs
  conflict-20261101-gar-de-shah-classification.
- Referenced older canonical manuscripts could not be read: the checkout
  contains no manuscripts directory. Their contents were not reconstructed
  from old paths or invented.

## Pre-existing baseline and scope limits

Before edits, the maintained validator reported 519 errors for 456 records,
including missing manuscripts and unrelated schema/reference defects.
The existing validation environment points to an absent Python installation;
the installed Python 3.12 runtime successfully runs the maintained tools.
No global configuration or environment repair is made.

The Gar De Shah creature/deity inconsistency is pre-existing and remains
unresolved. The imported C map references the deity, consistent with the
existing operator classification decision, and introduces no Gar De Shah
actor. This batch does not repair unrelated Catalog content or weaken
validation.

## Retrospective reconciliation

The batch uses one map record per supplied map/version. Backstories have no
separate lore identity. Vey's Dungeon is a location distinct from the maps
depicting it; NPCs and shared items link through existing relationships and
stable references. The F portal's destination does not move the whole
dungeon into Blackwood Basin or redefine all of Blackwood Forest.

## Validation

- All eight map titles are their exact IDs/versions, with status canon and the
  map tag.
- All eight backstory paragraphs match the approved source exactly.
- All eight full synopsis strings match their source files after line-ending
  normalization, including their original trailing newlines.
- The nine maintained map connections contain no direct C-to-H route.
- All 29 new records pass the maintained schema/reference/index checks.
- The routing indexes contain 485 records and 34 locations; both browser
  snapshot copies agree and include the complete map information.
- The three new map schema/serialization regression tests pass, and the source
  and distributed browser scripts pass Node syntax checks.
- Full Catalog validation reports 335 errors, all present in the original
  519-error baseline. The standard routing/snapshot refresh removes 184 stale
  derived-data errors; this intake introduces zero new errors. No validator
  is weakened or unrelated lore repaired.
- The full unit suite runs 21 tests: 15 pass and six fail on existing missing
  manuscripts or missing/outdated browser controls and assertions. The failing
  cases are test_core_lore_manuscript_contains_renderable_body,
  test_internal_payload_contains_complete_navigation_data,
  test_adventure_asset_and_mechanic_filters_use_structured_evidence,
  test_area_and_specific_location_filters_are_distinct,
  test_interface_declares_every_required_element, and
  test_npc_adventure_appearances_use_scene_titles_and_record_links. The map
  change does not remove those controls or manuscripts.

The original and final logs are temporary local validation artifacts, not
Catalog lore. Batch ingestion and source preservation are complete; the
Catalog as a whole is not claimed to pass validation.

## Git evidence

Schema/display checkpoint: 2eb8805.
Content checkpoint: the commit containing this ingestion record and its final
validation results. Commits are local; no push or external deployment is
performed by this intake.

