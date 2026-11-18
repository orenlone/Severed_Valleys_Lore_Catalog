---
schema_version: 2
batch_id: ingest-20261102-veys-fortress-and-idea-group
status: complete
source_root: C:/Work/DungeonDraft/Maps
scope: Reconcile Lore Catalog records with operator rulings on Vey's Fortress (elven origin, corrupt former friend upstairs, Fire Elemental upper-room heist, 1D-v1 griffon/firearm removal, 1G-v1 Mayor spy secret / Scroll of Sword Diffusion / West runoff Fire Beetles), completely strip Vey references from Idea Group (1E, 1F, 1H, Unit-7 Axiom), add new Alpine/southern locations (Eagle's Nest, Talon Outpost, Needlewash Gorge, Elen-Solaar, Vael-Solaar, Harrowed Verge), and update Blackwood Forest/Basin macro-scale.
protected_source_paths:
- "C:/Work/DungeonDraft/Maps/1/A/v3/1A-v3.synopsis"
- "C:/Work/DungeonDraft/Maps/1/B/v1/1B-v1.synopsis"
- "C:/Work/DungeonDraft/Maps/1/C/v1/1C-v1.synopsis"
- "C:/Work/DungeonDraft/Maps/1/D/v1/1D-v1.synopsis"
- "C:/Work/DungeonDraft/Maps/1/G/v1/1G-v1.synopsis"
started_on: "2026-11-02"
completed_on: "2026-11-10"
---

# Ingestion & Reconciliation Record: Vey's Fortress, Idea Group Stripping, and Alpine Geography

## Summary of Changes
1. **Idea Group (`1E-v1`, `1F-v1`, `1H-v1`, `unit-7-axiom`) Completely Stripped of Vey References:**
   - Status set to `draft` with `location_ids: []`.
   - All legacy references to Magister Vey, Vey's Fortress, Oakenheart, and Set 1 active maps (`1B`, `1C`, `1G`) removed from `backstory`, `synopsis`, `notes`, and relationship files.
2. **Active Vey's Fortress Records (`1A-v3`, `1B-v1`, `1C-v1`, `1D-v1`, `1G-v1`, `veys-dungeon`, `aurel-vey`, `oakenheart`, `veys-captive-fire-elemental`, `veys-dungeon-syndicate`, `counter-sigil`, `gatebreaker`, `last-command`, `veys-scroll-of-sword-diffusion`):**
   - Architecture updated from dwarven to ancient **elven** (*Silvaren*).
   - Distinguished **Vey's corrupt former friend** (who runs the upstairs business in `1A-v3` and `1B-v1` with questionable hirelings) from the covert **Syndicate** (operating via the `1D-v1` rear cliff pass and `1A-v3` Room 3 secret lab).
   - Updated the **Fire Elemental** (`1B-v1` Room B04): Vey kidnapped and mistreated it for power and now has regrets; it did not burn down Vey's house and will not blow a hole in the roof, but it is angry and kills many of the upstairs guards if released during the upper-room heist.
   - Removed Crag Griffons and anachronistic firearms/western tropes from `1D-v1`.
   - Updated `1G-v1` with the Eagle's Nest Mayor spy secret (`G02`), **Vey's Scroll of Sword Diffusion** (`G05`), and the **Fire Beetles** (`G04`) killed by dipping the diffused longswords in the western runoff water (`G03`).
3. **New Locations & Realm Scale Corrections:**
   - Created `eagles-nest.yaml`, `talon-outpost.yaml`, `needlewash-gorge.yaml`, `elen-solaar.yaml`, `vael-solaar.yaml`, and `harrowed-verge.yaml`.
   - Updated `blackwood-forest.yaml`, `blackwood-basin.yaml`, and `severed-valleys.yaml` to reflect that the Blackwood Forest spans hundreds of miles (not 15), Sectors 5, 6, and 7 are not a single small valley, Sector 1 is a massive mountain range, and Vael-Solaar is the name of ancient ruins near the Harrowed Verge rather than a plateau.
