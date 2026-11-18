#!/usr/bin/env python3
"""Patch catalog search app.js for lore focus."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
APP_JS = ROOT / "tools" / "catalog-search" / "app.js"

def main():
    text = APP_JS.read_text(encoding="utf-8")

    # 1. Update elements definition
    old_elements = """  const elements = {
    searchPanel: document.querySelector("#search-panel"),
    searchWorkspace: document.querySelector("#search-workspace"),
    search: document.querySelector("#search-input"),
    clear: document.querySelector("#clear-filters"),
    emptyClear: document.querySelector("#empty-clear"),
    adventuresOnly: document.querySelector("#adventures-only"),
    typeFilters: document.querySelector("#type-filters"),
    statusFilters: document.querySelector("#status-filters"),
    stageFilters: document.querySelector("#stage-filters"),
    modeFilters: document.querySelector("#mode-filters"),
    renderedToken: document.querySelector("#rendered-token-filter"),
    renderedTokenCount: document.querySelector("#rendered-token-count"),
    mechanicStyle: document.querySelector("#mechanic-style-filter"),
    area: document.querySelector("#area-filter"),
    location: document.querySelector("#location-filter"),
    faction: document.querySelector("#faction-filter"),
    deity: document.querySelector("#deity-filter"),
    level: document.querySelector("#level-filter"),
    sort: document.querySelector("#sort-order"),"""

    new_elements = """  const elements = {
    searchPanel: document.querySelector("#search-panel"),
    searchWorkspace: document.querySelector("#search-workspace"),
    search: document.querySelector("#search-input"),
    clear: document.querySelector("#clear-filters"),
    emptyClear: document.querySelector("#empty-clear"),
    adventuresOnly: document.querySelector("#adventures-only"),
    typeFilters: document.querySelector("#type-filters"),
    statusFilters: document.querySelector("#status-filters"),
    renderedToken: document.querySelector("#rendered-token-filter"),
    renderedTokenCount: document.querySelector("#rendered-token-count"),
    area: document.querySelector("#area-filter"),
    location: document.querySelector("#location-filter"),
    faction: document.querySelector("#faction-filter"),
    deity: document.querySelector("#deity-filter"),
    sort: document.querySelector("#sort-order"),"""

    if old_elements in text:
        text = text.replace(old_elements, new_elements)
        print("Updated elements mapping.")
    else:
        print("Warning: old_elements not found.")

    # 2. Update refreshLocationOptions and initializeFilters
    old_init = """  function refreshLocationOptions() {
    const selectedArea = elements.area.value;
    const previousLocation = elements.location.value;
    const locationIds = records
      .filter((record) => {
        if (record.record_type !== "location") return false;
        if (["world", "continent", "region", "area"].includes(locationKind(record.id))) return false;
        return !selectedArea || (record.area_ids || []).includes(selectedArea);
      })
      .map((record) => record.id);
    const anyOption = document.createElement("option");
    anyOption.value = "";
    anyOption.textContent = selectedArea ? "Any location in this area" : "Any specific location";
    elements.location.replaceChildren(anyOption);
    addSelectOptions(elements.location, locationIds);
    elements.location.value = locationIds.includes(previousLocation) ? previousLocation : "";
  }

  function initializeFilters() {
    const adventures = records.filter((record) => record.adventure_facets);
    addCheckboxGroup(elements.typeFilters, records.map((record) => record.record_type), "types");
    addCheckboxGroup(elements.statusFilters, records.map((record) => record.status), "statuses");
    addCheckboxGroup(
      elements.stageFilters,
      adventures.map((record) => record.adventure_facets.development_stage),
      "stages",
    );
    addCheckboxGroup(
      elements.modeFilters,
      adventures.flatMap((record) => record.adventure_facets.play_modes || []),
      "modes",
    );
    addSelectOptions(
      elements.area,
      records
        .filter((record) => record.record_type === "location" && locationKind(record.id) === "area")
        .map((record) => record.id),
    );
    refreshLocationOptions();
    addSelectOptions(
      elements.faction,
      adventures.flatMap((record) => record.adventure_facets.faction_ids || []),
    );
    addSelectOptions(
      elements.deity,
      adventures.flatMap((record) => record.adventure_facets.deity_ids || []),
    );
  }"""

    new_init = """  function recordBelongsToTier(record, tierId) {
    if (!tierId) return true;
    if (record.id === tierId) return true;
    const locIds = record.location_ids || [];
    if (locIds.includes(tierId)) return true;

    for (const lid of locIds) {
      const locDetails = detailsById[lid] || byId.get(lid);
      const ancestors = locDetails?.geography?.ancestor_location_ids || [];
      if (ancestors.includes(tierId)) return true;
      let curr = locDetails?.geography?.parent_location_id;
      let depth = 0;
      while (curr && depth < 10) {
        if (curr === tierId) return true;
        curr = detailsById[curr]?.geography?.parent_location_id;
        depth++;
      }
    }

    if (record.record_type === "location") {
      const locDetails = detailsById[record.id] || record;
      const ancestors = locDetails?.geography?.ancestor_location_ids || [];
      if (ancestors.includes(tierId)) return true;
      let curr = locDetails?.geography?.parent_location_id;
      let depth = 0;
      while (curr && depth < 10) {
        if (curr === tierId) return true;
        curr = detailsById[curr]?.geography?.parent_location_id;
        depth++;
      }
    }

    if (record.record_type === "asset") {
      const entityId = detailsById[record.id]?.usage?.entity_id;
      if (entityId && byId.has(entityId)) {
        return recordBelongsToTier(byId.get(entityId), tierId);
      }
    }

    if (tierId === "location.severed-valleys.unassigned") {
      const details = detailsById[record.id] || record;
      const homeLoc = details?.continuity?.home_location_id || details?.continuity?.current_location_id;
      if (homeLoc === tierId) return true;
    }

    return false;
  }

  function recordMatchesFaction(record, factionId) {
    if (!factionId) return true;
    if (record.id === factionId) return true;
    const details = detailsById[record.id] || record;
    const factions = [
      ...(details.continuity?.faction_ids || []),
      ...(details.population?.faction_ids || []),
      ...(details.organization?.branch_faction_ids || []),
      details.organization?.parent_faction_id,
    ].filter(Boolean);
    if (factions.includes(factionId)) return true;
    const reverse = reverseLinks[factionId] || [];
    if (reverse.includes(record.id)) return true;
    const text = searchText(record);
    return text.includes(normalize(displayName(factionId)));
  }

  function recordMatchesDeity(record, deityId) {
    if (!deityId) return true;
    if (record.id === deityId) return true;
    const reverse = reverseLinks[deityId] || [];
    if (reverse.includes(record.id)) return true;
    const text = searchText(record);
    return text.includes(normalize(displayName(deityId)));
  }

  function refreshLocationOptions() {
    const selectedTier = elements.area ? elements.area.value : "";
    const previousLocation = elements.location ? elements.location.value : "";
    const locationIds = records
      .filter((record) => {
        if (record.record_type !== "location") return false;
        if (["world", "continent", "region"].includes(locationKind(record.id))) return false;
        if (!selectedTier) return true;
        return recordBelongsToTier(record, selectedTier);
      })
      .map((record) => record.id);
    const anyOption = document.createElement("option");
    anyOption.value = "";
    anyOption.textContent = selectedTier ? "Any location in this tier" : "Any specific location";
    elements.location.replaceChildren(anyOption);
    addSelectOptions(elements.location, locationIds);
    elements.location.value = locationIds.includes(previousLocation) ? previousLocation : "";
  }

  function initializeFilters() {
    addCheckboxGroup(elements.typeFilters, records.map((record) => record.record_type), "types");
    addCheckboxGroup(elements.statusFilters, records.map((record) => record.status), "statuses");
    refreshLocationOptions();
    if (elements.faction) {
      addSelectOptions(
        elements.faction,
        records.filter((record) => record.record_type === "faction").map((record) => record.id),
      );
    }
    if (elements.deity) {
      addSelectOptions(
        elements.deity,
        records.filter((record) => record.record_type === "deity").map((record) => record.id),
      );
    }
  }"""

    if old_init in text:
        text = text.replace(old_init, new_init)
        print("Updated refreshLocationOptions and initializeFilters.")
    else:
        print("Warning: old_init not found.")

    # 3. Update token filter check & recordMatches
    old_matches = """  function adventureHasRenderedToken(record) {
    if (!record.adventure_facets) return false;
    const details = detailsById[record.id] || record;
    return linkedAssetIds(details, true).some(isRenderedTokenAsset);
  }

  function recordMatches(record, terms) {
    if (state.types.size && !state.types.has(record.record_type)) return false;
    if (state.statuses.size && !state.statuses.has(record.status)) return false;
    if (state.catalogFacet) {
      const values = state.catalogFacet.kind === "tag" ? (record.tags || []) : (record.keywords || []);
      if (!values.some((value) => normalize(value) === normalize(state.catalogFacet.value))) return false;
    }
    if (elements.area.value && record.id !== elements.area.value && !(record.area_ids || []).includes(elements.area.value)) return false;
    if (elements.location.value && record.id !== elements.location.value && !(record.location_ids || []).includes(elements.location.value)) return false;

    const facets = record.adventure_facets;
    if (elements.renderedToken.checked && !adventureHasRenderedToken(record)) return false;
    if (elements.mechanicStyle.value && !mechanicStyles(record).includes(elements.mechanicStyle.value)) return false;
    if (state.stages.size && (!facets || !state.stages.has(facets.development_stage))) return false;
    if (state.modes.size && (!facets || ![...state.modes].every((mode) => (facets.play_modes || []).includes(mode)))) return false;
    if (elements.faction.value && (!facets || !(facets.faction_ids || []).includes(elements.faction.value))) return false;
    if (elements.deity.value && (!facets || !(facets.deity_ids || []).includes(elements.deity.value))) return false;

    const requestedLevel = Number.parseInt(elements.level.value, 10);
    if (Number.isFinite(requestedLevel)) {
      if (!facets || facets.level_min == null || facets.level_max == null) return false;
      if (requestedLevel < facets.level_min || requestedLevel > facets.level_max) return false;
    }
    return matchScore(record, terms) >= 0;
  }"""

    new_matches = """  function recordHasRenderedToken(record) {
    if (record.record_type === "asset") {
      return isRenderedTokenAsset(record.id);
    }
    const details = detailsById[record.id] || record;
    if (linkedAssetIds(details, true).some(isRenderedTokenAsset)) return true;
    const reverse = reverseLinks[record.id] || [];
    return reverse.some(isRenderedTokenAsset);
  }

  function recordMatches(record, terms) {
    if (state.types.size && !state.types.has(record.record_type)) return false;
    if (state.statuses.size && !state.statuses.has(record.status)) return false;
    if (state.catalogFacet) {
      const values = state.catalogFacet.kind === "tag" ? (record.tags || []) : (record.keywords || []);
      if (!values.some((value) => normalize(value) === normalize(state.catalogFacet.value))) return false;
    }
    if (elements.area?.value && !recordBelongsToTier(record, elements.area.value)) return false;
    if (elements.location?.value && record.id !== elements.location.value && !(record.location_ids || []).includes(elements.location.value)) return false;
    if (elements.renderedToken?.checked && !recordHasRenderedToken(record)) return false;
    if (elements.faction?.value && !recordMatchesFaction(record, elements.faction.value)) return false;
    if (elements.deity?.value && !recordMatchesDeity(record, elements.deity.value)) return false;

    return matchScore(record, terms) >= 0;
  }"""

    if old_matches in text:
        text = text.replace(old_matches, new_matches)
        print("Updated recordMatches.")
    else:
        print("Warning: old_matches not found.")

    # 4. Update activeFilterLabels and renderActiveFilters
    old_chips = """    state.types.forEach((value) => values.push(`Type: ${label(value)}`));
    state.statuses.forEach((value) => values.push(`Status: ${label(value)}`));
    state.stages.forEach((value) => values.push(`Stage: ${label(value)}`));
    state.modes.forEach((value) => values.push(`Mode: ${label(value)}`));
    if (elements.area.value) values.push(`Area: ${displayName(elements.area.value)}`);
    if (elements.location.value) values.push(`Location: ${displayName(elements.location.value)}`);
    if (elements.renderedToken.checked) values.push("Adventure asset: Has rendered token");
    if (elements.mechanicStyle.value) values.push(`Mechanic: ${label(elements.mechanicStyle.value)}`);
    if (elements.faction.value) values.push(`Faction: ${displayName(elements.faction.value)}`);
    if (elements.deity.value) values.push(`Deity: ${displayName(elements.deity.value)}`);
    if (elements.level.value) values.push(`Level: ${elements.level.value}`);
    return values;
  }

  function renderActiveFilters() {
    elements.activeFilters.replaceChildren();
    const active = activeFilterLabels();
    active.forEach((text) => elements.activeFilters.append(createElement("span", "filter-chip", text)));
    elements.activeFilterCount.textContent = `${active.length} active`;
    elements.adventuresOnly.setAttribute("aria-pressed", String(isAdventureOnly()));
  }"""

    new_chips = """    state.types.forEach((value) => values.push(`Type: ${label(value)}`));
    state.statuses.forEach((value) => values.push(`Status: ${label(value)}`));
    if (elements.area?.value) values.push(`Top-tier: ${displayName(elements.area.value)}`);
    if (elements.location?.value) values.push(`Location: ${displayName(elements.location.value)}`);
    if (elements.renderedToken?.checked) values.push("Token: Has rendered token");
    if (elements.faction?.value) values.push(`Faction: ${displayName(elements.faction.value)}`);
    if (elements.deity?.value) values.push(`Deity: ${displayName(elements.deity.value)}`);
    return values;
  }

  function renderActiveFilters() {
    elements.activeFilters.replaceChildren();
    const active = activeFilterLabels();
    active.forEach((text) => elements.activeFilters.append(createElement("span", "filter-chip", text)));
    elements.activeFilterCount.textContent = `${active.length} active`;
    if (elements.adventuresOnly) {
      elements.adventuresOnly.setAttribute("aria-pressed", String(isAdventureOnly()));
    }
  }"""

    if old_chips in text:
        text = text.replace(old_chips, new_chips)
        print("Updated activeFilterLabels and renderActiveFilters.")
    else:
        print("Warning: old_chips not found.")

    # 5. Update resetFilterState
    old_reset = """  function resetFilterState() {
    elements.search.value = "";
    elements.area.value = "";
    refreshLocationOptions();
    elements.location.value = "";
    elements.renderedToken.checked = false;
    elements.mechanicStyle.value = "";
    elements.faction.value = "";
    elements.deity.value = "";
    elements.level.value = "";
    elements.sort.value = "relevance";
    state.types.clear();
    state.statuses.clear();
    state.stages.clear();
    state.modes.clear();
    state.catalogFacet = null;
  }"""

    new_reset = """  function resetFilterState() {
    elements.search.value = "";
    if (elements.area) elements.area.value = "";
    refreshLocationOptions();
    if (elements.location) elements.location.value = "";
    if (elements.renderedToken) elements.renderedToken.checked = false;
    if (elements.faction) elements.faction.value = "";
    if (elements.deity) elements.deity.value = "";
    elements.sort.value = "relevance";
    state.types.clear();
    state.statuses.clear();
    if (state.stages) state.stages.clear();
    if (state.modes) state.modes.clear();
    state.catalogFacet = null;
  }"""

    if old_reset in text:
        text = text.replace(old_reset, new_reset)
        print("Updated resetFilterState.")
    else:
        print("Warning: old_reset not found.")

    # 6. Update listeners at bottom
    old_listeners = """  elements.renderedTokenCount.textContent = records
    .filter(adventureHasRenderedToken)
    .length
    .toLocaleString();
  const recordTotal = Number(metadata.record_count || records.length).toLocaleString();
  const manuscriptTotal = Number(metadata.manuscript_count || Object.keys(manuscriptsById).length);
  elements.recordTotal.textContent = manuscriptTotal
    ? `${recordTotal} records · ${manuscriptTotal.toLocaleString()} manuscripts`
    : `${recordTotal} records`;
  elements.sourceDate.textContent = `Index date ${metadata.last_updated || "unknown"}`;
  elements.catalogRevision.textContent = metadata.catalog_revision
    ? `Revision ${metadata.catalog_revision.slice(0, 7)}`
    : `Profile ${label(metadata.profile || "internal")}`;
  elements.snapshotSource.textContent = `Source: ${metadata.source_path || "generated catalog snapshot"} · ${label(metadata.profile || "internal")} profile`;

  elements.search.addEventListener("input", () => render(true));
  elements.area.addEventListener("change", () => {
    refreshLocationOptions();
    render(true);
  });
  [elements.renderedToken, elements.mechanicStyle, elements.location, elements.faction, elements.deity, elements.level].forEach((control) => {
    control.addEventListener("input", () => render(true));
  });
  elements.sort.addEventListener("change", () => render(false));
  elements.clear.addEventListener("click", clearFilters);
  elements.emptyClear.addEventListener("click", clearFilters);
  elements.loadMore.addEventListener("click", () => {
    state.visible += PAGE_SIZE;
    render(false);
  });
  elements.adventuresOnly.addEventListener("click", () => {
    if (isAdventureOnly()) {
      state.types.clear();
    } else {
      state.types.clear();
      state.types.add("adventure");
    }
    syncCheckboxes();
    render(true);
  });"""

    new_listeners = """  if (elements.renderedTokenCount) {
    elements.renderedTokenCount.textContent = records
      .filter(recordHasRenderedToken)
      .length
      .toLocaleString();
  }
  const recordTotal = Number(metadata.record_count || records.length).toLocaleString();
  const manuscriptTotal = Number(metadata.manuscript_count || Object.keys(manuscriptsById).length);
  elements.recordTotal.textContent = manuscriptTotal
    ? `${recordTotal} records · ${manuscriptTotal.toLocaleString()} manuscripts`
    : `${recordTotal} records`;
  elements.sourceDate.textContent = `Index date ${metadata.last_updated || "unknown"}`;
  elements.catalogRevision.textContent = metadata.catalog_revision
    ? `Revision ${metadata.catalog_revision.slice(0, 7)}`
    : `Profile ${label(metadata.profile || "internal")}`;
  elements.snapshotSource.textContent = `Source: ${metadata.source_path || "generated catalog snapshot"} · ${label(metadata.profile || "internal")} profile`;

  elements.search.addEventListener("input", () => render(true));
  if (elements.area) {
    elements.area.addEventListener("change", () => {
      refreshLocationOptions();
      render(true);
    });
  }
  [elements.renderedToken, elements.location, elements.faction, elements.deity].filter(Boolean).forEach((control) => {
    control.addEventListener("input", () => render(true));
    control.addEventListener("change", () => render(true));
  });
  elements.sort.addEventListener("change", () => render(false));
  elements.clear.addEventListener("click", clearFilters);
  elements.emptyClear.addEventListener("click", clearFilters);
  elements.loadMore.addEventListener("click", () => {
    state.visible += PAGE_SIZE;
    render(false);
  });
  if (elements.adventuresOnly) {
    elements.adventuresOnly.addEventListener("click", () => {
      if (isAdventureOnly()) {
        state.types.clear();
      } else {
        state.types.clear();
        state.types.add("adventure");
      }
      syncCheckboxes();
      render(true);
    });
  }"""

    if old_listeners in text:
        text = text.replace(old_listeners, new_listeners)
        print("Updated event listeners.")
    else:
        print("Warning: old_listeners not found.")

    APP_JS.write_text(text, encoding="utf-8")
    print("app.js patched successfully.")

if __name__ == "__main__":
    main()
