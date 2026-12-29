# Canon Decision: The Vael Continental Layout, Earth-Science Drainage, and Cliffharbor Placement

```yaml
decision_id: decision-20261229-the-vael-continent-layout-and-cliffharbor
decided: 2026-12-29
operator: owner
resolves_conflict_ids: []
affected_ids:
  - location.severed-valleys.severed-valleys
  - location.severed-valleys.the-vael
  - location.severed-valleys.noreval
  - location.severed-valleys.unassigned
  - location.severed-valleys.blackwood-basin
  - location.severed-valleys.blackwood-forest
  - location.severed-valleys.oakhaven
  - location.severed-valleys.reliquary-road
  - location.severed-valleys.drowned-march
  - location.severed-valleys.eagles-nest
  - location.severed-valleys.talon-outpost
  - location.severed-valleys.veys-dungeon
  - location.severed-valleys.needlewash-gorge
  - location.severed-valleys.elen-solaar
  - location.severed-valleys.vael-solaar
  - location.severed-valleys.harrowed-verge
  - location.severed-valleys.drowned-coast
affected_claim_ids: []
affected_adventure_outcome_ids: []
```

## Decision

The owner issued authoritative continental geography rulings for **The Vael** and its link to **Noreval — The Unlit North**, reconciled into both `Map-Atlas` and `Severed_Valleys_Lore_Catalog`:

1. **Northern Land Bridge (`The Frost-Neck` → `Noreval — The Unlit North`):**
   - A narrow sub-arctic rocky/tundra land bridge exits the north-central coast of **The Vael** (slightly west of center) heading northeastward to **The Frost-Neck**, the southern sub-arctic belt of the northern continent **Noreval — The Unlit North**. Keep snow and ice restrained so terrain remains playable and traversable.
   - Registered `location.severed-valleys.noreval` (`location_kind: continent`, `status: draft`) under `location.severed-valleys.severed-valleys`, connected reciprocally to `location.severed-valleys.the-vael`.

2. **Closed Southern Coastline & Earth-Science Drainage:**
   - Open ocean cleanly surrounds the west, south, and east coasts of The Vael (no protruding southern peninsula/land bridge).
   - Connected **granite-and-slate** alpine ranges form real drainage divides; pale limestone is local only to the cliff shelf of **Vey's Overlook / Fortress**.
   - Dendritic alpine headwaters merge into graded trunk rivers terminating in clean **single-channel coastal estuaries** — no oversized splayed river deltas and no continent-eating coastal marshes.

3. **Oakhaven → Ironwood Forest Continuity:**
   - North of **Oakhaven**, dark-pine woodland extends continuously northward through natural wooded openings/passes in the western mountain ridges directly into the broad northwestern **Ironwood Forest** (no bare rock barrier severing them).

4. **Compact Southwestern Drowned March:**
   - **The Drowned March** (with **Reedhook** and sinking raised causeways) occupies a **compact**, geographically realistic low-gradient southwestern floodplain basin — NOT consuming a vast swath of the SW continent. Completely distinct from **The Drowned Coast** and **The Harrowed Verge / Lands**.

5. **Eastern Alpine District, Talon Outpost T-Junction, and Vey's Overlook:**
   - **Eagle's Nest** sits on ancient rebuilt elven terraces along a **continuous east-central granite-and-slate alpine mountainside** overlooking a local ravine that eventually leads to **Needlewash Gorge** (not a solitary summit reached by one bridge). A major north–south through-road continues north along the mountain beside the gorge (with smaller descending tracks into the gorge) and south to **Talon Outpost**. No "Star-Gouge Switchbacks".
   - **Talon Outpost** stands a short distance **north of a T-junction** with an east–west regional road.
   - **Westbound from the T-junction** (staying north of Vey's cliff shelf), the road passes **three separate southbound turns** in order: (1) closest to the T, an inconspicuous dirt track to the concealed east-side cave approaches below the eastern cliff edge (no west-side cave; `1D-v1`); (2) the public/customer upper-terrace front entrance (`1A-v3`); (3) farther west, the rear cargo/service entrance. It then continues far west across the foggy Mistwater wet corridor to join a small access road just **south of Dead Man's Curve**.
   - **Eastbound from the T-junction**, the road crosses living **eastern coastal woodland** north of **Elen-Solaar** (no mountain barrier) toward **Ilyrath**.
   - **Vey's Overlook / Fortress** rests on a high **local pale-limestone cliff shelf** southwest of the T-junction overlooking the much lower wooded valley of **Elen-Solaar**; surface structures are two low horizontal elven buildings (`1A-v3` west, `1B-v1` east) with **no tall surface tower**. Below the eastern descent sits the tiny sunlit **Elven Highland Meadow** directly above the fortified stone gatehouse leading into **The Harrowed Verge / Lands** (**West Ravine Gate** is separate to the west).

6. **Compact Inland Harrowed Verge / Lands + Living SE Coast:**
   - Directly south of Vey's shelf and the eastern gatehouse lies **The Harrowed Verge** (alias **The Harrowed Lands**, near **Vael-Solaar** and **Sanctuary of the Broken Vigil**), kept **compact and inland**. It does **not** cover the entire southeastern coastline; living green coastal woodland and walkable rolling coastal hills line the south and southeast ocean shore.

7. **Cliffharbor / The Drowned Coast Placed NE of The Harrowed Verge:**
   - Moved `location.severed-valleys.drowned-coast` (incorporating **Cliffharbor**) out of `location.severed-valleys.unassigned` directly under `location.severed-valleys.the-vael`, placing it on The Vael's rugged jagged dark sea-cliff coastline **northeast of The Harrowed Verge / Lands** (breakwater pier, whaling docks, tidal caves, **Jonas's Lighthouse**, offshore wrecked/petrified flagship hull).

8. **Location Hierarchy Cleanup:**
   - Reconciled parent/child symmetry between `severed-valleys`, `the-vael`, `unassigned`, and The Vael's 10 direct child locations (`blackwood-basin`, `drowned-coast`, `drowned-march`, `eagles-nest`, `elen-solaar`, `harrowed-verge`, `needlewash-gorge`, `reliquary-road`, `vael-solaar`, `veys-dungeon`), leaving `talon-outpost` cleanly parented under `eagles-nest`.
   - Fixed the pre-existing YAML syntax error in `catalog/locations/veys-dungeon.yaml` (`provenance.transformations[0]`).
