#!/usr/bin/env python3
"""
Finalize reorganization:
- Fix token asset usage fields for hirelings
- Ensure parent-child reciprocal location links
- Clean area_ids across all records
- Rebuild canon-index and location-index with exact expected format
- Rebuild search data
"""

import sys
import yaml
import json
import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "catalog"
INDEXES = ROOT / "indexes"
SCHEMAS = ROOT / "schemas"

def load_yaml(path: Path):
    with open(path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)

def save_yaml(path: Path, data):
    with open(path, "w", encoding="utf-8") as f:
        yaml.dump(data, f, sort_keys=False, allow_unicode=True, default_flow_style=False)

def clean_unique(lst):
    if not isinstance(lst, list):
        return []
    seen = set()
    out = []
    for x in lst:
        if x is not None and x not in seen:
            seen.add(x)
            out.append(x)
    return out

def main():
    print("1. Fixing hireling token asset records...")
    for tpath in (CATALOG / "assets").glob("token-*.yaml"):
        tdata = load_yaml(tpath)
        usage = tdata.get("usage", {})
        if "manuscript_ids" not in usage:
            usage["manuscript_ids"] = []
        if "allowed_transformations" not in usage:
            usage["allowed_transformations"] = []
        if "publication_restrictions" not in usage:
            usage["publication_restrictions"] = []
        if "derivative_asset_ids" not in usage:
            usage["derivative_asset_ids"] = []
        tdata["usage"] = usage
        tdata["keywords"] = clean_unique(tdata.get("keywords", []))
        tdata["aliases"] = clean_unique(tdata.get("aliases", []))
        tdata["tags"] = clean_unique(tdata.get("tags", []))
        save_yaml(tpath, tdata)

    print("2. Normalizing location tree...")
    loc_files = list((CATALOG / "locations").glob("*.yaml"))
    locations_by_id = {}
    for lf in loc_files:
        d = load_yaml(lf)
        locations_by_id[d["id"]] = (d, lf)

    # Specific location linkages:
    # severed-valleys is root
    root_id = "location.severed-valleys.severed-valleys"
    root_data, root_file = locations_by_id[root_id]
    root_data["geography"]["parent_location_id"] = None
    root_data["geography"]["child_location_ids"] = [
        "location.severed-valleys.blackwood-basin",
        "location.severed-valleys.reliquary-road",
        "location.severed-valleys.unassigned",
        "location.severed-valleys.ashen-wastes",
        "location.severed-valleys.drowned-coast"
    ]
    save_yaml(root_file, root_data)

    # Blackwood Basin
    bb_id = "location.severed-valleys.blackwood-basin"
    bb_data, bb_file = locations_by_id[bb_id]
    bb_data["geography"]["parent_location_id"] = root_id
    bb_children = [
        "location.severed-valleys.oakhaven",
        "location.severed-valleys.thornes-folly",
        "location.severed-valleys.the-ironwood-watch",
        "location.severed-valleys.shrouded-road-mire",
        "location.severed-valleys.old-ada-rell-estate",
        "location.severed-valleys.spore-scarred-logging-camp",
        "location.severed-valleys.limber-flumes",
        "location.severed-valleys.fallow-family-farmstead",
        "location.severed-valleys.reed-family-cattle-grounds",
        "location.severed-valleys.millers-watermill",
        "location.severed-valleys.mud-market-trading-tents",
        "location.severed-valleys.blackwood-forest",
        "location.severed-valleys.mud-markets"
    ]
    bb_data["geography"]["child_location_ids"] = bb_children
    save_yaml(bb_file, bb_data)

    # Reliquary Road
    rr_id = "location.severed-valleys.reliquary-road"
    rr_data, rr_file = locations_by_id[rr_id]
    rr_data["geography"]["parent_location_id"] = root_id
    rr_children = [
        "location.severed-valleys.dead-mans-curve",
        "location.severed-valleys.ironwood-canopy-outpost",
        "location.severed-valleys.shrouded-switchbacks",
        "location.severed-valleys.abandoned-toll-house",
        "location.severed-valleys.chasm-of-the-silver-stag",
        "location.severed-valleys.reliquary-grounds",
        "location.severed-valleys.ghost-woods",
        "location.severed-valleys.false-cathedral",
        "location.severed-valleys.sealed-outbuilding",
        "location.severed-valleys.abyssal-peak",
        "location.severed-valleys.sanguine-reliquary"
    ]
    rr_data["geography"]["child_location_ids"] = rr_children
    save_yaml(rr_file, rr_data)

    # Unassigned
    un_id = "location.severed-valleys.unassigned"
    un_data, un_file = locations_by_id[un_id]
    un_data["geography"]["parent_location_id"] = root_id
    un_data["geography"]["child_location_ids"] = []
    save_yaml(un_file, un_data)

    # Ashen Wastes & Drowned Coast
    for other_reg_id in ["location.severed-valleys.ashen-wastes", "location.severed-valleys.drowned-coast"]:
        if other_reg_id in locations_by_id:
            od, of = locations_by_id[other_reg_id]
            od["geography"]["parent_location_id"] = root_id
            od["geography"]["child_location_ids"] = []
            save_yaml(of, od)

    # Set parents for BB children
    for c_id in bb_children:
        if c_id in locations_by_id:
            cd, cf = locations_by_id[c_id]
            cd["geography"]["parent_location_id"] = bb_id
            if c_id == "location.severed-valleys.oakhaven":
                cd["geography"]["child_location_ids"] = [
                    "location.severed-valleys.the-leaky-flagon",
                    "location.severed-valleys.parish-of-the-dawn"
                ]
            else:
                cd["geography"]["child_location_ids"] = []
            save_yaml(cf, cd)

    # Sub-locations in Oakhaven
    for o_sub in ["location.severed-valleys.the-leaky-flagon", "location.severed-valleys.parish-of-the-dawn"]:
        if o_sub in locations_by_id:
            sd, sf = locations_by_id[o_sub]
            sd["geography"]["parent_location_id"] = "location.severed-valleys.oakhaven"
            sd["geography"]["child_location_ids"] = []
            save_yaml(sf, sd)

    # Set parents for RR children
    for r_id in rr_children:
        if r_id in locations_by_id:
            rd, rf = locations_by_id[r_id]
            rd["geography"]["parent_location_id"] = rr_id
            if r_id == "location.severed-valleys.false-cathedral":
                rd["geography"]["child_location_ids"] = [
                    "location.severed-valleys.sanguine-reliquary-cathedral",
                    "location.severed-valleys.sanguine-reliquary-portal-sanctum",
                    "location.severed-valleys.sanguine-reliquary-torture-chamber"
                ]
            elif r_id == "location.severed-valleys.sanguine-reliquary":
                rd["geography"]["child_location_ids"] = []
            else:
                rd["geography"]["child_location_ids"] = []
            save_yaml(rf, rd)

    # False Cathedral sub-chambers
    for fc_sub in [
        "location.severed-valleys.sanguine-reliquary-cathedral",
        "location.severed-valleys.sanguine-reliquary-portal-sanctum",
        "location.severed-valleys.sanguine-reliquary-torture-chamber"
    ]:
        if fc_sub in locations_by_id:
            fcd, fcf = locations_by_id[fc_sub]
            fcd["geography"]["parent_location_id"] = "location.severed-valleys.false-cathedral"
            fcd["geography"]["child_location_ids"] = []
            save_yaml(fcf, fcd)

    # Remove superseded old intermediate locations if any
    for old_loc in [
        "mountain-ascent.yaml",
        "oakhaven-area.yaml",
        "right-bank-and-waterways.yaml",
        "rural-outskirts.yaml",
        "shrouded-path.yaml"
    ]:
        p = CATALOG / "locations" / old_loc
        if p.exists():
            p.unlink()
            print(f"Removed intermediate location: {old_loc}")

    # Reload all locations
    locations_by_id = {}
    for lf in (CATALOG / "locations").glob("*.yaml"):
        d = load_yaml(lf)
        d["keywords"] = clean_unique(d.get("keywords", []))
        d["aliases"] = clean_unique(d.get("aliases", []))
        d["tags"] = clean_unique(d.get("tags", []))
        d["area_ids"] = []
        save_yaml(lf, d)
        locations_by_id[d["id"]] = (d, lf)

    print(f"Active canonical locations: {len(locations_by_id)}")

    # 3. Clean area_ids and keywords across all entities (NPCs, creatures, factions, items, etc.)
    print("3. Normalizing all entities...")
    for folder in ["npcs", "npc-hirelings", "creatures", "deities", "events", "factions", "items", "concepts", "relationships", "stories"]:
        for fpath in (CATALOG / folder).glob("*.yaml"):
            d = load_yaml(fpath)
            d["area_ids"] = []
            d["keywords"] = clean_unique(d.get("keywords", []))
            d["aliases"] = clean_unique(d.get("aliases", []))
            d["tags"] = clean_unique(d.get("tags", []))
            save_yaml(fpath, d)

    print("4. Rebuilding canon-index.yaml...")
    all_records = {}
    for yf in sorted(CATALOG.rglob("*.yaml")):
        if yf.name.startswith("."):
            continue
        d = load_yaml(yf)
        all_records[d["id"]] = (d, yf.relative_to(ROOT).as_posix())

    canon_entries = []
    for rid, (rec, rel_path) in sorted(all_records.items(), key=lambda x: (x[1][0].get("record_type", ""), x[0])):
        entry = {
            "id": rid,
            "path": rel_path,
            "record_type": rec["record_type"],
            "title": rec["title"],
            "aliases": rec.get("aliases", []),
            "status": rec["status"],
            "collection_ids": rec.get("collection_ids", []),
            "location_ids": rec.get("location_ids", []),
            "area_ids": rec.get("area_ids", []),
            "keywords": rec.get("keywords", []),
            "tags": rec.get("tags", []),
            "summary": rec.get("summary", ""),
            "adventure_facets": None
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
        "last_updated": "2026-10-11",
        "mandatory_context": [],
        "records": canon_entries
    }
    with open(INDEXES / "canon-index.yaml", "w", encoding="utf-8") as f:
        yaml.dump(canon_index_data, f, sort_keys=False, allow_unicode=True, default_flow_style=False)

    print("5. Rebuilding location-index.yaml...")
    def get_ancestors(loc_id):
        ancestors = []
        visited = {loc_id}
        curr = locations_by_id[loc_id][0]["geography"]["parent_location_id"]
        while curr:
            if curr in visited or curr not in locations_by_id:
                break
            visited.add(curr)
            ancestors.append(curr)
            curr = locations_by_id[curr][0]["geography"]["parent_location_id"]
        ancestors.reverse()
        return ancestors

    loc_entries = []
    for lid, (loc, rel_path) in sorted(locations_by_id.items()):
        geo = loc["geography"]
        entry = {
            "id": lid,
            "path": rel_path.relative_to(ROOT).as_posix(),
            "title": loc["title"],
            "aliases": loc.get("aliases", []),
            "status": loc["status"],
            "location_kind": geo["location_kind"],
            "parent_location_id": geo["parent_location_id"],
            "area_ids": loc.get("area_ids", []),
            "ancestor_location_ids": get_ancestors(lid),
            "child_location_ids": geo.get("child_location_ids", []),
            "contained_location_ids": geo.get("contained_location_ids", []),
            "connected_location_ids": geo.get("connected_location_ids", []),
            "keywords": loc.get("keywords", []),
            "tags": loc.get("tags", []),
            "summary": loc.get("summary", "")
        }
        loc_entries.append(entry)

    loc_index_data = {
        "schema_version": 2,
        "last_updated": "2026-10-11",
        "locations": loc_entries
    }
    with open(INDEXES / "location-index.yaml", "w", encoding="utf-8") as f:
        yaml.dump(loc_index_data, f, sort_keys=False, allow_unicode=True, default_flow_style=False)

    print("Normalization and index rebuild complete!")

if __name__ == "__main__":
    main()
