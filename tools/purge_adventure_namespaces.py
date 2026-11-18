#!/usr/bin/env python3
"""Completely purge all adventure namespace paths from catalog-search and build scripts."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
APP_JS = ROOT / "tools" / "catalog-search" / "app.js"
BUILD_PY = ROOT / "tools" / "build_catalog_search.py"

def main():
    text = APP_JS.read_text(encoding="utf-8")

    # 1. Purge referenceIds
    old_ref = """  function referenceIds(record) {
    const ids = [...(record.area_ids || []), ...(record.location_ids || [])];
    const facets = record.adventure_facets;
    if (!facets) return ids;
    ids.push(
      ...(facets.faction_ids || []),
      ...(facets.deity_ids || []),
      ...(facets.participant_ids || []),
      ...(facets.component_adventure_ids || []),
    );
    if (facets.parent_adventure_id) ids.push(facets.parent_adventure_id);
    return ids;
  }"""

    new_ref = """  function referenceIds(record) {
    const ids = [...(record.location_ids || [])];
    const details = detailsById[record.id] || record;
    if (details.continuity?.faction_ids) ids.push(...details.continuity.faction_ids);
    if (details.population?.faction_ids) ids.push(...details.population.faction_ids);
    if (details.population?.resident_ids) ids.push(...details.population.resident_ids);
    if (details.population?.creature_ids) ids.push(...details.population.creature_ids);
    if (details.usage?.entity_id) ids.push(details.usage.entity_id);
    if (details.asset_ids) ids.push(...details.asset_ids);
    if (details.source_manuscripts) ids.push(...details.source_manuscripts);
    return ids;
  }"""

    if old_ref in text:
        text = text.replace(old_ref, new_ref)
        print("Purged referenceIds adventure_facets.")

    # 2. Purge dead functions
    text = re.sub(r'  function isAdventureOnly\(\) \{[\s\S]*?\}\n', '', text)
    text = re.sub(r'  function mechanicStyles\(record\) \{[\s\S]*?\}\n', '', text)

    # 3. Purge facets from renderCard
    old_render_facets = """    const facetContainer = card.querySelector(".result-facets");
    const facets = record.adventure_facets;
    if (facets) {
      addFacet(facetContainer, label(facets.adventure_kind));
      addFacet(facetContainer, label(facets.development_stage));
      if (facets.level_min != null && facets.level_max != null) {
        const range = facets.level_min === facets.level_max ? facets.level_min : `${facets.level_min}–${facets.level_max}`;
        addFacet(facetContainer, `Level ${range}`);
      }
      if (facets.estimated_hours_min != null && facets.estimated_hours_max != null) {
        const duration = facets.estimated_hours_min === facets.estimated_hours_max
          ? facets.estimated_hours_min
          : `${facets.estimated_hours_min}–${facets.estimated_hours_max}`;
        addFacet(facetContainer, `${duration} hours`);
      }
      (facets.play_modes || []).forEach((mode) => addFacet(facetContainer, label(mode)));
    } else {
      (record.tags || []).slice(0, 6).forEach((tag) => addFacet(facetContainer, label(tag)));
    }

    const links = card.querySelector(".result-links");
    if ((record.aliases || []).length) {
      const aliasLine = createElement("span", "reference-line", `Also: ${record.aliases.join(", ")}`);
      links.append(aliasLine);
    }
    addReferenceLine(links, "Areas", record.area_ids, 3);
    addReferenceLine(links, "Locations", record.location_ids, 4);
    if (facets) {
      addReferenceLine(links, "Factions", facets.faction_ids);
      addReferenceLine(links, "Deities", facets.deity_ids);
      addReferenceLine(links, "Participants", facets.participant_ids);
    }"""

    new_render_facets = """    const facetContainer = card.querySelector(".result-facets");
    (record.tags || []).slice(0, 6).forEach((tag) => addFacet(facetContainer, label(tag)));

    const links = card.querySelector(".result-links");
    if ((record.aliases || []).length) {
      const aliasLine = createElement("span", "reference-line", `Also: ${record.aliases.join(", ")}`);
      links.append(aliasLine);
    }
    addReferenceLine(links, "Locations", record.location_ids, 4);
    const details = detailsById[record.id] || record;
    if (details.continuity?.faction_ids?.length) {
      addReferenceLine(links, "Factions", details.continuity.faction_ids);
    } else if (details.population?.faction_ids?.length) {
      addReferenceLine(links, "Factions", details.population.faction_ids);
    }"""

    if old_render_facets in text:
        text = text.replace(old_render_facets, new_render_facets)
        print("Purged facets from renderCard.")

    APP_JS.write_text(text, encoding="utf-8")
    print("app.js completely purged.")

    # 4. Clean build_catalog_search.py
    b_text = BUILD_PY.read_text(encoding="utf-8")
    b_old = """            facets = entry.get("adventure_facets")
            if facets:
                for key in ("faction_ids", "deity_ids", "participant_ids", "component_adventure_ids"):
                    facets[key] = [item for item in facets[key] if item in included_ids]
                if facets["parent_adventure_id"] not in included_ids:
                    facets["parent_adventure_id"] = None"""
    if b_old in b_text:
        b_text = b_text.replace(b_old, "            pass")
        BUILD_PY.write_text(b_text, encoding="utf-8")
        print("build_catalog_search.py purged.")

if __name__ == "__main__":
    main()
