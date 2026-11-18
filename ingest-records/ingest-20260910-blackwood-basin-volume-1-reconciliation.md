---
schema_version: 2
batch_id: ingest-20260910-blackwood-basin-volume-1-reconciliation
status: open
source_root: C:/Users/david/Agro_Repos_v14/agro-5e/assets/tokens
scope: Operator-authorized reconciliation of 112 accepted Blackwood Basin Volume 1 NPC token files into 109 retained identities and Lore dossiers.
protected_source_paths:
- C:/Users/david/Agro_Repos_v14/agro-5e/assets/tokens
started_on: "2026-09-10"
completed_on: null
---

# Ingestion Record: Blackwood Basin Volume 1 Reconciliation

## Authority and constraints

- Accepted Agro 5e token graphics controlled visible ancestry, gender presentation, age presentation, equipment, and physical description.
- Master Database 3.0 and the Volume 1 book were authorized as the reconciled production sources.
- The Lore Catalog supplied recoverable names, roles, and story fragments but was corrected where it contradicted the art or operator rulings.
- Canon promotion and completion of missing Blackwood history, families, government, factions, locations, and dossiers were authorized.
- The normal boundary remains read-only access to `C:/Users/david/Agro_Repos_v14`. Three narrow operator-directed exceptions were applied to token files only: the two visually mismatched Mara Quist and Pellin Quade files were moved to recoverable external storage, and the misleading `SVB_018_Thorn_Bound_Warden.png` filename was corrected to `SVB_018_Damon_King.png` without changing its bytes. No Actor, module, code, or other Agro 5e file was changed.
- No Git operation was authorized or performed.

## Inventory and identity decisions

- 112 accepted Volume 1 NPC token files map to 109 retained identities after the operator-directed identity splits and reassignment. The current Agro 5e folder holds 110 of those files; the operator-rendered Mara Quist and Pellin Quade replacements await Gemini import from `Agro_Assets_WS/tokens_WS`.
- Elara Thorne, Elias Thorne, and Sorya Kett each have two portrait/context variants.
- Old Barnaby is the dwarf depicted by `5N_005_Old_Barnaby.png` and is the Scourge coachman. Azhara Khel is the separate tiefling coachwoman depicted by `SV_030_Driver_Coachman.png`; she has no locked Scourge role. Neither character shapeshifts.
- `5N_011_Thorn_Bound_Warden.png` remains the Scourge Thorn-Bound Warden. The former SVB_018 image is Damon King, a separate human sorcerer and theatrical producer, and has been renamed accordingly.
- The operator-rendered Mara Quist and Pellin Quade replacements now match their established dwarf forewoman and rock gnome instrument-engineer identities; the superseded images remain recoverable as `101.png` and `102.png` in external token storage.
- Generic role labels received personal names where a reusable individual was evident. Stable IDs and original role aliases were retained.
- Source YAML correction is in progress. Newly separated or reassigned identities retain draft dossier fields where class, statistics, relationships, or other facts have not yet been established.

## Canon and continuity outcome

- All 109 Volume 1 identities and all 112 linked token files are retained; token-controlled visual identity is canon, while incomplete dossier fields remain explicitly draft.
- The Scourge of Blackwood Basin is the only current definite adventure. Only its dossier-marked participants have locked adventure roles.
- All other Volume 1 NPCs are free agents; draft adventure appearances remain non-binding seeds.
- Blackwood's First Compact, mixed-lineage population, seven-seat Council, economic history, Reliquary role, families, and institutional boundaries are now current setting canon.
- The Foundry runtime is not established until Gemini creates and verifies the Actors in Agro 5e.

## Validation

- Corrected source YAML is being reconciled first. The maintained index, offline search snapshot, Master Database 3.0, Volume 1 book, and Gemini instructions must then be rebuilt and validated against it.
- Authoritative checksums are recorded in the matching Lore asset records; Master Database 3.0 still requires the synchronized rebuild.
- No additional visually obvious filename/subject conflict was found in the completed contact-sheet pass. Semantic and dossier reconciliation remains in progress.

## Operator review gate

This batch is not yet at the operator review gate. That gate begins only after the source YAML, Master Database 3.0, Volume 1 book, Gemini Actor instructions, indexes, and generated search data agree and validation passes. Gemini Actor creation remains a separate later phase.

## Git evidence

- Commits created: none.
- Staging or remote operations: none.
