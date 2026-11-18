#!/usr/bin/env python3
"""
Rebuild canon-index.yaml and location-index.yaml directly from catalog records.
"""

import sys
import yaml
from pathlib import Path
from datetime import date
from validate_catalog import expected_adventure_facets

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "catalog"
INDEXES = ROOT / "indexes"

def load_yaml(path: Path):
    with open(path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)

def clean_unique_list(items):
    if not isinstance(items, list):
        return []
    seen = set()
    out = []
    for item in items:
        if item is not None and item not in seen:
            seen.add(item)
            out.append(item)
    return out

def main():
    print("Rebuilding canon-index.yaml and location-index.yaml...")
    
    # 1. Gather all catalog records
    records_by_id = {}
    record_paths_by_id = {}
    
    for yf in sorted(CATALOG.rglob("*.yaml")):
        if yf.name.startswith("."):
            continue
        data = load_yaml(yf)
        if isinstance(data, dict) and "id" in data:
            rid = data["id"]
            records_by_id[rid] = data
            record_paths_by_id[rid] = yf.relative_to(ROOT).as_posix()

    print(f"Total catalog records found: {len(records_by_id)}")

    # 2. Build canon-index entries
    canon_entries = []
    for rid, rec in sorted(records_by_id.items(), key=lambda x: (x[1].get("record_type", ""), x[0])):
        aliases = clean_unique_list(rec.get("aliases", []))
        keywords = clean_unique_list(rec.get("keywords", []))
        tags = clean_unique_list(rec.get("tags", []))
        collection_ids = clean_unique_list(rec.get("collection_ids", []))
        location_ids = clean_unique_list(rec.get("location_ids", []))
        area_ids = clean_unique_list(rec.get("area_ids", []))

        # Ensure title in keywords if desired or keep clean
        entry = {
            "id": rid,
            "path": record_paths_by_id[rid],
            "record_type": rec["record_type"],
            "title": rec["title"],
            "aliases": aliases,
            "status": rec["status"],
            "collection_ids": collection_ids,
            "location_ids": location_ids,
            "area_ids": area_ids,
            "keywords": keywords,
            "tags": tags,
            "summary": rec.get("summary", ""),
            "adventure_facets": expected_adventure_facets(rec),
        }
        canon_entries.append(entry)

    canon_index_data = {
        "schema_version": 2,
        "repository": "Severed_Valleys_Lore_Catalog",
        "repository_role": "authoritative Severed Valleys world-information library",
        "world_id": "severed-valleys",
        "primary_collection_id": "severed-valleys",
        "product_id": "None",
        "intended_games": ["None"],
        "game": "None",
        "runtime_target": "None",
        "publication_target": "None",
        "handoff_target": "None",
        "consumer_relationship": "None",
        "last_updated": date.today().isoformat(),
        "mandatory_context": [],
        "records": canon_entries
    }

    canon_index_file = INDEXES / "canon-index.yaml"
    with open(canon_index_file, "w", encoding="utf-8") as f:
        yaml.dump(canon_index_data, f, sort_keys=False, allow_unicode=True, default_flow_style=False)
    print(f"Wrote {len(canon_entries)} entries to {canon_index_file}")

    # 3. Build location-index entries
    locations_by_id = {rid: rec for rid, rec in records_by_id.items() if rec.get("record_type") == "location"}
    
    # Compute ancestor locations
    def get_ancestors(loc_id):
        ancestors = []
        visited = set()
        curr_id = loc_id
        while curr_id and curr_id in locations_by_id:
            parent_id = locations_by_id[curr_id].get("geography", {}).get("parent_location_id")
            if not parent_id or parent_id in visited or parent_id not in locations_by_id:
                break
            ancestors.append(parent_id)
            visited.add(parent_id)
            curr_id = parent_id
        # Reverse so it starts from world/root down to parent
        return list(reversed(ancestors))

    location_entries = []
    for lid, loc in sorted(locations_by_id.items()):
        geo = loc.get("geography", {})
        parent_id = geo.get("parent_location_id")
        ancestors = get_ancestors(lid)
        
        entry = {
            "id": lid,
            "path": record_paths_by_id[lid],
            "title": loc["title"],
            "aliases": clean_unique_list(loc.get("aliases", [])),
            "status": loc["status"],
            "location_kind": geo.get("location_kind", "location"),
            "parent_location_id": parent_id,
            "area_ids": clean_unique_list(loc.get("area_ids", [])),
            "ancestor_location_ids": ancestors,
            "child_location_ids": clean_unique_list(geo.get("child_location_ids", [])),
            "contained_location_ids": clean_unique_list(geo.get("contained_location_ids", [])),
            "connected_location_ids": clean_unique_list(geo.get("connected_location_ids", [])),
            "keywords": clean_unique_list(loc.get("keywords", [])),
            "tags": clean_unique_list(loc.get("tags", [])),
            "summary": loc.get("summary", "")
        }
        location_entries.append(entry)

    location_index_data = {
        "schema_version": 2,
        "last_updated": date.today().isoformat(),
        "locations": location_entries
    }

    location_index_file = INDEXES / "location-index.yaml"
    with open(location_index_file, "w", encoding="utf-8") as f:
        yaml.dump(location_index_data, f, sort_keys=False, allow_unicode=True, default_flow_style=False)
    print(f"Wrote {len(location_entries)} location entries to {location_index_file}")

if __name__ == "__main__":
    main()
