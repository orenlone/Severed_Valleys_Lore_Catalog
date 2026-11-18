(() => {
  "use strict";

  const dataset = window.SEVERED_VALLEYS_CATALOG;
  if (!dataset || !Array.isArray(dataset.records)) {
    const error = document.createElement("div");
    error.className = "fatal-error";
    error.textContent = "Catalog data could not be loaded. Keep catalog-data.js beside this HTML file.";
    document.body.append(error);
    return;
  }

  const PAGE_SIZE = 24;
  const records = dataset.records;
  const metadata = dataset.metadata || {};
  const detailsById = dataset.detailsById || Object.fromEntries(records.map((record) => [record.id, record]));
  const reverseLinksById = dataset.reverseLinksById || {};
  const assetFilesById = dataset.assetFilesById || {};
  const manuscriptsById = dataset.manuscriptsById || {};
  const manuscriptReverseLinksById = dataset.manuscriptReverseLinksById || {};
  const byId = new Map(records.map((record) => [record.id, record]));
  const manuscriptPathToId = new Map(
    Object.values(manuscriptsById).map((manuscript) => [manuscript.path, manuscript.id]),
  );
  const textCache = new Map();
  const searchFieldExclusions = new Set([
    "claims",
    "conflict_ids",
    "provenance",
    "sha256",
    "source_references",
    "source_variants",
  ]);

  const elements = {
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
    sort: document.querySelector("#sort-order"),
    resultCount: document.querySelector("#result-count"),
    showingCount: document.querySelector("#showing-count"),
    resultList: document.querySelector("#result-list"),
    emptyState: document.querySelector("#empty-state"),
    loadMore: document.querySelector("#load-more"),
    template: document.querySelector("#result-template"),
    activeFilters: document.querySelector("#active-filters"),
    activeFilterCount: document.querySelector("#active-filter-count"),
    recordTotal: document.querySelector("#record-total"),
    sourceDate: document.querySelector("#source-date"),
    catalogRevision: document.querySelector("#catalog-revision"),
    snapshotSource: document.querySelector("#snapshot-source"),
    detailView: document.querySelector("#detail-view"),
    detailBack: document.querySelector("#detail-back"),
    detailPosition: document.querySelector("#detail-position"),
    detailBadges: document.querySelector("#detail-badges"),
    detailTitle: document.querySelector("#detail-title"),
    detailId: document.querySelector("#detail-id"),
    detailSummary: document.querySelector("#detail-summary"),
    detailYaml: document.querySelector("#detail-yaml"),
    copyId: document.querySelector("#copy-id"),
    copyLink: document.querySelector("#copy-link"),
    copyFeedback: document.querySelector("#copy-feedback"),
    detailMain: document.querySelector("#detail-main"),
    detailSidebar: document.querySelector("#detail-sidebar"),
    manuscriptView: document.querySelector("#manuscript-view"),
    manuscriptBack: document.querySelector("#manuscript-back"),
    manuscriptBadges: document.querySelector("#manuscript-badges"),
    manuscriptTitle: document.querySelector("#manuscript-title"),
    manuscriptId: document.querySelector("#manuscript-id"),
    manuscriptRaw: document.querySelector("#manuscript-raw"),
    copyManuscriptLink: document.querySelector("#copy-manuscript-link"),
    manuscriptCopyFeedback: document.querySelector("#manuscript-copy-feedback"),
    manuscriptContent: document.querySelector("#manuscript-content"),
    manuscriptSidebar: document.querySelector("#manuscript-sidebar"),
  };

  const state = {
    types: new Set(),
    statuses: new Set(),
    stages: new Set(),
    modes: new Set(),
    catalogFacet: null,
    visible: PAGE_SIZE,
    currentMatches: [],
    activeRecordId: null,
    activeManuscriptId: null,
    manuscriptOriginRecordId: null,
    resultsScrollY: 0,
    copyTimer: null,
  };

  const labelOverrides = {
    npc: "NPC",
    gm: "GM",
    dfa: "DFA",
    id: "ID",
    ids: "IDs",
    hp: "HP",
    yaml: "YAML",
  };

  function createElement(tagName, className, text) {
    const element = document.createElement(tagName);
    if (className) element.className = className;
    if (text !== undefined && text !== null) element.textContent = String(text);
    return element;
  }

  function normalize(value) {
    return String(value ?? "")
      .normalize("NFKD")
      .replace(/[\u0300-\u036f]/g, "")
      .replace(/[-_]+/g, " ")
      .toLowerCase();
  }

  function label(value) {
    const raw = String(value ?? "");
    if (labelOverrides[raw]) return labelOverrides[raw];
    return raw
      .replaceAll("_", "-")
      .split("-")
      .filter(Boolean)
      .map((part) => labelOverrides[part] || part.charAt(0).toUpperCase() + part.slice(1))
      .join(" ");
  }

  function displayName(id) {
    const record = byId.get(id);
    return record ? record.title : id;
  }

  function recordHash(id) {
    return `#record=${encodeURIComponent(id)}`;
  }

  function manuscriptHash(id) {
    return `#manuscript=${encodeURIComponent(id)}`;
  }

  function repositoryUrl(path) {
    const cleanPath = String(path).replace(/^\/+/, "");
    const pathname = window.location.pathname.replace(/\\/g, "/");
    let depth = "../";
    if (pathname.includes("/tools/catalog-search/")) {
      depth = "../../";
    } else if (pathname.includes("/dist/")) {
      depth = "../";
    } else if (!pathname.includes("/")) {
      depth = "./";
    }
    return new URL(`${depth}${cleanPath}`, window.location.href).href;
  }

  function yamlUrl(record) {
    return repositoryUrl(record.path);
  }

  function recordLink(id, className = "record-link") {
    const anchor = createElement("a", className, displayName(id));
    anchor.href = recordHash(id);
    if (!byId.has(id)) {
      anchor.classList.add("unresolved-link");
      anchor.removeAttribute("href");
      anchor.title = "This referenced record is not included in the current view.";
    }
    return anchor;
  }

  function manuscriptTitle(id) {
    return manuscriptsById[id]?.title || id;
  }

  function manuscriptLink(id, className = "manuscript-record-link") {
    const anchor = createElement("a", className, manuscriptTitle(id));
    if (manuscriptsById[id]) {
      anchor.href = manuscriptHash(id);
      anchor.title = `Read ${manuscriptTitle(id)} in the manuscript viewer`;
    } else {
      anchor.classList.add("unresolved-link");
      anchor.title = "This manuscript is not included in the current view.";
    }
    return anchor;
  }

  function parseTerms(query) {
    const matches = query.match(/"[^"]+"|\S+/g) || [];
    return matches.map((term) => normalize(term.replace(/^"|"$/g, ""))).filter(Boolean);
  }

  function referenceIds(record) {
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
  }

  function flattenSearchValues(value, values, key = "") {
    if (searchFieldExclusions.has(key)) return;
    if (Array.isArray(value)) {
      value.forEach((item) => flattenSearchValues(item, values, key));
      return;
    }
    if (value && typeof value === "object") {
      Object.entries(value).forEach(([childKey, childValue]) => {
        flattenSearchValues(childValue, values, childKey);
      });
      return;
    }
    if (value !== null && value !== undefined) values.push(String(value));
  }

  function searchText(record) {
    if (textCache.has(record.id)) return textCache.get(record.id);
    const referenced = referenceIds(record).flatMap((id) => {
      const linked = byId.get(id);
      return linked ? [linked.title, ...(linked.aliases || []), id] : [id];
    });
    const values = [
      record.id,
      record.path,
      record.title,
      record.summary,
      record.record_type,
      record.status,
      ...(record.aliases || []),
      ...(record.collection_ids || []),
      ...(record.area_ids || []),
      ...(record.location_ids || []),
      ...(record.keywords || []),
      ...(record.tags || []),
      ...referenced,
    ];
    flattenSearchValues(detailsById[record.id], values);
    const rendered = normalize(values.join(" "));
    textCache.set(record.id, rendered);
    return rendered;
  }

  function matchScore(record, terms) {
    if (!terms.length) return 0;
    const title = normalize(record.title);
    const aliases = normalize((record.aliases || []).join(" "));
    const id = normalize(record.id);
    const blob = searchText(record);
    if (!terms.every((term) => blob.includes(term))) return -1;
    return terms.reduce((score, term) => {
      if (title === term) return score + 120;
      if (title.startsWith(term)) return score + 70;
      if (title.includes(term)) return score + 45;
      if (aliases.includes(term)) return score + 30;
      if (id.includes(term)) return score + 18;
      return score + 2;
    }, 0);
  }

  function countValues(values) {
    const counts = new Map();
    values.filter(Boolean).forEach((value) => counts.set(value, (counts.get(value) || 0) + 1));
    return counts;
  }

  function addCheckboxGroup(container, values, stateKey) {
    const counts = countValues(values);
    [...counts.keys()].sort((a, b) => label(a).localeCompare(label(b))).forEach((value) => {
      const option = createElement("label", "check-option");
      const input = document.createElement("input");
      input.type = "checkbox";
      input.value = value;
      input.dataset.stateKey = stateKey;
      input.addEventListener("change", () => {
        const set = state[stateKey];
        input.checked ? set.add(value) : set.delete(value);
        render(true);
      });
      option.append(
        input,
        createElement("span", "", label(value)),
        createElement("span", "option-count", counts.get(value).toLocaleString()),
      );
      container.append(option);
    });
  }

  function addSelectOptions(select, ids) {
    [...new Set(ids)]
      .filter((id) => byId.has(id))
      .sort((a, b) => displayName(a).localeCompare(displayName(b)))
      .forEach((id) => {
        const option = document.createElement("option");
        option.value = id;
        option.textContent = displayName(id);
        select.append(option);
      });
  }

  function locationKind(id) {
    return detailsById[id]?.geography?.location_kind || "";
  }

  function recordBelongsToTier(record, tierId) {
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
    const reverse = reverseLinksById[factionId] || [];
    if (reverse.includes(record.id)) return true;
    const text = searchText(record);
    return text.includes(normalize(displayName(factionId)));
  }

  function recordMatchesDeity(record, deityId) {
    if (!deityId) return true;
    if (record.id === deityId) return true;
    const reverse = reverseLinksById[deityId] || [];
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
  }

  function syncCheckboxes() {
    document.querySelectorAll("input[data-state-key]").forEach((input) => {
      input.checked = state[input.dataset.stateKey].has(input.value);
    });
  }



  function isRenderedTokenAsset(assetId) {
    const asset = detailsById[assetId];
    const file = assetFilesById[assetId] || asset?.file;
    return Boolean(
      asset?.record_type === "asset"
      && (asset.tags || []).includes("token")
      && file?.path
      && String(file.media_type || "").startsWith("image/"),
    );
  }

  function recordHasRenderedToken(record) {
    if (record.record_type === "asset") {
      return isRenderedTokenAsset(record.id);
    }
    const details = detailsById[record.id] || record;
    if (linkedAssetIds(details, true).some(isRenderedTokenAsset)) return true;
    const reverse = reverseLinksById[record.id] || [];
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
  }

  function addFacet(container, text) {
    if (!text && text !== 0) return;
    container.append(createElement("span", "facet", text));
  }

  function addReferenceLine(container, heading, ids, limit = 7) {
    const available = (ids || []).filter(Boolean);
    if (!available.length) return;
    const line = createElement("span", "reference-line");
    line.append(createElement("strong", "", `${heading}: `));
    available.slice(0, limit).forEach((id, index) => {
      if (index) line.append(document.createTextNode(", "));
      line.append(recordLink(id));
    });
    if (available.length > limit) line.append(document.createTextNode(`, +${available.length - limit} more`));
    container.append(line);
  }

  function renderCard(record) {
    const fragment = elements.template.content.cloneNode(true);
    const card = fragment.querySelector(".result-card");
    card.dataset.recordId = record.id;
    const badges = card.querySelector(".badges");
    badges.append(
      createElement("span", "badge", label(record.record_type)),
      createElement("span", "badge status", label(record.status)),
    );

    const sourceLink = card.querySelector(".source-link");
    sourceLink.href = yamlUrl(record);
    sourceLink.setAttribute("aria-label", `Open YAML for ${record.title}`);

    const title = card.querySelector(".result-title");
    title.textContent = record.title;
    title.href = recordHash(record.id);
    title.setAttribute("aria-label", `View complete record for ${record.title}`);
    card.querySelector(".result-id").textContent = record.id;
    card.querySelector(".result-summary").textContent = record.summary;

    const facetContainer = card.querySelector(".result-facets");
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
    }

    card.addEventListener("click", (event) => {
      if (event.target.closest("a, button, input, select, textarea")) return;
      openRecord(record.id);
    });
    return fragment;
  }

  function activeFilterLabels() {
    const values = [];
    const query = elements.search.value.trim();
    if (query) values.push(`Search: ${query}`);
    if (state.catalogFacet) values.push(`${label(state.catalogFacet.kind)}: ${state.catalogFacet.label}`);
    state.types.forEach((value) => values.push(`Type: ${label(value)}`));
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
  }

  function render(resetVisible = false) {
    if (resetVisible) state.visible = PAGE_SIZE;
    const terms = parseTerms(elements.search.value);
    const matches = records
      .filter((record) => recordMatches(record, terms))
      .map((record) => ({ record, score: matchScore(record, terms) }));

    const sort = elements.sort.value;
    matches.sort((left, right) => {
      if (sort === "type") {
        return left.record.record_type.localeCompare(right.record.record_type) || left.record.title.localeCompare(right.record.title);
      }
      if (sort === "title" || !terms.length) return left.record.title.localeCompare(right.record.title);
      return right.score - left.score || left.record.title.localeCompare(right.record.title);
    });

    state.currentMatches = matches.map(({ record }) => record.id);
    elements.resultCount.textContent = matches.length.toLocaleString();
    elements.resultList.replaceChildren();
    const visibleCount = Math.min(state.visible, matches.length);
    const fragment = document.createDocumentFragment();
    matches.slice(0, visibleCount).forEach(({ record }) => fragment.append(renderCard(record)));
    elements.resultList.append(fragment);

    elements.showingCount.textContent = matches.length
      ? `Showing ${visibleCount.toLocaleString()} of ${matches.length.toLocaleString()}`
      : "Showing 0 of 0";
    elements.emptyState.hidden = matches.length !== 0;
    const remaining = Math.max(0, matches.length - visibleCount);
    elements.loadMore.hidden = remaining === 0;
    elements.loadMore.textContent = remaining
      ? `Show ${Math.min(PAGE_SIZE, remaining).toLocaleString()} more — ${remaining.toLocaleString()} remaining`
      : "Show more results";
    renderActiveFilters();
  }

  function resetFilterState() {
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
  }

  function clearFilters() {
    resetFilterState();
    syncCheckboxes();
    render(true);
    elements.search.focus();
  }

  function isMeaningful(value) {
    if (value === null || value === undefined || value === "") return false;
    if (Array.isArray(value)) return value.length > 0;
    if (typeof value === "object") return Object.values(value).some(isMeaningful);
    return true;
  }

  function formatValue(value) {
    if (value === null || value === undefined || value === "") return "Not set";
    if (typeof value === "boolean") return value ? "Yes" : "No";
    if (typeof value === "number") return value.toLocaleString();
    const rendered = String(value);
    return /^[a-z0-9]+(?:[-_][a-z0-9]+)*$/.test(rendered) ? label(rendered) : rendered;
  }

  function appendValue(container, value, key = "") {
    if (typeof value === "string" && byId.has(value)) {
      container.append(recordLink(value));
      return;
    }
    if (typeof value === "string" && manuscriptsById[value]) {
      container.append(manuscriptLink(value));
      return;
    }
    if (typeof value === "string" && (key.endsWith("path") || key === "source_path") && value.includes("/")) {
      const link = createElement("a", "path-link", value);
      link.href = repositoryUrl(value);
      link.target = "_blank";
      link.rel = "noopener";
      container.append(link);
      return;
    }
    container.append(document.createTextNode(formatValue(value)));
  }

  function sidebarChip(value, action, displayText = formatValue(value), className = "value-chip") {
    const button = createElement("button", `${className} filter-action`, displayText);
    button.type = "button";
    const actionLabel = action === "tag" || action === "keyword"
      ? `Show records with ${action} ${displayText}`
      : `Show records matching ${displayText}`;
    button.title = actionLabel;
    button.setAttribute("aria-label", actionLabel);
    button.addEventListener("click", () => {
      returnToResults();
      resetFilterState();
      if (action === "mode") {
        state.modes.add(value);
      } else if (action === "tag" || action === "keyword") {
        state.catalogFacet = { kind: action, value, label: displayText };
      } else {
        elements.search.value = `"${displayText}"`;
      }
      syncCheckboxes();
      render(true);
      requestAnimationFrame(() => {
        window.scrollTo({ top: 0, behavior: "auto" });
        elements.search.focus();
      });
    });
    return button;
  }

  function definitionList(entries, className = "definition-list") {
    const meaningful = entries.filter(([, value]) => isMeaningful(value));
    if (!meaningful.length) return null;
    const list = createElement("dl", className);
    meaningful.forEach(([name, value, action]) => {
      list.append(createElement("dt", "", name));
      const definition = document.createElement("dd");
      if (Array.isArray(value)) {
        const chips = createElement("div", "value-chips");
        value.forEach((item) => {
          if (action) {
            chips.append(sidebarChip(item, action));
          } else {
            const chip = createElement("span", "value-chip");
            appendValue(chip, item);
            chips.append(chip);
          }
        });
        definition.append(chips);
      } else {
        appendValue(definition, value);
      }
      list.append(definition);
    });
    return list;
  }

  function recordSection(title, intro = "") {
    const section = createElement("section", "record-section");
    section.append(createElement("h3", "", title));
    if (intro) section.append(createElement("p", "section-intro", intro));
    return section;
  }

  function appendTextBlock(container, heading, text) {
    if (!isMeaningful(text)) return;
    const block = createElement("div", "text-block");
    block.append(createElement("h4", "", heading), createElement("p", "", text));
    container.append(block);
  }

  function appendTextList(container, heading, values) {
    if (!isMeaningful(values)) return;
    const block = createElement("div", "text-block");
    block.append(createElement("h4", "", heading));
    const list = createElement("ul", "plain-list");
    values.forEach((value) => list.append(createElement("li", "", value)));
    block.append(list);
    container.append(block);
  }

  function appendReferenceGroup(container, heading, ids) {
    const available = (ids || []).filter(Boolean);
    if (!available.length) return;
    const group = createElement("div", "reference-group");
    group.append(createElement("h4", "", heading));
    const links = createElement("div", "reference-chips");
    available.forEach((id) => links.append(recordLink(id, "record-chip")));
    group.append(links);
    container.append(group);
  }

  function rangeLabel(minimum, maximum, unit = "") {
    if (minimum == null || maximum == null) return null;
    const range = minimum === maximum ? minimum : `${minimum}–${maximum}`;
    return unit ? `${range} ${unit}` : String(range);
  }

  function linkedAssetIds(record, includeCast = false) {
    const assetIds = new Set(record.asset_ids || []);
    if (record.record_type === "asset") assetIds.add(record.id);
    (reverseLinksById[record.id] || []).forEach((sourceId) => {
      if (byId.get(sourceId)?.record_type === "asset") assetIds.add(sourceId);
    });
    if (record.record_type === "adventure") {
      const support = record.adventure?.publication_support || {};
      ["map_asset_ids", "handout_asset_ids", "art_asset_ids", "audio_asset_ids"].forEach((key) => {
        (support[key] || []).forEach((id) => assetIds.add(id));
      });
      if (includeCast) {
        const links = record.adventure?.content_links || {};
        [...(links.npc_ids || []), ...(links.creature_ids || [])].forEach((participantId) => {
          const participant = detailsById[participantId];
          (participant?.asset_ids || []).forEach((id) => assetIds.add(id));
        });
      }
    }
    return [...assetIds].filter((id) => detailsById[id]);
  }

  function assetCard(assetId) {
    const asset = detailsById[assetId];
    const file = assetFilesById[assetId] || asset?.file;
    if (!asset || !file) return null;
    const card = createElement("figure", "asset-card");
    const mediaUrl = repositoryUrl(file.path);
    if (String(file.media_type || "").startsWith("image/")) {
      const frame = createElement("a", "asset-frame");
      frame.href = mediaUrl;
      frame.target = "_blank";
      frame.rel = "noopener";
      const image = document.createElement("img");
      image.src = mediaUrl;
      image.alt = asset.title;
      image.loading = "lazy";
      image.addEventListener("error", () => {
        frame.classList.add("asset-missing");
        image.remove();
        frame.append(createElement("span", "", "Image unavailable"));
      });
      frame.append(image);
      card.append(frame);
    }
    const caption = createElement("figcaption", "asset-caption");
    caption.append(recordLink(assetId, "asset-record-link"));
    const original = createElement("a", "asset-original-link", "Open original");
    original.href = mediaUrl;
    original.target = "_blank";
    original.rel = "noopener";
    caption.append(original);
    card.append(caption);
    return card;
  }

  function appendAssetGallery(container, record, includeCast = false) {
    const assetIds = linkedAssetIds(record, includeCast);
    if (!assetIds.length) return;
    const section = recordSection(includeCast && record.record_type === "adventure" ? "Assets and Cast Tokens" : "Assets");
    const gallery = createElement("div", "asset-gallery");
    assetIds.forEach((assetId) => {
      const card = assetCard(assetId);
      if (card) gallery.append(card);
    });
    if (!gallery.childElementCount) return;
    if (gallery.childElementCount > 6) {
      const disclosure = createElement("details", "asset-disclosure");
      disclosure.append(createElement("summary", "", `Show ${gallery.childElementCount} linked assets`), gallery);
      section.append(disclosure);
    } else {
      section.append(gallery);
    }
    container.append(section);
  }

  function renderAdventure(record) {
    const adventure = record.adventure || {};
    const identity = adventure.identity || {};
    const profile = adventure.play_profile || {};
    const quick = adventure.dm_quick_reference || {};
    const links = adventure.content_links || {};

    const quickSection = recordSection("DM Quick Reference");
    appendTextBlock(quickSection, "Premise", identity.premise);
    appendTextBlock(quickSection, "Hook", quick.hook);
    appendTextBlock(quickSection, "Primary objective", quick.primary_objective);
    appendTextBlock(quickSection, "Stakes", quick.stakes);
    appendTextBlock(quickSection, "Starting state", quick.starting_state);
    appendTextList(quickSection, "Prerequisites", quick.prerequisites);
    appendTextList(quickSection, "Preparation", quick.preparation);
    appendTextList(quickSection, "Rewards", quick.rewards);
    appendTextList(quickSection, "Rules references", quick.rules_references);
    if (quickSection.childElementCount > 1) elements.detailMain.append(quickSection);

    const worldSection = recordSection("Cast and World Links");
    appendReferenceGroup(worldSection, "NPCs", links.npc_ids);
    appendReferenceGroup(worldSection, "Creatures", links.creature_ids);
    appendReferenceGroup(worldSection, "Factions", links.faction_ids);
    appendReferenceGroup(worldSection, "Deities and patrons", links.deity_ids);
    appendReferenceGroup(worldSection, "Items", links.item_ids);
    appendReferenceGroup(worldSection, "Encounters", links.encounter_ids);
    appendReferenceGroup(worldSection, "Events", links.event_ids);
    appendReferenceGroup(worldSection, "Concepts", links.concept_ids);
    if (worldSection.childElementCount > 1) elements.detailMain.append(worldSection);

    const structure = adventure.structure || {};
    const scenes = structure.scenes || [];
    if (scenes.length || (structure.acts || []).length) {
      const section = recordSection("Adventure Structure", `${(structure.acts || []).length} acts · ${scenes.length} scenes`);
      const sceneById = new Map(scenes.map((scene) => [scene.scene_id, scene]));
      const orderedSceneIds = [];
      (structure.acts || []).forEach((act) => {
        const actBlock = createElement("div", "act-block");
        actBlock.append(createElement("h4", "", act.title));
        if (act.summary) actBlock.append(createElement("p", "act-summary", act.summary));
        (act.scene_ids || []).forEach((id) => {
          if (!orderedSceneIds.includes(id)) orderedSceneIds.push(id);
        });
        section.append(actBlock);
      });
      scenes.forEach((scene) => {
        if (!orderedSceneIds.includes(scene.scene_id)) orderedSceneIds.push(scene.scene_id);
      });
      orderedSceneIds.forEach((sceneId, index) => {
        const scene = sceneById.get(sceneId);
        if (!scene) return;
        const disclosure = createElement("details", "scene-card");
        const summary = createElement("summary", "scene-summary");
        summary.append(
          createElement("span", "scene-number", String(index + 1).padStart(2, "0")),
          createElement("span", "scene-title", scene.title),
          createElement("span", "scene-type", label(scene.scene_type)),
        );
        const body = createElement("div", "scene-body");
        appendTextBlock(body, "Objective", scene.objective);
        appendReferenceGroup(body, "Locations", scene.location_ids);
        appendReferenceGroup(body, "Participants", scene.participant_ids);
        appendReferenceGroup(body, "Encounters", scene.encounter_ids);
        const sceneMeta = definitionList([
          ["Optional", scene.optional],
          ["Prerequisite scenes", scene.prerequisite_scene_ids],
          ["Revelations", scene.revelation_ids],
          ["Outcomes", scene.outcome_ids],
          ["Manuscript anchor", scene.manuscript_anchor],
        ], "definition-list compact");
        if (sceneMeta) body.append(sceneMeta);
        disclosure.append(summary, body);
        section.append(disclosure);
      });
      elements.detailMain.append(section);
    }

    const continuity = adventure.continuity || {};
    const continuitySection = recordSection("Continuity");
    appendReferenceGroup(continuitySection, "Reusable facts", continuity.reusable_fact_ids);
    appendReferenceGroup(continuitySection, "Resulting events", continuity.resulting_event_ids);
    appendTextList(continuitySection, "Temporary state", continuity.temporary_state_notes);
    appendTextList(continuitySection, "Canon impact", continuity.canon_impact_notes);
    if (continuitySection.childElementCount > 1) elements.detailMain.append(continuitySection);

    appendAssetGallery(elements.detailMain, record, true);

    const atGlance = definitionList([
      ["Adventure kind", identity.adventure_kind],
      ["Development stage", identity.development_stage],
      ["Playable level", rangeLabel(profile.level_min, profile.level_max)],
      ["Party size", rangeLabel(profile.party_size_min, profile.party_size_max)],
      ["Estimated duration", rangeLabel(profile.estimated_hours_min, profile.estimated_hours_max, "hours")],
      ["Expected sessions", rangeLabel(profile.expected_sessions_min, profile.expected_sessions_max)],
      ["Play modes", profile.play_modes, "mode"],
      ["Content warnings", identity.content_warnings, "search"],
    ]);
    if (atGlance) elements.detailSidebar.append(sidebarPanel("Adventure at a Glance", atGlance));
  }

  function renderNpc(record) {
    appendAssetGallery(elements.detailMain, record);
    const identity = record.identity || {};
    const identitySection = recordSection("Identity and Role");
    const identityList = definitionList([
      ["Pronouns", identity.pronouns],
      ["Ancestry or species", identity.ancestry_or_species],
      ["Species record", identity.species_id],
      ["Occupation", identity.occupation],
      ["Narrative roles", identity.narrative_roles],
      ["Distinguishing features", identity.distinguishing_features],
    ]);
    if (identityList) identitySection.append(identityList);
    if (identitySection.childElementCount > 1) elements.detailMain.append(identitySection);

    const continuity = record.continuity || {};
    const continuitySection = recordSection("Continuity and Relationships");
    const continuityList = definitionList([
      ["Current status", continuity.current_status],
      ["Home", continuity.home_location_id],
      ["Current location", continuity.current_location_id],
      ["Chronology", continuity.chronology_notes],
    ]);
    if (continuityList) continuitySection.append(continuityList);
    appendReferenceGroup(continuitySection, "Factions", continuity.faction_ids);
    appendReferenceGroup(continuitySection, "Relationships", continuity.relationship_ids);
    appendReferenceGroup(continuitySection, "Events", continuity.event_ids);
    if (continuitySection.childElementCount > 1) elements.detailMain.append(continuitySection);

    const presentation = record.presentation || {};
    const roleplaySection = recordSection("Roleplaying Notes");
    appendTextBlock(roleplaySection, "Personality", presentation.personality);
    appendTextList(roleplaySection, "Motivations", presentation.motivations);
    appendTextBlock(roleplaySection, "Voice", presentation.voice_notes);
    appendTextBlock(roleplaySection, "Appearance", presentation.appearance);
    if (roleplaySection.childElementCount > 1) elements.detailMain.append(roleplaySection);

    const knowledge = record.knowledge || {};
    const knowledgeSection = recordSection("Knowledge");
    appendTextList(knowledgeSection, "Public facts", knowledge.public_facts);
    appendTextList(knowledgeSection, "GM-only facts", knowledge.gm_only_facts);
    appendTextList(knowledgeSection, "Secrets", knowledge.secrets);
    if (knowledgeSection.childElementCount > 1) elements.detailMain.append(knowledgeSection);


    // 2-TIER DATA STRATEGY: DYNAMIC CAMPAIGN & ADVENTURE ROLES SECTION
    const npcAdventures = [];
    Object.values(detailsById).forEach(rec => {
      if (rec.record_type === "adventure") {
        const links = rec.adventure?.content_links || {};
        const isLinked = (links.npc_ids || []).includes(record.id) || (links.participant_ids || []).includes(record.id);
        const matchingScenes = (rec.adventure?.structure?.scenes || []).filter(sc => (sc.participant_ids || []).includes(record.id));
        if (isLinked || matchingScenes.length) {
          npcAdventures.push({
            adventure: rec,
            scenes: matchingScenes
          });
        }
      }
    });

    if (npcAdventures.length) {
      const advSection = recordSection("Campaign & Adventure Appearances", "Specific scenario roles, scene objectives, and episodic status across authored adventures.");
      const advContainer = createElement("div", "npc-adventure-roles-container");
      
      npcAdventures.forEach(({ adventure, scenes }) => {
        const card = createElement("div", "npc-adventure-card");
        const header = createElement("div", "npc-adv-card-header");
        
        const titleLink = recordLink(adventure.id, "npc-adv-title");
        const profile = adventure.adventure?.play_profile || {};
        const identity = adventure.adventure?.identity || {};
        const metaChips = createElement("div", "npc-adv-meta");
        if (identity.adventure_kind) metaChips.append(createElement("span", "adv-meta-badge", label(identity.adventure_kind)));
        if (profile.level_min != null) metaChips.append(createElement("span", "adv-meta-badge", `Level ${rangeLabel(profile.level_min, profile.level_max)}`));
        
        header.append(titleLink, metaChips);
        card.append(header);

        if (identity.premise) {
          card.append(createElement("p", "npc-adv-premise", identity.premise));
        }

        if (scenes.length) {
          const sceneList = createElement("div", "npc-adv-scenes");
          sceneList.append(createElement("h5", "", `Featured in ${scenes.length} Scene${scenes.length > 1 ? 's' : ''}:`));
          scenes.forEach(sc => {
            const scBlock = createElement("div", "npc-scene-item");
            const storedTitle = String(sc.title || sc.name || "").trim();
            const objective = String(sc.objective || "").trim();
            const titleIsGeneric = !storedTitle || /^(?:Structure Beat \d+|Encounter Scene|Untitled Scene)$/i.test(storedTitle);
            const displayTitle = titleIsGeneric && objective
              ? `${storedTitle || "Scene"} — ${objective}`
              : storedTitle || objective || "Untitled Scene";
            scBlock.append(createElement("strong", "scene-name", displayTitle));
            if (sc.objective) {
              scBlock.append(createElement("span", "scene-objective", `Objective: ${sc.objective}`));
            }
            sceneList.append(scBlock);
          });
          card.append(sceneList);
        }

        advContainer.append(card);
      });

      advSection.append(advContainer);
      elements.detailMain.append(advSection);
    }

    appendAppearances(record);


    const mechanics = record.mechanics || {};
    const mechanicList = definitionList([
      ["System", mechanics.system],
      ["Dossier status", mechanics.dossier_status],
      ["Actor notes", mechanics.actor_notes],
      ["Stat blocks", mechanics.stat_block_ids],
    ]);
    if (mechanicList) elements.detailSidebar.append(sidebarPanel("Gameplay", mechanicList));
  }

  function locationAncestry(record) {
    const ancestry = [];
    const visited = new Set([record.id]);
    let current = record.geography?.parent_location_id;
    while (current && !visited.has(current)) {
      visited.add(current);
      ancestry.unshift(current);
      current = detailsById[current]?.geography?.parent_location_id;
    }
    return ancestry;
  }

  function renderLocation(record) {
    appendAssetGallery(elements.detailMain, record);
    const geography = record.geography || {};
    const geographySection = recordSection("Geography");
    appendReferenceGroup(geographySection, "Location ancestry", locationAncestry(record));
    appendReferenceGroup(geographySection, "Parent", geography.parent_location_id ? [geography.parent_location_id] : []);
    appendReferenceGroup(geographySection, "Child locations", geography.child_location_ids);
    appendReferenceGroup(geographySection, "Contained locations", geography.contained_location_ids);
    appendReferenceGroup(geographySection, "Connected locations", geography.connected_location_ids);
    appendTextBlock(geographySection, "Access", geography.access_notes);
    appendTextBlock(geographySection, "Spatial notes", geography.spatial_notes);
    if (geographySection.childElementCount > 1) elements.detailMain.append(geographySection);

    const population = record.population || {};
    const populationSection = recordSection("Population and Presence");
    appendReferenceGroup(populationSection, "Residents", population.resident_ids);
    appendReferenceGroup(populationSection, "Creatures", population.creature_ids);
    appendReferenceGroup(populationSection, "Factions", population.faction_ids);
    if (populationSection.childElementCount > 1) elements.detailMain.append(populationSection);

    const story = record.story_links || {};
    const storySection = recordSection("Stories and Adventures");
    appendReferenceGroup(storySection, "Adventures", story.adventure_ids);
    appendReferenceGroup(storySection, "Stories", story.story_ids);
    appendReferenceGroup(storySection, "Encounters", story.encounter_ids);
    appendReferenceGroup(storySection, "Events", story.event_ids);
    appendReferenceGroup(storySection, "Concepts", story.concept_ids);
    if (storySection.childElementCount > 1) elements.detailMain.append(storySection);

    appendAppearances(record);

    const condition = record.current_condition || {};
    const conditionSection = recordSection("Current Condition");
    appendTextBlock(conditionSection, "Summary", condition.summary);
    appendReferenceGroup(conditionSection, "Effective from event", condition.effective_from_event_id ? [condition.effective_from_event_id] : []);
    if (conditionSection.childElementCount > 1) elements.detailMain.append(conditionSection);

    const atGlance = definitionList([
      ["Location kind", geography.location_kind],
      ["Biomes", (geography.biomes || []).map((biome) => biome.name)],
      ["Parent", geography.parent_location_id],
    ]);
    if (atGlance) elements.detailSidebar.append(sidebarPanel("Location at a Glance", atGlance));
  }

  function renderCreature(record) {
    appendAssetGallery(elements.detailMain, record);
    const identity = record.identity || {};
    const identitySection = recordSection("Classification");
    const identityList = definitionList([
      ["Creature kind", identity.creature_kind],
      ["Parent creature", identity.parent_creature_id],
      ["Classification", identity.classification],
      ["Sapience", identity.sapience_notes],
      ["Distinguishing features", identity.distinguishing_features],
    ]);
    if (identityList) identitySection.append(identityList);
    if (identitySection.childElementCount > 1) elements.detailMain.append(identitySection);

    const ecology = record.ecology || {};
    const ecologySection = recordSection("Ecology and Behavior");
    appendReferenceGroup(ecologySection, "Habitats", ecology.habitat_location_ids);
    appendTextList(ecologySection, "Biome tags", ecology.biome_tags);
    appendTextBlock(ecologySection, "Diet", ecology.diet);
    appendTextBlock(ecologySection, "Behavior", ecology.behavior);
    appendTextBlock(ecologySection, "Society", ecology.society);
    appendTextBlock(ecologySection, "Corruption", ecology.corruption_notes);
    appendReferenceGroup(ecologySection, "Harvested materials", ecology.harvested_material_item_ids);
    if (ecologySection.childElementCount > 1) elements.detailMain.append(ecologySection);

    const mechanics = record.mechanics || {};
    const mechanicsSection = recordSection("Gameplay");
    const mechanicList = definitionList([
      ["System", mechanics.system],
      ["Dossier status", mechanics.dossier_status],
      ["Stat-block references", mechanics.stat_block_references],
      ["Tactical roles", mechanics.tactical_roles],
      ["Abilities", mechanics.abilities],
      ["Weaknesses", mechanics.weaknesses],
    ]);
    if (mechanicList) mechanicsSection.append(mechanicList);
    if (mechanicsSection.childElementCount > 1) elements.detailMain.append(mechanicsSection);
    appendAppearances(record);
  }

  function renderDeity(record) {
    appendAssetGallery(elements.detailMain, record);
    const deity = record.deity || {};
    if (deity.direct_play_presence === "never" || deity.direct_play_presence === "indirect-only") {
      const callout = createElement("aside", "presence-callout");
      callout.append(
        createElement("strong", "", "Non-actor divine presence"),
        createElement("p", "", deity.interaction_notes || "This being is represented through influence and consequences rather than as a scene actor."),
      );
      elements.detailMain.append(callout);
    }
    const section = recordSection("Divine Identity");
    const list = definitionList([
      ["Kind", deity.deity_kind],
      ["Epithets", deity.epithets],
      ["Domains", deity.domains],
      ["Symbols", deity.symbols],
      ["Tenets", deity.tenets],
      ["Direct play presence", deity.direct_play_presence],
    ]);
    if (list) section.append(list);
    appendReferenceGroup(section, "Associated factions", deity.associated_faction_ids);
    appendReferenceGroup(section, "Associated locations", deity.associated_location_ids);
    appendReferenceGroup(section, "Associated concepts", deity.associated_concept_ids);
    appendTextBlock(section, "How this presence interacts with play", deity.interaction_notes);
    elements.detailMain.append(section);
    appendAppearances(record);
  }

  function renderAsset(record) {
    appendAssetGallery(elements.detailMain, record);
    const file = record.file || {};
    const section = recordSection("File Information");
    const list = definitionList([
      ["Media type", file.media_type],
      ["Dimensions", file.width && file.height ? `${file.width} × ${file.height}` : null],
      ["File size", file.byte_size == null ? null : `${(file.byte_size / 1048576).toFixed(2)} MB`],
      ["Duration", file.duration_seconds == null ? null : `${file.duration_seconds} seconds`],
      ["Repository path", file.path],
      ["SHA-256", file.sha256],
    ]);
    if (list) section.append(list);
    const original = createElement("a", "button inline-action", "Open original asset");
    original.href = repositoryUrl(file.path);
    original.target = "_blank";
    original.rel = "noopener";
    section.append(original);
    elements.detailMain.append(section);

    const usage = record.usage || {};
    const usageSection = recordSection("Usage and Restrictions");
    appendReferenceGroup(usageSection, "Subjects", usage.subject_ids);
    appendTextList(usageSection, "Allowed transformations", usage.allowed_transformations);
    appendTextList(usageSection, "Publication restrictions", usage.publication_restrictions);
    appendReferenceGroup(usageSection, "Derivative assets", usage.derivative_asset_ids);
    if (usageSection.childElementCount > 1) elements.detailMain.append(usageSection);
  }

  function renderGeneric(record) {
    const baseKeys = new Set([
      "schema_version", "id", "record_type", "title", "aliases", "status", "visibility", "summary",
      "collection_ids", "area_ids", "location_ids", "keywords", "tags", "canon_dependencies", "related_ids",
      "source_manuscripts", "asset_ids", "conflict_ids", "source_references", "claims", "provenance",
      "publication", "notes",
    ]);
    Object.entries(record).forEach(([key, value]) => {
      if (baseKeys.has(key) || !isMeaningful(value)) return;
      const section = recordSection(label(key));
      renderTechnicalNode(section, value, key, 0, false);
      elements.detailMain.append(section);
    });
    appendAssetGallery(elements.detailMain, record);
    appendAppearances(record);
  }

  function appendAppearances(record) {
    const reverse = (reverseLinksById[record.id] || []).filter((id) => byId.has(id) && byId.get(id).record_type !== "asset");
    if (!reverse.length) return;
    const section = recordSection("Referenced By", "Records that link to this record through maintained stable IDs.");
    const byType = new Map();
    reverse.forEach((id) => {
      const type = byId.get(id).record_type;
      if (!byType.has(type)) byType.set(type, []);
      byType.get(type).push(id);
    });
    [...byType.keys()].sort().forEach((type) => appendReferenceGroup(section, label(type), byType.get(type)));
    elements.detailMain.append(section);
  }

  function sidebarPanel(title, content) {
    const panel = createElement("section", "sidebar-panel");
    panel.append(createElement("h3", "", title), content);
    return panel;
  }

  function renderCommonSidebar(record) {
    const common = definitionList([
      ["Record type", record.record_type],
      ["Editorial status", record.status],
      ["Visibility", record.visibility],
      ["Aliases", record.aliases, "search"],
      ["Collections", record.collection_ids, "search"],
    ]);
    if (common) elements.detailSidebar.prepend(sidebarPanel("Catalog Record", common));

    if (isMeaningful(record.tags)) {
      const tags = createElement("div", "sidebar-chips");
      record.tags.forEach((tag) => tags.append(sidebarChip(tag, "tag", label(tag), "facet")));
      elements.detailSidebar.append(sidebarPanel("Tags", tags));
    }
    if (isMeaningful(record.keywords)) {
      const list = createElement("ul", "sidebar-list");
      record.keywords.forEach((keyword) => {
        const item = document.createElement("li");
        item.append(sidebarChip(keyword, "keyword", keyword, "keyword-action"));
        list.append(item);
      });
      elements.detailSidebar.append(sidebarPanel("Keywords", list));
    }
  }

  function renderCommonRelationships(record) {
    const section = recordSection("Catalog Connections");
    appendReferenceGroup(section, "Areas", record.area_ids);
    appendReferenceGroup(section, "Primary locations", record.location_ids);
    appendReferenceGroup(section, "Related records", record.related_ids);
    appendReferenceGroup(section, "Canon dependencies", record.canon_dependencies);
    if (isMeaningful(record.source_manuscripts)) {
      const sources = createElement("div", "reference-group");
      sources.append(createElement("h4", "", "Source manuscripts"));
      const list = createElement("ul", "manuscript-link-list");
      record.source_manuscripts.forEach((id) => {
        const item = document.createElement("li");
        item.append(manuscriptLink(id));
        list.append(item);
      });
      sources.append(list);
      section.append(sources);
    }
    if (section.childElementCount > 1) elements.detailMain.append(section);
  }

  function renderTechnicalNode(container, value, key = "", depth = 0, includeEmpty = true) {
    if (Array.isArray(value)) {
      if (!value.length) {
        if (includeEmpty) container.append(createElement("p", "technical-empty", "None"));
        return;
      }
      if (value.every((item) => item === null || typeof item !== "object")) {
        const list = createElement("ul", "technical-list");
        value.forEach((item) => {
          const listItem = document.createElement("li");
          if (key === "source_manuscripts" && typeof item === "string") {
            listItem.append(manuscriptLink(item));
          } else if ((key === "tags" || key === "keywords") && typeof item === "string") {
            const action = key === "tags" ? "tag" : "keyword";
            listItem.append(sidebarChip(item, action, formatValue(item), "technical-action"));
          } else {
            appendValue(listItem, item, key);
          }
          list.append(listItem);
        });
        container.append(list);
        return;
      }
      const collection = createElement("div", "technical-collection");
      value.forEach((item, index) => {
        const itemBlock = createElement("div", "technical-item");
        itemBlock.append(createElement("span", "technical-index", `${label(key || "item")} ${index + 1}`));
        renderTechnicalNode(itemBlock, item, key, depth + 1, includeEmpty);
        collection.append(itemBlock);
      });
      container.append(collection);
      return;
    }
    if (value && typeof value === "object") {
      const group = createElement("div", depth ? "technical-group nested" : "technical-group");
      Object.entries(value).forEach(([childKey, childValue]) => {
        if (!includeEmpty && !isMeaningful(childValue)) return;
        if (childValue && typeof childValue === "object") {
          const disclosure = createElement("details", "technical-disclosure");
          if (depth < 1) disclosure.open = true;
          disclosure.append(createElement("summary", "", label(childKey)));
          const nested = createElement("div", "technical-nested");
          renderTechnicalNode(nested, childValue, childKey, depth + 1, includeEmpty);
          disclosure.append(nested);
          group.append(disclosure);
        } else {
          const row = createElement("div", "technical-row");
          row.append(createElement("span", "technical-key", label(childKey)));
          const renderedValue = createElement("span", "technical-value");
          appendValue(renderedValue, childValue, childKey);
          row.append(renderedValue);
          group.append(row);
        }
      });
      container.append(group);
      return;
    }
    appendValue(container, value, key);
  }

  function renderCompleteData(record) {
    const disclosure = createElement("details", "complete-data");
    disclosure.append(createElement("summary", "", "All catalog fields"));
    const intro = createElement("p", "section-intro", "Complete structured data from the generated read-only snapshot, including empty and technical fields.");
    const content = createElement("div", "complete-data-content");
    renderTechnicalNode(content, record);
    disclosure.append(intro, content);
    elements.detailMain.append(disclosure);
  }

  function setDetailHeader(record, indexRecord) {
    elements.detailBadges.replaceChildren(
      createElement("span", "badge", label(record.record_type)),
      createElement("span", "badge status", label(record.status)),
      createElement("span", "badge visibility", label(record.visibility)),
    );
    elements.detailTitle.textContent = record.title;
    elements.detailId.textContent = record.id;
    elements.detailSummary.textContent = record.summary;
    elements.detailYaml.href = yamlUrl(indexRecord);
    elements.detailYaml.setAttribute("aria-label", `Open YAML for ${record.title}`);
    const matchIndex = state.currentMatches.indexOf(record.id);
    elements.detailPosition.textContent = matchIndex >= 0
      ? `Result ${(matchIndex + 1).toLocaleString()} of ${state.currentMatches.length.toLocaleString()}`
      : "Opened by catalog link";
  }


  function formatRelType(type) {
    if (!type) return "Connection";
    return type.split("-").map(w => w.charAt(0).toUpperCase() + w.slice(1)).join(" ");
  }

  function findSharedAdventures(subjectIds = [], objectIds = []) {
    const allIds = new Set([...(subjectIds || []), ...(objectIds || [])]);
    const shared = [];
    Object.values(detailsById).forEach(rec => {
      if (rec.record_type === "adventure") {
        const links = rec.adventure?.content_links || {};
        const participants = new Set([...(links.npc_ids || []), ...(links.creature_ids || []), ...(links.faction_ids || [])]);
        const matchCount = [...allIds].filter(id => participants.has(id)).length;
        if (matchCount >= 2 || (allIds.size === 1 && matchCount === 1)) {
          shared.push(rec.id);
        }
      }
    });
    return shared;
  }

  function findSharedLocations(subjectIds = [], objectIds = []) {
    const allIds = [...(subjectIds || []), ...(objectIds || [])];
    const locCounts = new Map();
    allIds.forEach(id => {
      const rec = detailsById[id];
      if (!rec) return;
      const locs = new Set([
        ...(rec.location_ids || []),
        rec.continuity?.home_location_id,
        rec.continuity?.current_location_id,
        rec.identity?.headquarters_location_id
      ].filter(Boolean));
      locs.forEach(loc => {
        locCounts.set(loc, (locCounts.get(loc) || 0) + 1);
      });
    });
    return [...locCounts.entries()].filter(([, count]) => count >= 2).map(([loc]) => loc);
  }

  function findFactionMembers(factionId) {
    const members = [];
    Object.values(detailsById).forEach(rec => {
      if (rec.record_type === "npc" || rec.record_type === "npc-hireling") {
        const facs = rec.continuity?.faction_ids || [];
        if (facs.includes(factionId)) {
          members.push(rec.id);
        }
      }
    });
    return members;
  }

  function participantNodeCard(entityId, roleLabel) {
    const node = createElement("div", "participant-node-card");
    const targetRecord = detailsById[entityId] || byId.get(entityId);
    if (!targetRecord) {
      node.append(recordLink(entityId));
      return node;
    }
    
    // Look up primary token asset
    const assetIds = linkedAssetIds(targetRecord);
    if (assetIds.length && (detailsById[assetIds[0]]?.file?.path || assetFilesById[assetIds[0]]?.path)) {
      const assetPath = detailsById[assetIds[0]]?.file?.path || assetFilesById[assetIds[0]]?.path;
      const tokenFrame = createElement("div", "node-avatar-frame");
      const tokenImg = document.createElement("img");
      tokenImg.src = repositoryUrl(assetPath);
      tokenImg.className = "node-avatar-token";
      tokenImg.alt = targetRecord.title;
      tokenFrame.append(tokenImg);
      node.append(tokenFrame);
    } else {
      const placeholder = createElement("div", "node-avatar-placeholder", (targetRecord.record_type || "ENT").toUpperCase().slice(0, 3));
      node.append(placeholder);
    }
    
    const content = createElement("div", "node-content");
    content.append(createElement("span", "node-role-label", roleLabel));
    content.append(recordLink(entityId, "node-title-link"));
    
    if (targetRecord.identity?.occupation) {
      content.append(createElement("span", "node-subtitle", targetRecord.identity.occupation));
    } else if (targetRecord.identity?.classification) {
      content.append(createElement("span", "node-subtitle", targetRecord.identity.classification));
    } else if (targetRecord.record_type) {
      content.append(createElement("span", "node-subtitle", label(targetRecord.record_type)));
    }
    
    if (targetRecord.summary) {
      content.append(createElement("p", "node-summary-snippet", targetRecord.summary));
    }
    
    node.append(content);
    return node;
  }

  function renderRelationship(record) {
    // 1. Participant Cards Wireframe Section
    const wireframeSection = recordSection("Lineage & Relational Connection");
    const wireframeContainer = createElement("div", "relationship-wireframe");
    
    // Render Subject Nodes
    const subjectsContainer = createElement("div", "rel-nodes-column subject-column");
    (record.subject_ids || []).forEach(subId => {
      subjectsContainer.append(participantNodeCard(subId, "Subject (Origin)"));
    });
    
    // Render Central Bridge
    const bridge = createElement("div", "rel-connection-bridge");
    const relBadge = createElement("span", "rel-badge", formatRelType(record.relationship_type));
    const arrowIcon = createElement("span", "rel-arrow", record.reciprocal ? "⟷" : "⟶");
    const epistemicBadge = createElement("span", "rel-status-badge", record.epistemic_status || "objective");
    bridge.append(arrowIcon, relBadge, epistemicBadge);
    
    // Render Object Nodes
    const objectsContainer = createElement("div", "rel-nodes-column object-column");
    (record.object_ids || []).forEach(objId => {
      objectsContainer.append(participantNodeCard(objId, "Object (Target)"));
    });
    
    wireframeContainer.append(subjectsContainer, bridge, objectsContainer);
    wireframeSection.append(wireframeContainer);
    elements.detailMain.append(wireframeSection);

    // 2. Narrative Details & GM Insights Section
    const narrativeSection = recordSection("Narrative Context & DM Insights");
    if (record.summary) {
      appendTextBlock(narrativeSection, "Premise", record.summary);
    }
    if (record.details) {
      const callout = createElement("div", "narrative-callout");
      callout.append(createElement("strong", "", "Relationship Dynamics & DM Notes:"), createElement("p", "", record.details));
      narrativeSection.append(callout);
    }
    if (narrativeSection.childElementCount > 1) elements.detailMain.append(narrativeSection);

    // 3. Shared Adventures & Intersections
    const sharedAdventures = findSharedAdventures(record.subject_ids, record.object_ids);
    if (sharedAdventures.length) {
      const advSection = recordSection("Shared Adventure Intersections", "Adventures and campaign chapters featuring these connected entities.");
      const list = createElement("div", "reference-chips");
      sharedAdventures.forEach(advId => list.append(recordLink(advId, "record-chip adventure-chip")));
      advSection.append(list);
      elements.detailMain.append(advSection);
    }

    // 4. Shared Locations
    const sharedLocs = findSharedLocations(record.subject_ids, record.object_ids);
    if (sharedLocs.length) {
      const locSection = recordSection("Shared Geographic Anchors");
      const list = createElement("div", "reference-chips");
      sharedLocs.forEach(locId => list.append(recordLink(locId, "record-chip location-chip")));
      locSection.append(list);
      elements.detailMain.append(locSection);
    }

    // 5. Compact Technical Provenance Drawer
    const technicalDrawer = createElement("details", "technical-inspector-disclosure");
    technicalDrawer.append(createElement("summary", "", "Under-the-Hood Technical Metadata & Provenance (Graph Edge)"));
    const techBody = createElement("div", "technical-inspector-body");
    const techList = definitionList([
      ["Relationship Type", record.relationship_type],
      ["Subject IDs", record.subject_ids],
      ["Object IDs", record.object_ids],
      ["Reciprocal", record.reciprocal ? `Yes (${record.reciprocal_type || "same"})` : "No"],
      ["Epistemic Status", record.epistemic_status],
      ["Start Event", record.start_event_id],
      ["End Event", record.end_event_id],
      ["Point of View", record.point_of_view_id],
    ]);
    if (techList) techBody.append(techList);
    technicalDrawer.append(techBody);
    elements.detailMain.append(technicalDrawer);
    
    appendAppearances(record);
  }

  function renderFaction(record) {
    appendAssetGallery(elements.detailMain, record);
    
    const identity = record.identity || {};
    const factionSection = recordSection("Faction Identity & Command Structure");
    const defs = definitionList([
      ["Faction Kind", identity.faction_kind],
      ["Headquarters", identity.headquarters_location_id],
      ["Public Stance", identity.public_stance],
    ]);
    if (defs) factionSection.append(defs);
    appendTextBlock(factionSection, "Doctrine & Tenets", identity.doctrine_or_tenets);
    appendTextBlock(factionSection, "Internal Structure", identity.internal_structure_notes);
    if (factionSection.childElementCount > 1) elements.detailMain.append(factionSection);
    
    const memberIds = findFactionMembers(record.id);
    if (memberIds.length) {
      const rosterSection = recordSection("Known Members & Command Roster", `Key figures, officers, and agents operating under ${record.title}.`);
      const rosterGrid = createElement("div", "faction-roster-grid");
      memberIds.forEach(npcId => {
        rosterGrid.append(participantNodeCard(npcId, "Active Member"));
      });
      rosterSection.append(rosterGrid);
      elements.detailMain.append(rosterSection);
    }
    
    const diplomacy = record.diplomacy || {};
    if (diplomacy.allied_faction_ids?.length || diplomacy.opposed_faction_ids?.length || diplomacy.diplomacy_notes) {
      const dipSection = recordSection("Alliances & Conflicts");
      appendReferenceGroup(dipSection, "Allied Factions", diplomacy.allied_faction_ids);
      appendReferenceGroup(dipSection, "Opposed & Enemy Factions", diplomacy.opposed_faction_ids);
      appendTextBlock(dipSection, "Diplomatic Notes", diplomacy.diplomacy_notes);
      if (dipSection.childElementCount > 1) elements.detailMain.append(dipSection);
    }
    
    const ops = record.operations || {};
    if (ops.signature_equipment_item_ids?.length || ops.adventure_ids?.length) {
      const opsSection = recordSection("Operations & Signature Relics");
      appendReferenceGroup(opsSection, "Signature Equipment & Relics", ops.signature_equipment_item_ids);
      appendReferenceGroup(opsSection, "Featured Adventures", ops.adventure_ids);
      if (opsSection.childElementCount > 1) elements.detailMain.append(opsSection);
    }
    
    appendAppearances(record);
  }

  function renderItem(record) {
    appendAssetGallery(elements.detailMain, record);
    
    const properties = record.item_properties || {};
    const itemSection = recordSection("Item Details & Magic Properties");
    const defs = definitionList([
      ["Item Kind", properties.item_kind],
      ["Rarity", properties.rarity],
      ["Attunement Required", properties.attunement_required ? "Yes" : (properties.attunement_required === false ? "No" : null)],
      ["Charges / Uses", properties.charges_or_uses],
      ["Associated Location", properties.associated_location_id],
    ]);
    if (defs) itemSection.append(defs);
    appendTextBlock(itemSection, "Physical Description", properties.physical_description);
    appendTextBlock(itemSection, "Mechanics & Rules", properties.mechanics_notes);
    appendTextBlock(itemSection, "Lore & Provenance", properties.lore_notes);
    if (itemSection.childElementCount > 1) elements.detailMain.append(itemSection);
    
    appendAppearances(record);
  }

  function renderConcept(record) {
    appendAssetGallery(elements.detailMain, record);
    const concept = record.concept || {};
    const section = recordSection("Occult & Conceptual Framework");
    const defs = definitionList([
      ["Concept Kind", concept.concept_kind],
      ["Associated Factions", concept.associated_faction_ids],
      ["Associated Locations", concept.associated_location_ids],
    ]);
    if (defs) section.append(defs);
    appendTextBlock(section, "Theoretical Basis", concept.theoretical_basis);
    appendTextBlock(section, "Manifestation in Reality", concept.manifestation_notes);
    appendTextBlock(section, "GM Gameplay & Hazard Rules", concept.gameplay_rules);
    if (section.childElementCount > 1) elements.detailMain.append(section);
    appendAppearances(record);
  }

  function renderEvent(record) {
    appendAssetGallery(elements.detailMain, record);
    const event = record.event || {};
    const section = recordSection("Historical & Continuity Event");
    const defs = definitionList([
      ["Event Kind", event.event_kind],
      ["Era / Chronology", event.era],
      ["Primary Location", event.location_id],
      ["Key Participants", event.participant_ids],
    ]);
    if (defs) section.append(defs);
    appendTextBlock(section, "Historical Summary", event.historical_summary);
    appendTextBlock(section, "Cataclysmic / Regional Consequences", event.consequences_notes);
    if (section.childElementCount > 1) elements.detailMain.append(section);
    appendAppearances(record);
  }

  function renderStory(record) {
    appendAssetGallery(elements.detailMain, record);
    const story = record.story || {};
    const section = recordSection("Narrative Thread & Canon Story");
    const defs = definitionList([
      ["Story Kind", story.story_kind],
      ["Central Locations", story.location_ids],
      ["Key Figures", story.participant_ids],
    ]);
    if (defs) section.append(defs);
    appendTextBlock(section, "Narrative Arc", story.narrative_arc);
    appendTextBlock(section, "Themes & Motifs", story.themes);
    if (section.childElementCount > 1) elements.detailMain.append(section);
    appendAppearances(record);
  }


  function renderMap(record) {
    appendAssetGallery(elements.detailMain, record);
    const mapData = record.map_data || {};

    if (mapData.backstory || mapData.synopsis) {
      const description = recordSection("Map Description and Information");
      appendTextBlock(description, "Backstory", mapData.backstory);
      appendTextBlock(description, "Source notes", record.notes);
      if (mapData.synopsis) {
        const synopsis = createElement("details", "map-synopsis");
        synopsis.append(
          createElement("summary", "", "Complete map synopsis"),
          createElement("pre", "map-wireframe-box", mapData.synopsis),
        );
        description.append(synopsis);
      }
      elements.detailMain.append(description);
    }
    
    // 1. Interactive Wireframe Display
    if (mapData.wireframe_ascii) {
      const wireSection = recordSection("Master Regional Planar Wireframe", "Ascii cartographic layout of the fractured realm and transit corridors.");
      const wireBox = createElement("pre", "map-wireframe-box", mapData.wireframe_ascii);
      wireSection.append(wireBox);
      elements.detailMain.append(wireSection);
    }

    if (mapData.cartographic_notes) {
      const notesSection = recordSection("Cartographic Overview & Planar Physics");
      appendTextBlock(notesSection, "Transit & Veil Mechanics", mapData.cartographic_notes);
      elements.detailMain.append(notesSection);
    }

    // 2. Area cards with stable Catalog links
    if (mapData.areas?.length) {
      const areasSection = recordSection("Areas & Location Index", "Maintained geographic groupings and the locations associated with each one.");
      const grid = createElement("div", "map-areas-grid");
      
      mapData.areas.forEach(area => {
        const card = createElement("div", "map-area-card");
        const header = createElement("div", "map-area-header");
        header.append(
          createElement("span", "map-area-num", area.display_number == null ? "Area" : `Area ${area.display_number}`),
          createElement("h4", "map-area-name", area.name),
          createElement("span", "map-area-zone", area.zone)
        );
        card.append(header);
        
        if (area.atmosphere) {
          card.append(createElement("p", "map-area-atmosphere", area.atmosphere));
        }

        if (area.location_ids?.length) {
          const locsBlock = createElement("div", "map-area-locations");
          locsBlock.append(createElement("h5", "", `Locations in Area (${area.location_ids.length}):`));
          const chips = createElement("div", "reference-chips");
          area.location_ids.forEach(locId => {
            chips.append(recordLink(locId, "record-chip location-chip"));
          });
          locsBlock.append(chips);
          card.append(locsBlock);
        }

        grid.append(card);
      });
      areasSection.append(grid);
      elements.detailMain.append(areasSection);
    }

    // 3. Transit Corridors
    if (mapData.transit_nexus_ids?.length) {
      const transitSection = recordSection("Transit Corridors", "Maintained routes and nexus points represented by this map.");
      const chips = createElement("div", "reference-chips");
      mapData.transit_nexus_ids.forEach(locId => {
        chips.append(recordLink(locId, "record-chip location-chip"));
      });
      transitSection.append(chips);
      elements.detailMain.append(transitSection);
    }

    appendAppearances(record);
  }

  function renderRecordDetail(id) {
    const indexRecord = byId.get(id);
    const record = detailsById[id];
    if (!indexRecord || !record) return false;
    elements.detailMain.replaceChildren();
    elements.detailSidebar.replaceChildren();
    setDetailHeader(record, indexRecord);

    const renderers = {
      adventure: renderAdventure,
      npc: renderNpc,
      "npc-hireling": renderNpc,
      location: renderLocation,
      creature: renderCreature,
      deity: renderDeity,
      asset: renderAsset,
      relationship: renderRelationship,
      faction: renderFaction,
      item: renderItem,
      concept: renderConcept,
      event: renderEvent,
      story: renderStory,
      map: renderMap,
    };
    (renderers[record.record_type] || renderGeneric)(record);
    renderCommonRelationships(record);
    renderCommonSidebar(record);
    renderCompleteData(record);
    requestAnimationFrame(() => elements.detailTitle.focus({ preventScroll: true }));
    return true;
  }

  function resolveManuscriptUrl(rawUrl, manuscript) {
    const value = String(rawUrl || "").trim();
    if (!value || value.startsWith("#") || /^(https?:|mailto:)/i.test(value)) return value;
    try {
      const virtualBase = new URL(manuscript.path, "https://catalog.invalid/");
      const virtualTarget = new URL(value, virtualBase);
      const targetPath = decodeURIComponent(virtualTarget.pathname.replace(/^\//, ""));
      const manuscriptId = manuscriptPathToId.get(targetPath);
      if (manuscriptId) return manuscriptHash(manuscriptId);
      return new URL(value, repositoryUrl(manuscript.path)).href;
    } catch (_error) {
      return value;
    }
  }

  function manuscriptContentsPanel(headings) {
    if (!headings.length) return null;
    const headingOnes = headings.filter((heading) => heading.level === 1);
    const visibleHeadings = headings.length > 100 ? headingOnes.slice(0, 100) : headings;
    const list = createElement("ol", "manuscript-toc");
    visibleHeadings.forEach((heading) => {
      const item = document.createElement("li");
      item.className = `toc-level-${heading.level}`;
      const button = createElement("button", "toc-link", heading.text);
      button.type = "button";
      button.addEventListener("click", () => {
        document.getElementById(heading.id)?.scrollIntoView({ behavior: "smooth", block: "start" });
      });
      item.append(button);
      list.append(item);
    });
    if (visibleHeadings.length < headings.length) {
      list.append(createElement("li", "toc-note", `Showing ${visibleHeadings.length} major headings from ${headings.length} total.`));
    }
    return sidebarPanel("Contents", list);
  }

  function recordLinkCollection(ids, className = "manuscript-subject-list") {
    const list = createElement("div", className);
    (ids || []).filter((id) => byId.has(id)).forEach((id) => list.append(recordLink(id, "record-chip")));
    return list;
  }

  function renderManuscriptSidebar(manuscript, headings) {
    elements.manuscriptSidebar.replaceChildren();
    const contents = manuscriptContentsPanel(headings);
    if (contents) elements.manuscriptSidebar.append(contents);

    const frontMatter = manuscript.frontMatter || {};
    const information = definitionList([
      ["Editorial status", manuscript.status],
      ["Visibility", manuscript.visibility],
      ["Manuscript role", manuscript.manuscriptRole],
      ["Source mode", manuscript.sourceMode],
      ["Collections", frontMatter.collection_ids, "search"],
    ]);
    if (information) elements.manuscriptSidebar.append(sidebarPanel("Document Information", information));

    const usedBy = manuscriptReverseLinksById[manuscript.id] || [];
    if (usedBy.length) {
      const disclosure = createElement("details", "sidebar-disclosure");
      disclosure.append(
        createElement("summary", "", `${usedBy.length.toLocaleString()} catalog records`),
        recordLinkCollection(usedBy),
      );
      elements.manuscriptSidebar.append(sidebarPanel("Used By", disclosure));
    }

    const subjects = (frontMatter.subject_ids || []).filter((id) => byId.has(id));
    if (subjects.length) {
      const disclosure = createElement("details", "sidebar-disclosure");
      disclosure.append(
        createElement("summary", "", `${subjects.length.toLocaleString()} subjects`),
        recordLinkCollection(subjects),
      );
      elements.manuscriptSidebar.append(sidebarPanel("Document Subjects", disclosure));
    }
  }

  function renderManuscript(id) {
    const manuscript = manuscriptsById[id];
    if (!manuscript) return false;
    elements.manuscriptBadges.replaceChildren(
      createElement("span", "badge", "Manuscript"),
      createElement("span", "badge status", label(manuscript.status)),
      createElement("span", "badge visibility", label(manuscript.visibility)),
    );
    elements.manuscriptTitle.textContent = manuscript.title;
    elements.manuscriptId.textContent = manuscript.id;
    elements.manuscriptRaw.href = repositoryUrl(manuscript.path);
    elements.manuscriptRaw.setAttribute("aria-label", `Open raw Markdown for ${manuscript.title}`);
    elements.manuscriptContent.replaceChildren();

    const renderer = window.SeveredValleysMarkdown;
    let headings = [];
    if (renderer?.render) {
      const rendered = renderer.render(manuscript.body, {
        resolveUrl: (url) => resolveManuscriptUrl(url, manuscript),
      });
      headings = rendered.headings;
      elements.manuscriptContent.append(rendered.fragment);
    } else {
      elements.manuscriptContent.append(createElement("pre", "", manuscript.body));
    }
    renderManuscriptSidebar(manuscript, headings);
    requestAnimationFrame(() => elements.manuscriptTitle.focus({ preventScroll: true }));
    return true;
  }

  function recordIdFromHash() {
    const hash = window.location.hash.replace(/^#/, "");
    return new URLSearchParams(hash).get("record");
  }

  function manuscriptIdFromHash() {
    const hash = window.location.hash.replace(/^#/, "");
    return new URLSearchParams(hash).get("manuscript");
  }

  function openRecord(id) {
    if (!byId.has(id)) return;
    if (!state.activeRecordId) state.resultsScrollY = window.scrollY;
    window.location.hash = recordHash(id).slice(1);
  }

  function showDetail(id) {
    if (!state.activeRecordId && !state.activeManuscriptId && !elements.searchWorkspace.hidden) {
      state.resultsScrollY = window.scrollY;
    }
    if (!renderRecordDetail(id)) {
      closeDetail(true);
      return;
    }
    state.activeRecordId = id;
    state.activeManuscriptId = null;
    elements.searchPanel.hidden = true;
    elements.searchWorkspace.hidden = true;
    elements.manuscriptView.hidden = true;
    elements.detailView.hidden = false;
    window.scrollTo({ top: 0, behavior: "auto" });
  }

  function showManuscript(id) {
    if (state.activeRecordId) state.manuscriptOriginRecordId = state.activeRecordId;
    if (!state.activeRecordId && !state.activeManuscriptId && !elements.searchWorkspace.hidden) {
      state.resultsScrollY = window.scrollY;
    }
    if (!renderManuscript(id)) {
      closeDetail(true);
      return;
    }
    state.activeRecordId = null;
    state.activeManuscriptId = id;
    elements.searchPanel.hidden = true;
    elements.searchWorkspace.hidden = true;
    elements.detailView.hidden = true;
    elements.manuscriptView.hidden = false;
    window.scrollTo({ top: 0, behavior: "auto" });
  }

  function closeDetail(replaceHash = false) {
    const wasOpen = Boolean(state.activeRecordId || state.activeManuscriptId);
    state.activeRecordId = null;
    state.activeManuscriptId = null;
    elements.detailView.hidden = true;
    elements.manuscriptView.hidden = true;
    elements.searchPanel.hidden = false;
    elements.searchWorkspace.hidden = false;
    if (replaceHash && window.location.hash) {
      history.replaceState(null, "", `${window.location.pathname}${window.location.search}`);
    }
    if (wasOpen) requestAnimationFrame(() => window.scrollTo({ top: state.resultsScrollY, behavior: "auto" }));
  }

  function route() {
    const manuscriptId = manuscriptIdFromHash();
    const recordId = recordIdFromHash();
    if (manuscriptId && manuscriptsById[manuscriptId]) showManuscript(manuscriptId);
    else if (recordId && byId.has(recordId)) showDetail(recordId);
    else closeDetail(Boolean(manuscriptId || recordId));
  }

  function returnFromManuscript() {
    if (state.manuscriptOriginRecordId && byId.has(state.manuscriptOriginRecordId)) {
      window.location.hash = recordHash(state.manuscriptOriginRecordId).slice(1);
    } else {
      returnToResults();
    }
  }

  function returnToResults() {
    state.manuscriptOriginRecordId = null;
    history.replaceState(null, "", `${window.location.pathname}${window.location.search}`);
    closeDetail(false);
  }

  async function copyText(text, message, feedback = elements.copyFeedback) {
    try {
      if (navigator.clipboard?.writeText) {
        await navigator.clipboard.writeText(text);
      } else {
        const helper = document.createElement("textarea");
        helper.value = text;
        helper.setAttribute("readonly", "");
        helper.style.position = "fixed";
        helper.style.opacity = "0";
        document.body.append(helper);
        helper.select();
        document.execCommand("copy");
        helper.remove();
      }
      feedback.textContent = message;
    } catch (_error) {
      feedback.textContent = "Copy was blocked; select the text manually.";
    }
    window.clearTimeout(state.copyTimer);
    state.copyTimer = window.setTimeout(() => {
      feedback.textContent = "";
    }, 2500);
  }

  initializeFilters();
  if (elements.renderedTokenCount) {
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
  }
  elements.detailBack.addEventListener("click", returnToResults);
  elements.manuscriptBack.addEventListener("click", returnFromManuscript);
  elements.copyId.addEventListener("click", () => {
    if (state.activeRecordId) copyText(state.activeRecordId, "Record ID copied.");
  });
  elements.copyLink.addEventListener("click", () => copyText(window.location.href, "Record link copied."));
  elements.copyManuscriptLink.addEventListener("click", () => {
    copyText(window.location.href, "Document link copied.", elements.manuscriptCopyFeedback);
  });
  window.addEventListener("hashchange", route);
  document.addEventListener("keydown", (event) => {
    const target = event.target;
    const editing = target instanceof HTMLInputElement || target instanceof HTMLSelectElement || target instanceof HTMLTextAreaElement;
    if (event.key === "/" && !editing && !state.activeRecordId && !state.activeManuscriptId) {
      event.preventDefault();
      elements.search.focus();
    }
    if (event.key === "Escape" && state.activeRecordId) {
      returnToResults();
      return;
    }
    if (event.key === "Escape" && state.activeManuscriptId) {
      returnFromManuscript();
      return;
    }
    if (event.key === "Escape" && target === elements.search && elements.search.value) {
      elements.search.value = "";
      render(true);
    }
  });

  render(true);
  route();
})();
