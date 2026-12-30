---
schema_version: 2
id: manuscript.severed-valleys.regional-travel-and-airship-circuits
title: "Regional Travel and Airship Circuits"
status: draft
visibility: gm-only
manuscript_role: supporting-reference
source_mode: editorial-synthesis
collection_ids:
- severed-valleys
subject_ids:
- location.severed-valleys.severed-valleys
- location.severed-valleys.eagles-nest
- location.severed-valleys.talon-outpost
- location.severed-valleys.drowned-march
- location.severed-valleys.reliquary-road
- location.severed-valleys.old-ada-rell-estate
- concept.severed-valleys.shroud
adventure_id: null
canon_dependencies: []
conflict_ids: []
asset_ids: []
source_paths:
- "C:/Work/world-maps/working-docs/03-world-places-and-transport-gaps.md"
ingestion_batch_ids:
- ingest-20261229-world-geography-drafts
source_references:
- source_path: "C:/Work/world-maps/working-docs/03-world-places-and-transport-gaps.md"
  ingestion_batch_id: ingest-20261229-world-geography-drafts
  locator: Reviewed compatible world and transport material
  evidence_kind: direct
  notes: Working extract compared with maintained Catalog records.
transformations:
- Selected absent details for additive draft ingestion.
---

# Regional Travel and Airship Circuits

These proposed circuits add service conditions and connections to the Catalog's established roads and basin airship stops. Terminal and route labels below are working references.

Airships follow surveyed corridors and stable crossings marked by paired sky anchors. Their navigators need local knowledge and remembered sequences of markers. Altitude does not cancel the Shroud's dimensional separation. Wind, damaged anchors, unmaintained approaches, and the availability of a suitable vessel determine which passages are currently usable.

Small destinations need only a mooring cable, a safe clearing or ledge, a keeper, and a practical reason for ships to stop. Cargo, medical visits, pilgrims, field teams, seasonal markets, and repairs sustain routes beyond the cities. Existing roads retain their value for local movement and affordable freight.

## Destination register

| Terminal | Destination | Type and reason for a stop | Location reference |
| --- | --- | --- | --- |
| T01 | Eagle's Nest High Landing | Hub; regional passengers and mountain goods. | H1 |
| T02 | Talon Cloudhook | Small outpost landing; provisions, guard dispatches, and party departure. | S005 beside Talon Outpost S001 |
| T03 | Meadow Windpost | Proposed small transfer ledge on the meadow approach, outside the tiny clearing; seasonal gatherers and archaeological teams. | S002 |
| T04 | Quiet Vigil Mooring | Sanctuary landing; healers, pilgrims, and southern expeditions. | S004 |
| T05 | Reedhook | A small Drowned March transfer landing; raised-causeway supplies. | S033 |
| T06 | Lantern Chain | Northern mountain landing; route keepers and Reliquary Road parties. | S022 |
| T07 | Ilyrath Crown Pier | Hub; forest goods and invited travelers. | H2 |
| T08 | Fen Lantern | Marsh landing; transfers to Avarra's warded causeway. | S061 |
| T09 | Dawnmere Orchard Mast | Hub; harvest trade and charter business. | H3 |
| T10 | Bellwater Tide Mast | Hub; river passengers and waterland goods. | H4 |
| T11 | Salt Ladder | Independent escarpment landing; the approach to Serevain's interior. | S075 |
| T12 | Khar Dorum Lake Mast | Hub; mountain communities and instrument freight. | H5 |
| T13 | Embercrown Kiln Mast | Hub; upland passengers and valuable finished glass. | H6 |
| T14 | Windward Mooring | Island entry station; weather clearance and transfer to local pilots. | S121 |
| T15 | Lumenreach College Mast | Hub; scholars, island supplies, and DFA dispatches. | H7 |
| T16 | Ada-Rell Orchard Mast | Estate landing for occasional commissioned reclamation and supply flights. | S024 |

## Airship destination route chart

Route codes below identify passages, not straight-line geographic distances. Lines between distant existing regions still represent journeys of hundreds of miles.


```mermaid
flowchart LR
  subgraph VAEL[The Vael]
    T01[Eagle's Nest]
    T02[Talon Cloudhook]
    T03[Meadow Windpost]
    T04[Quiet Vigil Mooring]
    T05[Reedhook]
    T06[Lantern Chain]
    T07[Ilyrath]
    T16[Ada-Rell Orchard Mast]
    T01 ---|R01| T02
    T02 ---|R02| T03
    T03 ---|R03| T04
    T01 ---|R04| T07
    T02 ---|R05| T06
    T06 ---|R06| T16
    T16 ---|R07| T05
    T05 ---|R08| T04
  end
  subgraph AVARRA[Avarra]
    T08[Fen Lantern]
    T09[Dawnmere]
    T10[Bellwater]
    T08 ---|R10| T09
    T09 ---|R11| T10
  end
  subgraph SEREVAIN[Serevain]
    T11[Salt Ladder]
    T12[Khar Dorum]
    T13[Embercrown]
    T11 ---|R13| T12
    T12 ---|R14| T13
    T11 ---|R15| T13
  end
  subgraph NACRE[The Nacre Crown]
    T14[Windward Mooring]
    T15[Lumenreach]
    T14 ---|R17| T15
  end
  T07 ---|R09| T08
  T04 ---|R12| T11
  T01 ---|R16| T14
  T13 ---|R18| T14
```

| Route | Terminals | Service and adventure use |
| --- | --- | --- |
| R01 | T01 to T02 | Regular alpine supply service when the gorge winds permit. Talon remains the party's initial base. |
| R02 | T02 to T03 | Short seasonal field service to an approach ledge outside the meadow. Ground travel still reaches the clearing and gates. |
| R03 | T03 to T04 | Southern charter after the sanctuary approach beacon is restored. Ships avoid the blighted ground; a landing does not clear its threats. |
| R04 | T01 to T07 | Regional forest trade, dependent on Ilyrath's receiving invitation. |
| R05 | T02 to T06 | Long northern alpine corridor, requiring a vessel and navigator equipped for its crossings. |
| R06 | T06 to T16 | Commissioned northern-to-basin service stopping near Old Ada-Rell Estate and at the Windmill (`Miller's Watermill`) near Oakhaven; estate mystery items remain separate from airship routes. |
| R07 | T16 to T05 | Seasonal field supply passage to Drowned March causeway workers. |
| R08 | T05 to T04 | Long southern connection between distant regions, flown only with its intermediate marker sequence verified. |
| R09 | T07 to T08 | Cross-channel service to the Sedge Neck approach; ships exchange cargo with marsh travelers. |
| R10 | T08 to T09 | Avarran harvest and passenger service over flood-prone ground. |
| R11 | T09 to T10 | Local waterland freight; boats remain the cheaper everyday alternative. |
| R12 | T04 to T11 | Southern expedition passage over the intervening country and estuary into Serevain. |
| R13 | T11 to T12 | Mountain service carrying food, instruments, and passengers; limited by high weather. |
| R14 | T12 to T13 | Regional interior passage supporting the spring compact and mountain trade. |
| R15 | T11 to T13 | Lower escarpment freight passage, an alternative to the mountain leg. |
| R16 | T01 to T14 | Scheduled island crossing during the cloud break, using a Nacre-trained navigator. |
| R17 | T14 to T15 | Island pilot transfer along the inhabited shelves. Outside crews wait at Windward. |
| R18 | T13 to T14 | Advanced long-range passage through volcanic thermals and the island approaches. It can be the principal route for a later adventure rather than an extension of R16. |

## Example world-travel itineraries

Each adventure supplies its own destination chart: show its available terminals and routes clearly, including its return passage. The world chart records possibilities; it does not promise daily service everywhere.

- **Northern expedition:** R05 and R06 open the Reliquary Road and selected basin sites. Island and southern services may be absent from this vessel's itinerary.
- **DFA investigation:** R04, R09, R10, R11, R16, and R17 provide alternative research journeys. Invitations, recovered records, or a repaired station can add a destination.
- **Harrowed expedition:** R03, R08, and R12 connect the sanctuary, distant March, and southern landmass as the expedition restores its approach markers.
- **Later upland or island campaign:** R13 through R18 offer different departures and destinations, with more demanding exploration between them.

An unavailable passage has a practical explanation such as weather, a damaged station, a missing pilot, or a charter serving a different circuit. A chart can show a tempting distant destination before the party has a way to reach it. The GM can expand or replace the itinerary as adventures are selected.

## Other crossings

| Reference | Connection | Travel and access |
| --- | --- | --- |
| G01 | Border Seedhouse → Paired Mile Shelters | Seasonal warded Sedge Neck path to the opposite-shore shelter. A flooded route may require boat or airship passage. |
| G03 | Khar Dorum → Embercrown | Mountain and terrace road. |
| G04 | Windward Mooring → Lumenreach | Local shelf path and island pilot transfer. |
| G05 | Salt Ladder → Khar Dorum | Escarpment stair and mountain road. |
| G06 | Salt Ladder → Embercrown | Lower escarpment and terrace road. |
| G07–G10 | Fen Lantern → ruins → cave entrance → bone yard → cemetery | Connected overland hill tracks across southeastern Avarra. |
| W01 | Dawnmere → Bellwater | Ordinary river freight subject to local flood conditions. |
| W02 | Far-bank Kitchen → Paired Mile Shelters | Shallow-channel crossing to the opposite-shore shelter when the seasonal path is unsafe. |
| W03 | Fen Lantern → Bellwater | Shallow-draft coastal boat into the principal river. |

The Catalog maintains the Eagle's Nest–Talon road and the two Blackwood Basin airship stops, near the Old Ada-Rell Estate and at Miller's Watermill near Oakhaven. T16 names the proposed landing near the estate within that existing arrangement.
