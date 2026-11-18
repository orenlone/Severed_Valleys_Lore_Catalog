# Area Assignment Audit and 54-Location Proposal — 2026-09-15

## Purpose

This report follows the operator-approved order of work:

1. audit the Area assignments already applied to the Lore Catalog; and
2. research the 54 unresolved specific locations and propose an Area assignment for each one.

The operator approved this proposal on 2026-09-15. The assignments and ten corrections documented below have now been applied. No draft adventure setting was promoted to canon.

## Applied outcome

- All **168 specific and Area-level location records** now have at least one maintained `area_ids` assignment.
- The only location records without an Area are the intentional broad containers **The Severed Valleys** (`world`) and **Blackwood Basin** (`region`).
- Area membership now propagates through maintained location references to adventures and other related catalog records.
- Parent/child location routing and both generated indexes were rebuilt after application.
- Validation result: **805 records, 170 locations, zero warnings, zero errors**.

| Area | Specific locations | Adventures | All associated records |
| --- | ---: | ---: | ---: |
| Mountain Ascent / Reliquary Road | 35 | 34 | 87 |
| Ghost Woods | 7 | 9 | 36 |
| Drowned Coast | 12 | 12 | 26 |
| Oakhaven Area | 29 | 27 | 161 |
| Right Bank and Waterways | 18 | 16 | 35 |
| Rural Outskirts and Deep Timber | 45 | 40 | 116 |
| Ashen Wastes | 21 | 21 | 45 |

Counts can overlap when a record legitimately relates to more than one Area.

## Canon context used

- Catalog repository revision at start of review: `c00c5c0c58caa1ff221386e2bb76bb9c895161b2` plus the uncommitted 2026-09-14 Area implementation.
- Canonical record IDs:
  - `location.severed-valleys.mountain-ascent`
  - `location.severed-valleys.ghost-woods`
  - `location.severed-valleys.drowned-coast`
  - `location.severed-valleys.oakhaven-area`
  - `location.severed-valleys.right-bank-and-waterways`
  - `location.severed-valleys.rural-outskirts`
  - `location.severed-valleys.ashen-wastes`
- Canonical manuscripts:
  - `manuscript.severed-valleys.area-geography-breakdown`
  - `manuscript.severed-valleys.blackwood-basin-world-setting-source`
- Canon decision: `decision-20260914-area-geography-replaces-eight-sector-map`
- Draft sources considered: all adventure source sections cited by the 54 unresolved location records, plus the source sections supporting questionable existing assignments.
- Open conflict IDs: none governing this proposal.

## Placement rules used

The proposal uses the maintained Area meanings, not the discarded radial eight-sector diagram:

- **Mountain Ascent / Reliquary Road:** the upper road, high slate terrain, chasms, Silver Stag crossing, Reliquary and temple sites.
- **Ghost Woods:** petrified, moon-silver, spectral woodland sites.
- **Drowned Coast:** Cliffharbor, ocean, tidal caves, docks, saltwater and coastal sites.
- **Oakhaven Area:** the settlement's civic core, parish, inns, gates, walls, institutions and closely associated built sites.
- **Right Bank and Waterways:** farms, Mud-Markets, mills, granaries, river works, wetlands and working waterways.
- **Rural Outskirts and Deep Timber:** forest roads, hunting lodges, remote farms, old manors, frontier sites, quarries, mines and countryside outside the civic core.
- **Ashen Wastes:** the burned former city, ruined cathedrals, charred or vitrified ruins, tombs, excavations and lost-knowledge sites.

An Area assignment is an organizational placement. It does not assert exact coordinates, map scale, or permanent canon status for a draft adventure site.

Confidence meanings:

- **High:** the source names the Area, names a defining subregion, or gives terrain/function that directly matches the Area definition.
- **Medium:** multiple lore clues support the placement, but the source does not state the Area directly.
- **Low:** this is the most useful present placement, but the source is too abstract to prove it. The record must remain draft and the uncertainty should remain visible.

## Part 1 — Audit of the 114 existing Area-assigned location records

The 114 assigned records consist of seven Area records and 107 more-specific locations. The audit found:

- **92 specific locations are well supported** by an explicit place name, a known parent such as Oakhaven or the Sanguine Reliquary, the operator's regional-map ruling, or direct terrain language.
- **Ten specific locations should be moved** because the earlier pass used an overly broad keyword or source-series inference.
- **Five existing placements can remain provisionally**, but their source text does not prove the Area. Their draft status must continue to carry that uncertainty.

### Ten approved and applied corrections

| Existing location | Current Area | Proposed Area | Reason |
| --- | --- | --- | --- |
| DFA Fortified Laboratory Vault | Ashen Wastes | Oakhaven Area | Its source is an Oakhaven/DFA institutional containment site. Nothing in the source places it in the burned city or Ashen Wastes. |
| DFA Research Tower & Sound Chamber | Ashen Wastes | Oakhaven Area | The source presents a functioning research facility used by Oakhaven-connected investigators. Its Ashen assignment came from inference, not stated geography. |
| Multi-Level DFA Research Tower | Ashen Wastes | Oakhaven Area | It is a functioning DFA research tower, not a named Ashen ruin. The civic/institutional Area is the more useful provisional placement. |
| Subterranean Slate Mine & DFA Excavation Vault | Ashen Wastes | Rural Outskirts | The source describes a working Blackwood mine supplying Oakhaven lamps. It gives no ash, glass, burned-city, or Wastes evidence. |
| Tumulus Hill Burial Mound | Ashen Wastes | Rural Outskirts | The source describes an earthen burial mound reached by DFA diggers. It does not describe ash, glass, a burned city, or the Wastes. |
| Eastern Oakhaven Farms & Sub-Surface Ley-Line Conduits | Oakhaven Area | Right Bank and Waterways | The operator-defined Right Bank contains the farms, irrigation and working waterways; the source is explicitly agricultural. |
| Oakhaven Border Farms & Abandoned Hunting Lodge | Oakhaven Area | Rural Outskirts | Border livestock, an abandoned hunting lodge and a wolf den are countryside/deep-timber functions, not the civic core. |
| Oakhaven Outskirts & Soren's Wilderness Hunting Lodge | Oakhaven Area | Rural Outskirts | The source calls it a wilderness lodge reached through dense fog. A second source variant of the same adventure is already correctly placed in Rural Outskirts. |
| Oakhaven Outskirts — Miller's Mill & Slime Pond | Oakhaven Area | Right Bank and Waterways | A mill, pond and moving timber waterworks belong with the mapped mill-and-waterway cluster. |
| Oakhaven Outskirts — Burnt Roadside Shrine | Oakhaven Area | Rural Outskirts | The source is a roadside encounter on the settlement's outskirts, beyond the civic cluster. |

### Five existing provisional placements to retain for now

| Location | Existing Area | Confidence | Reason |
| --- | --- | --- | --- |
| Acid Pit Arena / Spike Chasm | Mountain Ascent | Medium | The chasm form supports the high-route placement, but the source never names the mountain. |
| Atmospheric Beacon Spire | Mountain Ascent | Medium | A high spire and campaign-scale atmospheric ritual fit the upper route, but no exact geography is stated. |
| Pyramid Hex-Altar | Mountain Ascent | Low | Floating elevated geometry and Silver Stag participants make the mountain plausible; the source remains abstract. |
| Spectral Ruin Courtyard | Ghost Woods | Medium | Spectral ruins and Moon-Silver/Silver Stag participants fit the Ghost Woods identity, but the source does not say it is woodland. |
| High-Energy Agromantic Vault | Ashen Wastes | Low | A lost high-energy vault fits the Wastes' excavation/lost-knowledge role, but the source supplies no direct Area evidence. |

## Part 2 — Approved Area assignments for the former 54 unresolved locations

### Mountain Ascent / Reliquary Road — 8 locations

| Location | Confidence | Lore basis |
| --- | --- | --- |
| Ancient Marble Aqueduct Incline | High | The adventure places an un-walled aqueduct incline above an abyss; that terrain matches the steep upper route. |
| Cathedral Bell Tower | Medium | The only established cathedral-scale temple complex is the Sanguine Reliquary on the mountain. The source does not explicitly name it, so this remains provisional. |
| Floating Slate Debris Field | High | The source places floating slate over an abyss, matching the shattered high-route and chasm geography. |
| Gothic Belfry Tower Ascent | Medium | A rigid stone tower ascent with gargoyles fits the mountain temple/Reliquary complex, though the source does not name it. |
| Ruined Watchtower Incline | High | The adventure is explicitly an ascent to a watchtower summit. |
| Shattered Canyon Gantry | High | The source requires grappling across chasm gantries under abnormal gravity, matching the upper chasm route. |
| Silver Stag Campfire Night Encounter | Medium | The Silver Stags' dead and surviving companies are tied most strongly to the high routes and Silver Stag crossing. |
| Subterranean Crypts | Low | Ghost Captain Varkash Alistair and ancient summoning obelisks make the Reliquary/high-route crypt network the best present fit, but the source gives no exact location. |

### Drowned Coast — 2 locations

| Location | Confidence | Lore basis |
| --- | --- | --- |
| Subterranean Salt Cave Vault | High | Salt spray, salt pillars and smuggling align directly with the coastal salt environment; Oakhaven canonically imports salt rather than producing it locally. |
| Subterranean Salt-Mine Vaults | High | Salt extraction and mineral brine align with the Drowned Coast, while the Blackwood Basin economy is described as importing salt. |

### Oakhaven Area — 3 locations

| Location | Confidence | Lore basis |
| --- | --- | --- |
| Border Watch Post Fortress Wall | Medium | A maintained fortress wall operated by Oakhaven's Warden is best treated as part of the settlement's defended perimeter rather than a free-standing wilderness camp. |
| Demolition Site at the Border Wall | Medium | The built border wall and organized demolition/defense activity fit Oakhaven's gate-and-wall infrastructure. |
| Multi-Story Merchant Mansion | High | A large merchant residence, servants and stolen luxury artifacts fit the settled trade center. |

### Right Bank and Waterways — 4 locations

| Location | Confidence | Lore basis |
| --- | --- | --- |
| Shroud Wetland Isle | High | A rising-water wetland island fits the river-and-waterway landscape more closely than the oceanic coast. |
| Shrouded Wetland Crossing | High | Floating logs, diving carapaces, fast current and stranded villagers directly match the inland working waterways. |
| Submerged DFA Vault Laboratory | Medium | The source says the laboratory is submerged but not oceanic; the basin's river and floodplain system is the least assumptive placement. |
| Subterranean Mud-Brick Cellars | Medium | Mud-brick construction, trade-caravan participants and cellar rescue fit the Mud-Market/working-lowland cluster. |

### Rural Outskirts and Deep Timber — 23 locations

| Location | Confidence | Lore basis |
| --- | --- | --- |
| Blackwood Basin Subsurface Vault (Sector 4) | Medium | The invalid “Sector 4” residue cannot control geography. The only reliable claim is a buried Blackwood Basin site, best grouped with remote excavations outside the civic core. |
| DFA Field Research Clinic & Sealed Mobile Lab | High | The source places the specimen near Oakhaven against a dead pine and uses a mobile field laboratory, indicating countryside rather than a civic facility. |
| Fortified Wooden Palisade Outpost | High | The source explicitly calls it a frontier outpost manned by forest rangers during a fog surge. |
| Inverted Mirror Chamber | Medium | It fits the established cluster of old manor and pre-Shattering stasis sites in the Rural Outskirts, although its source does not name the manor. |
| Non-Linear DFA Vault System | Medium | A DFA exploration vault is more consistent with an excavation outside the settlement than with Oakhaven's civic core. |
| Overgrown Ruin Ravine over a Tar Pit | High | Overgrown ravine, vines and hostile wilderness match the Deep Timber/countryside Area. |
| Pre-Shattering Hidden Vault | Medium | A concealed archaeological vault fits the rural excavation belt; the source does not identify a settlement or named ruin. |
| Ruined Shroud Survey Station | High | The source places the station in deep fog and makes it a defended field expedition site. |
| Sealed Pre-Shattering Trench Site & Breached Tomb | High | The source explicitly places the excavation near Oakhaven, outside the maintained civic center. |
| Shroud Frontier Scrubland & Stranded Walker Chassis | High | The source explicitly says the walker broke down outside Oakhaven on the Shroud frontier. |
| Shroud-Veiled Ravine & Sealed Trade Wagons | High | A vanished caravan in a fogged ravine is a road-and-wilderness location. |
| Shrouded Forest Canopy | High | Generic Shrouded forest and canopy action belong to the Deep Timber unless the source identifies the petrified Ghost Woods. |
| Shrouded Forest Clearing | High | The adventure is a false caravan stop in a forest clearing on Oakhaven travel routes. |
| Slate Quarry Sub-Level | High | Quarrying is part of Blackwood Basin's maintained economy; the quarry is an industrial site outside the civic core. |
| Slate Quarry Subterranean Vaults | High | The location is explicitly beneath a working slate quarry serving miners and teamsters. |
| Slate Quarry Tomb | High | The source places the tomb inside a quarry breached by working masons. |
| Subterranean Agromantic Barrow | High | A buried barrow discovered by a local antiquarian fits the countryside/old-manor archaeological belt. |
| Subterranean Mine Galleries & Pre-Shattering Chamber | High | The source calls this a marginal mine that supplies fuel for Oakhaven lamps, placing the operation outside the civic center but within its rural economy. |
| Subterranean Quartz Vault | High | Canon describes pre-Shattering Blackwood Basin as containing slate and crystal workings; a quartz excavation fits the rural mining belt. |
| Subterranean Slate Maze beneath Tumulus Hill | High | The site is beneath the same rural burial-mound/quarry landscape identified in the existing-assignment audit. |
| Subterranean Slate Mine Tunnels | High | The location is a working mine with miners, pumps and collapsing tunnels; it fits the rural extraction belt. |
| Subterranean Snarf Hive | Medium | A dangerous underground creature hive belongs outside settlement control; Rural Outskirts is the most practical current grouping, but no exact geography is given. |
| Vertical Slate Mine Shaft | High | The source explicitly identifies a slate mine shaft, matching the Blackwood Basin extraction economy outside Oakhaven proper. |

### Ashen Wastes — 13 locations

| Location | Confidence | Lore basis |
| --- | --- | --- |
| Agromantic Construction Vault | Medium | A deep pre-Shattering construction vault using animated slate fits the Wastes' lost-infrastructure and excavation role. |
| Agromantic Rune Chamber | Low | The ancient elemental chamber fits an excavated Wastes ruin, but the source supplies no geographic clue beyond its Agromantic construction. |
| Alchemical Vault Laboratory | Low | A dangerous alchemical vault fits the Wastes' lost-knowledge sites, but the source does not state whether it is a ruin or active facility. |
| Burning Monastery | High | It is part of the source's continuous Ashen sequence and directly matches the Wastes' burned religious ruins. |
| Collapsing Cathedral Crypt | High | Ruined cathedrals are a defining feature of the Ashen Wastes; the source describes a crumbling cathedral and crypt. |
| Graveyard Crypt of the Undead Count | Medium | Vampire lords, ghosts and burial ruins are explicitly characteristic of the Ashen Wastes. |
| High Aqueduct Ruin | High | The source title and surrounding Ashen sequence identify this as the Shattered Aqueduct of Ashes. |
| High Noble Burial Vault | High | The source explicitly identifies it as the Crypt of the Ashen Nobility. |
| Pre-Shattering Energy Vault | Medium | A dangerous ancient energy installation fits the Wastes' excavated lost-knowledge landscape; exact placement remains unstated. |
| Pre-Shattering Tiled Battle Board | Low | The constructed pre-Shattering arena fits an excavated city ruin, but the source provides no direct Area evidence. |
| Ruined DFA Archives | Medium | A ruined archive sought by rival archaeological factions fits the Wastes' lost-knowledge role. |
| Rusted Iron Construct Arena | Medium | A decayed construct arena fits a ruined-city excavation better than a living settlement or natural Area. |
| Shroud Ruin Courtyard | Medium | A weaponized ruin courtyard fits the Wastes' dense ruin environment; the source does not explicitly mention ash or glass. |

### Cross-Area — 1 location

| Location | Proposed Area membership | Confidence | Lore basis |
| --- | --- | --- | --- |
| Central Convergence Plaza of the Merging Valleys | All seven maintained Areas | High | The source defines this as a campaign-final state in which all Severed Valleys merge at one convergence. Multiple `area_ids` accurately expresses that cross-Area premise without inventing a new permanent Area. |

## Proposed implementation after operator approval

For each approved location, update the connected data together:

1. set the location's `area_ids`;
2. replace a root-only `location_ids`/`parent_location_id` with the approved Area parent where appropriate;
3. add the location to the Area's `child_location_ids`;
4. propagate the resulting Area union to its linked adventure and other directly associated records;
5. update both `indexes/canon-index.yaml` and `indexes/location-index.yaml`;
6. rebuild the browser snapshot and distribution files;
7. run schema, reference, index, source-coverage and UI tests; and
8. verify the compiled/deployed search results before committing.

Low-confidence assignments should remain visibly draft. Area placement must not be misread as approval of the adventure, proof of exact coordinates, or promotion of source theory into canon.
