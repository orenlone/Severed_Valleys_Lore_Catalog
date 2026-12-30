---
schema_version: 2
batch_id: ingest-20261229-world-geography-drafts
status: complete
source_root: "C:/Work/world-maps/working-docs"
scope: Add compatible descriptions, ideas and travel details from the world-map working documents as draft Catalog manuscripts.
protected_source_paths: []
started_on: "2026-12-29"
completed_on: "2026-12-29"
---

# Ingestion Record — World Geography Drafts

The Lore Catalog governs established names, identities, placement and continuity. This intake adds compatible material on missing topics and expands existing topics through draft reference manuscripts. Eagle's Nest and Talon Outpost each received one link to their shared manuscript. Their existing lore fields and statuses were preserved.

## Inventory and outcomes

| Working source | Bytes | SHA-256 | Outcome |
| --- | ---: | --- | --- |
| `01-thread-world-data-extract.md` | 405585 | `0739e60554186ef0c1b56ef21f76fe0a763f1ec07f1b69fd2cbdf935590b6316` | Recovered omitted cultures, historical accounts, small-place prose and campaign-entry details. Existing canon and older diagram data remain in their existing homes. |
| `02-vael-roads-and-geography-gaps.md` | 36964 | `53ae6e1a3458ff0a5bb6dcfb63b9e00a81f20e69b6dd27450c2f22319b223a71` | Added settlement detail, proposed regional sites and Alpine environmental descriptions. |
| `03-world-places-and-transport-gaps.md` | 50949 | `f29941c5f3fe57a362f03d3bd9b706b3627e2fd88235c48f9f89c09e6772fcc4` | Added missing land and hub descriptions, small-place proposals and travel details. |

## Catalog destinations

| Draft manuscript ID | File | Contribution |
| --- | --- | --- |
| `manuscript.severed-valleys.vael-places-and-alpine-settlements` | [Vael places and Alpine settlements](../manuscripts/locations/vael-places-and-alpine-settlements.md) | Expansion of the existing Vael locations and retention of proposed places and story hooks. Includes six Eagle's Nest districts, 31 numbered premises, four Talon compound zones and Ilyrath. |
| `manuscript.severed-valleys.avarra-places` | [Avarra](../manuscripts/locations/avarra-places.md) | New draft geography, Dawnmere, Bellwater, 34 small places and four descriptive southeastern hill features. |
| `manuscript.severed-valleys.serevain-places` | [Serevain](../manuscripts/locations/serevain-places.md) | New draft geography, Khar Dorum, Embercrown and 45 small places, including the reassigned estuary and approach sites. |
| `manuscript.severed-valleys.nacre-crown-places` | [The Nacre Crown](../manuscripts/locations/nacre-crown-places.md) | New draft island geography, Lumenreach and 20 small places. The DFA headquarters retains its existing canonical identity. |
| `manuscript.severed-valleys.regional-travel-and-airship-circuits` | [Regional travel](../manuscripts/locations/regional-travel-and-airship-circuits.md) | Proposed receiving sites and service conditions for 16 terminals and 18 airship routes, with additional ground and water connections. |
| `manuscript.severed-valleys.regional-peoples-and-source-accounts` | [Regional peoples and inherited accounts](../manuscripts/locations/regional-peoples-and-source-accounts.md) | Expansion of regional cultures and roster direction, attributed elven accounts and two institutional proposals. |

## Identity and continuity

The 140 small-place entries were accounted for. The draft manuscripts retain 139 entries with missing detail. S001 is the existing Talon Outpost, and its missing zone descriptions and campaign context are included as an expansion. Ironwood Canopy Outpost, Old Ada-Rell Estate and Spore-scarred Logging Camp reuse their existing identities. The Sanctuary follows the Catalog's spelling. The four lands and additional hubs and small places are preserved as draft prose. The current Catalog location hierarchy, existing resident assignments and canon statuses govern.

The main Vael routes, the established DFA headquarters statement, wholly covered lore and superseded map claims were excluded from re-ingestion. Current sources distinguish the local ravine from Needlewash Gorge, Eagle's Nest Inn from Talon's Wayfarer's Rest, and the two elven ruin sites from one another. Older Atlas placement data, image-marker pixels, artwork, private adventure material and unreviewed NPC identities stay in their source collections. Pending exact locations and optional story outcomes remain open in the manuscripts.

## Canon context used

The starting Catalog commit was `908dca133e59af1cd0f409692d0dd8a2b3383521`, with the operator's existing uncommitted edits retained. The canon and location indexes, the 29 December Vael decision and maintained location, Shroud, Shattering, Agromancy, elven story and DFA records govern the selections. The manuscripts' `subject_ids` and `canon_dependencies` identify the relevant maintained records. Referenced earlier canonical manuscripts were absent from this checkout. The existing Gar De Shah classification conflict remains open.

## Verification and handoff

The maintained validator found no errors in the new manuscript or intake files. Before and after the intake, it reported the same 1,009 findings outside the search snapshot. The frozen search snapshot accounts for five current findings, three more than before the intake. The new drafts are available directly from their manuscript files. Byte comparison confirmed that the only changes to the 720 original tracked text files were the two manuscript links.

The source files remain in their original locations. No intake payload was staged in `dump/`. No schema, taxonomy, template, validator, routing index, asset, or publishing configuration was edited. The batch remains local and uncommitted.
