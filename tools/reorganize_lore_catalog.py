#!/usr/bin/env python3
"""
Complete catalog reorganization script.
"""

import os
import re
import sys
import yaml
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "catalog"
MANUSCRIPTS = ROOT / "manuscripts"
INDEXES = ROOT / "indexes"
SCOURGE_DEST = Path("C:/Scourge")
IDEA_DEST = Path("C:/Work/SV_Idea_Factory/public")

# Helper to load/dump yaml safely with clean formatting
def load_yaml(p):
    with open(p, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)

def save_yaml(p, data):
    with open(p, "w", encoding="utf-8") as f:
        yaml.dump(data, f, sort_keys=False, allow_unicode=True, default_flow_style=False)

def main():
    print("=== Step 1: Archive Scourge ===")
    SCOURGE_DEST.mkdir(parents=True, exist_ok=True)
    (SCOURGE_DEST / "adventures").mkdir(parents=True, exist_ok=True)
    (SCOURGE_DEST / "manuscripts").mkdir(parents=True, exist_ok=True)
    (SCOURGE_DEST / "assets").mkdir(parents=True, exist_ok=True)

    # Convert Scourge adventures to markdown in C:\Scourge\adventures\
    for sy in list((CATALOG / "adventures").glob("*scourge*.yaml")):
        data = load_yaml(sy)
        lines = [
            f"# {data.get('title', sy.stem)}",
            "",
            f"**ID:** `{data.get('id', '')}`  ",
            f"**Status:** `{data.get('status', 'draft')}`  ",
            f"**Summary:** {data.get('summary', '')}",
            "",
            "---",
            ""
        ]
        dm = data.get("dm_quick_reference", {})
        if dm:
            lines.append("## DM Quick Reference")
            for k, v in dm.items():
                if isinstance(v, list):
                    lines.append(f"### {k.replace('_', ' ').title()}")
                    for item in v:
                        lines.append(f"* {item}")
                else:
                    lines.append(f"* **{k.replace('_', ' ').title()}:** {v}")
            lines.append("")

        struct = data.get("structure", {})
        if struct and "acts" in struct:
            lines.append("## Acts & Scenes")
            for act in struct.get("acts", []):
                lines.append(f"### {act.get('title', 'Act')}")
                lines.append(f"{act.get('summary', '')}")
                lines.append("")

        target_md = SCOURGE_DEST / "adventures" / f"{sy.stem}.md"
        with open(target_md, "w", encoding="utf-8") as f:
            f.write("\n".join(lines))
        sy.unlink()
        print(f"Archived Scourge adventure: {sy.name}")

    # Move Scourge manuscripts
    for sm in list((MANUSCRIPTS / "sources" / "adventures").glob("*scourge*.md")):
        shutil.copy2(sm, SCOURGE_DEST / "manuscripts" / sm.name)
        sm.unlink()
        print(f"Moved Scourge manuscript: {sm.name}")
    for sm in list((MANUSCRIPTS / "sources" / "adventures").glob("*horror*.md")):
        shutil.copy2(sm, SCOURGE_DEST / "manuscripts" / sm.name)
        sm.unlink()
        print(f"Moved Horror manuscript: {sm.name}")

    for sa in list((CATALOG / "assets").glob("*scourge*.yaml")):
        sa.unlink()
        print(f"Removed Scourge asset record: {sa.name}")

    print("=== Step 2: Bundle Adventure Ideas into Markdown Sets for SV_Idea_Factory ===")
    IDEA_DEST.mkdir(parents=True, exist_ok=True)
    
    # We will gather adventures by category
    categories = {
        "arcade": ("Arcade Adventures Collection", "100 Arcade & Game-Inspired One-Shots", "arcade_adventures_100.md"),
        "dfa": ("Department of Forbidden Archaeology Adventures", "92 DFA Ruins, Relics & Vault Expeditions", "dfa_forbidden_archaeology_adventures.md"),
        "oakhaven": ("Oakhaven Frontier Adventures", "22 Autumn & Frontier Scenarios around Oakhaven", "oakhaven_frontier_adventures.md"),
        "traditional": ("Traditional D&D Adventures", "10 Classic D&D 5e Dungeon & Wilds Scenarios", "traditional_dnd_adventures.md")
    }

    adv_files = sorted(list((CATALOG / "adventures").glob("*.yaml")))
    grouped = {"arcade": [], "dfa": [], "oakhaven": [], "traditional": []}
    
    for af in adv_files:
        prefix = af.name.split("-")[0].lower()
        if prefix in grouped:
            grouped[prefix].append(af)
        else:
            grouped["traditional"].append(af)

    for cat_key, (cat_title, cat_subtitle, cat_filename) in categories.items():
        files = grouped[cat_key]
        if not files:
            continue
        
        md_doc = [
            f"# {cat_title}",
            "",
            f"{cat_subtitle}. Sourced directly from the Severed Valleys adventure brainstorm archives, formatted for immediate use and copying into the Agromancy Pre-Writing Checklist.",
            "",
            "---",
            ""
        ]
        
        for idx, af in enumerate(files, 1):
            adv_data = load_yaml(af)
            title = adv_data.get("title", f"Idea {idx}")
            summary = adv_data.get("summary", "")
            dm = adv_data.get("dm_quick_reference", {})
            hook = dm.get("hook", "")
            stakes = dm.get("stakes", "")
            rewards = dm.get("rewards", [])
            if isinstance(rewards, list):
                rewards_str = "; ".join(rewards)
            else:
                rewards_str = str(rewards)

            md_doc.append(f"### {idx}. {title}")
            if hook:
                md_doc.append(f"* **The Hook & Setup:** {hook}")
            elif summary:
                md_doc.append(f"* **The Hook & Setup:** {summary}")
            
            if stakes:
                md_doc.append(f"* **The Gameplay Loop & Stakes:** {stakes}")
            elif summary and not hook:
                md_doc.append(f"* **The Gameplay Loop:** {summary}")

            if rewards_str:
                md_doc.append(f"* **The Climax & Reward:** {rewards_str}")
            
            md_doc.append("")
        
        out_path = IDEA_DEST / cat_filename
        with open(out_path, "w", encoding="utf-8") as f:
            f.write("\n".join(md_doc))
        print(f"Created SV_Idea_Factory set: {cat_filename} ({len(files)} ideas)")

    # Delete all adventure YAMLs from Lore Catalog
    for af in adv_files:
        af.unlink()
    print(f"Removed all {len(adv_files)} adventure YAML files from Lore Catalog.")

    # Remove the 120 pseudo adventure-site-* YAMLs from catalog/locations/
    adv_sites = list((CATALOG / "locations").glob("adventure-site-*.yaml"))
    for asite in adv_sites:
        asite.unlink()
    print(f"Removed {len(adv_sites)} pseudo adventure-site location YAMLs.")

    print("=== Step 3: Establish 3-Tier Location Architecture ===")
    
    # 3a. Create location.severed-valleys.unassigned
    unassigned_data = {
        "schema_version": 2,
        "id": "location.severed-valleys.unassigned",
        "record_type": "location",
        "title": "Unassigned Setting Content",
        "aliases": ["Holding Area", "Unassigned Lore"],
        "status": "draft",
        "visibility": "gm-only",
        "summary": "Formal holding region for Severed Valleys lore, factions, creatures, and characters awaiting specific regional assignment.",
        "collection_ids": ["severed-valleys"],
        "location_ids": ["location.severed-valleys.severed-valleys"],
        "area_ids": [],
        "keywords": ["holding", "unassigned", "unplaced lore"],
        "tags": ["region", "holding"],
        "canon_dependencies": [],
        "related_ids": [],
        "source_manuscripts": [],
        "asset_ids": [],
        "conflict_ids": [],
        "source_references": [],
        "claims": [],
        "provenance": {
            "source_type": "operator-ruling",
            "source_paths": [],
            "ingestion_batch_ids": [],
            "creator": "",
            "source": "Operator directive establishing formal unassigned holding tier.",
            "created_or_acquired": "2026-10-11",
            "ownership_or_license": "operator-owned",
            "source_asset_id": None,
            "transformations": ["Created as legitimate setting holding container."],
            "notes": ""
        },
        "publication": {"intended_game": "None", "foundry_targets": []},
        "notes": "",
        "geography": {
            "location_kind": "region",
            "parent_location_id": "location.severed-valleys.severed-valleys",
            "child_location_ids": [],
            "contained_location_ids": [],
            "connected_location_ids": [],
            "biomes": [],
            "access_notes": "Abstract administrative container.",
            "spatial_notes": ""
        },
        "population": {"resident_ids": []}
    }
    save_yaml(CATALOG / "locations" / "unassigned.yaml", unassigned_data)
    print("Created location.severed-valleys.unassigned")

    # 3b. Map 1: Lower Blackwood Basin locations
    map1_locations = {
        "the-ironwood-watch": ("The Ironwood Watch", "Northern perimeter watchpost and road through the ancient ironwood pines.", "point-of-interest"),
        "shrouded-road-mire": ("Shrouded Road Mire", "Wetland crossing where the north road traverses the outer mist margins.", "location"),
        "old-ada-rell-estate": ("Old Ada-Rell Estate", "Ruined stone estate and manor of the fallen Ada-Rell family in the northeastern woods.", "point-of-interest"),
        "spore-scarred-logging-camp": ("Spore-Scarred Logging Camp", "Timber felling camp plagued by purple spore-blooms along the river.", "settlement"),
        "limber-flumes": ("Limber Flumes", "Engineered wooden flumes transporting felled timber downriver.", "point-of-interest"),
        "fallow-family-farmstead": ("Fallow Family Farmstead", "Expansive tilled agricultural acreage southwest of Oakhaven.", "point-of-interest"),
        "reed-family-cattle-grounds": ("Reed Family Cattle Grounds", "Pasture, barn, and cattle grazing lands maintained by the Reed family.", "point-of-interest"),
        "millers-watermill": ("Miller's Watermill", "Industrial stone watermill and millrace powering grain milling on the river.", "point-of-interest"),
        "mud-market-trading-tents": ("Mud-market Trading Tents", "Riverside pavilion and tent bazaar for traders, trappers, and farmers.", "settlement"),
        "blackwood-forest": ("Blackwood Forest", "The dense, rain-soaked black-pine forest enveloping Lower Blackwood Basin.", "location")
    }

    for loc_slug, (loc_title, loc_desc, loc_kind) in map1_locations.items():
        loc_path = CATALOG / "locations" / f"{loc_slug}.yaml"
        loc_obj = {
            "schema_version": 2,
            "id": f"location.severed-valleys.{loc_slug}",
            "record_type": "location",
            "title": loc_title,
            "aliases": [],
            "status": "canon",
            "visibility": "gm-only",
            "summary": loc_desc,
            "collection_ids": ["severed-valleys"],
            "location_ids": ["location.severed-valleys.blackwood-basin"],
            "area_ids": ["location.severed-valleys.blackwood-basin"],
            "keywords": [loc_title, "Lower Blackwood Basin"],
            "tags": ["location", loc_kind, "blackwood-basin"],
            "canon_dependencies": ["location.severed-valleys.blackwood-basin"],
            "related_ids": [],
            "source_manuscripts": [],
            "asset_ids": [],
            "conflict_ids": [],
            "source_references": [],
            "claims": [],
            "provenance": {
                "source_type": "operator-supplied",
                "source_paths": [],
                "ingestion_batch_ids": [],
                "creator": "",
                "source": "Regional Map of Lower Blackwood Basin",
                "created_or_acquired": "2026-10-11",
                "ownership_or_license": "operator-owned",
                "source_asset_id": None,
                "transformations": ["Structured from authoritative regional map."],
                "notes": ""
            },
            "publication": {"intended_game": "None", "foundry_targets": []},
            "notes": "",
            "geography": {
                "location_kind": loc_kind,
                "parent_location_id": "location.severed-valleys.blackwood-basin",
                "child_location_ids": [],
                "contained_location_ids": [],
                "connected_location_ids": [],
                "biomes": [{"name": "rain-soaked black-pine forest", "role": "primary", "notes": ""}],
                "access_notes": "Connected by lower basin logging roads and trails.",
                "spatial_notes": ""
            },
            "population": {"resident_ids": []}
        }
        save_yaml(loc_path, loc_obj)
        print(f"Created Map 1 location: {loc_obj['id']}")

    # 3c. Map 2: Reliquary Road locations (Northern Alpine Heights)
    map2_locations = {
        "reliquary-road": ("Reliquary Road", "Steep mountain ascent through the Northern Alpine Heights leading to the False Cathedral.", "region"),
        "dead-mans-curve": ("Dead Man's Curve", "Treacherous hairpin mountain pass cut through sheer slate spires.", "point-of-interest"),
        "ironwood-canopy-outpost": ("Ironwood Canopy Outpost", "Treetop scout platforms guarding the lower tree line approach.", "point-of-interest"),
        "shrouded-switchbacks": ("The Shrouded Switchbacks", "Winding switchback road climbing the vertical slate cliff faces.", "point-of-interest"),
        "abandoned-toll-house": ("Abandoned Toll House", "Ruined pre-Shattering stone toll station perched above the chasm.", "point-of-interest"),
        "chasm-of-the-silver-stag": ("Chasm of the Silver Stag", "Yawning gorge with a shattered bridge crossed by floating soulfire stepping stones.", "point-of-interest"),
        "reliquary-grounds": ("The Reliquary Grounds", "High windswept alpine plateau fronting the mountain temple.", "point-of-interest"),
        "ghost-woods": ("The Ghost Woods", "Petrified grove of white pines haunted by soulfire wisps and smoke plumes.", "location"),
        "false-cathedral": ("The False Cathedral", "Monumental colonnaded temple carved directly into the cavernous mountain face.", "dungeon"),
        "sealed-outbuilding": ("Sealed Outbuilding", "Frost-encrusted stone bunker and subterranean relic vault beside the cathedral.", "point-of-interest"),
        "abyssal-peak": ("The Abyssal Peak", "Snow-capped summit piercing the alpine cloud layer above the cathedral.", "point-of-interest")
    }

    for loc_slug, (loc_title, loc_desc, loc_kind) in map2_locations.items():
        loc_path = CATALOG / "locations" / f"{loc_slug}.yaml"
        parent_loc = "location.severed-valleys.severed-valleys" if loc_slug == "reliquary-road" else "location.severed-valleys.reliquary-road"
        loc_obj = {
            "schema_version": 2,
            "id": f"location.severed-valleys.{loc_slug}",
            "record_type": "location",
            "title": loc_title,
            "aliases": [],
            "status": "canon",
            "visibility": "gm-only",
            "summary": loc_desc,
            "collection_ids": ["severed-valleys"],
            "location_ids": [parent_loc],
            "area_ids": ["location.severed-valleys.reliquary-road"] if loc_slug != "reliquary-road" else [],
            "keywords": [loc_title, "Reliquary Road", "Northern Alpine Heights"],
            "tags": ["location", loc_kind, "reliquary-road", "northern-alpine-heights"],
            "canon_dependencies": ["location.severed-valleys.reliquary-road"] if loc_slug != "reliquary-road" else [],
            "related_ids": [],
            "source_manuscripts": [],
            "asset_ids": [],
            "conflict_ids": [],
            "source_references": [],
            "claims": [],
            "provenance": {
                "source_type": "operator-supplied",
                "source_paths": [],
                "ingestion_batch_ids": [],
                "creator": "",
                "source": "Regional Map of the Reliquary Road",
                "created_or_acquired": "2026-10-11",
                "ownership_or_license": "operator-owned",
                "source_asset_id": None,
                "transformations": ["Structured from authoritative alpine map."],
                "notes": ""
            },
            "publication": {"intended_game": "None", "foundry_targets": []},
            "notes": "",
            "geography": {
                "location_kind": loc_kind,
                "parent_location_id": parent_loc,
                "child_location_ids": [f"location.severed-valleys.{k}" for k in map2_locations if k != "reliquary-road"] if loc_slug == "reliquary-road" else [],
                "contained_location_ids": [],
                "connected_location_ids": [],
                "biomes": [{"name": "slate mountain", "role": "primary", "notes": "Alpine slate cliffs and high plateaus."}],
                "access_notes": "Reachable via the steep mountain switchbacks.",
                "spatial_notes": ""
            },
            "population": {"resident_ids": []}
        }
        save_yaml(loc_path, loc_obj)
        print(f"Created Map 2 location: {loc_obj['id']}")

    # 3d. Update blackwood-basin.yaml with exact child locations and genuine residents
    bb_path = CATALOG / "locations" / "blackwood-basin.yaml"
    bb_data = load_yaml(bb_path)
    bb_data["geography"]["child_location_ids"] = [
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
        "location.severed-valleys.blackwood-forest"
    ]
    
    # Oakhaven + Thorne residents
    bb_residents = [
        "npc.severed-valleys.barkeep-garrick",
        "npc.severed-valleys.innkeeper-vanya",
        "npc.severed-valleys.blacksmith-goran",
        "npc.severed-valleys.apothecary-nasira",
        "npc.severed-valleys.mother-orla",
        "npc.severed-valleys.father-lucian",
        "npc.severed-valleys.timber-boss-kaelen",
        "npc.severed-valleys.sister-amelie-voss",
        "npc.severed-valleys.della-voss",
        "npc.severed-valleys.odo-fen",
        "npc.severed-valleys.sister-talia-fen",
        "npc.severed-valleys.guard-captain-maren",
        "npc.severed-valleys.woodsman-guard",
        "npc.severed-valleys.valley-village-militia-captain",
        "npc.severed-valleys.torch-bearing-villager",
        "npc.severed-valleys.pitchfork-peasant",
        "npc.severed-valleys.milo-the-servant",
        "npc.severed-valleys.widow-ansel-vey",
        "npc.severed-valleys.corren-vey",
        "npc.severed-valleys.berren-holt",
        "npc.severed-valleys.councilor-mara-holt",
        "npc.severed-valleys.sergeant-marek-holt",
        "npc.severed-valleys.councilor-edrin-vale",
        "npc.severed-valleys.clerk-pell-orrow",
        "npc.severed-valleys.amra-pell",
        "npc.severed-valleys.brother-oren-pell",
        "npc.severed-valleys.jessa-pell",
        "npc.severed-valleys.master-corrin-pell",
        "npc.severed-valleys.jessa-reed",
        "npc.severed-valleys.marta-reed",
        "npc.severed-valleys.tessa-marr",
        "npc.severed-valleys.reva-marr",
        "npc.severed-valleys.celia-morn",
        "npc.severed-valleys.brann-tal",
        "npc.severed-valleys.lio-carrow",
        "npc.severed-valleys.elara-thorne",
        "npc.severed-valleys.elias-thorne",
        "npc.severed-valleys.lord-thomas",
        "npc.severed-valleys.lady-eleanor"
    ]
    bb_data["population"]["resident_ids"] = bb_residents
    save_yaml(bb_path, bb_data)
    print("Updated blackwood-basin.yaml with exact Map 1 children and residents.")

    # 3e. Update Reliquary Road residents
    rr_path = CATALOG / "locations" / "reliquary-road.yaml"
    rr_data = load_yaml(rr_path)
    rr_residents = [
        "npc.severed-valleys.ghost-captain-alistair",
        "npc.severed-valleys.silver-stag-ranger",
        "npc.severed-valleys.echo-knight-leader",
        "npc.severed-valleys.echo-knight-soldier",
        "npc.severed-valleys.spectral-archer",
        "npc.severed-valleys.spectral-elf-captain",
        "npc.severed-valleys.spectral-ghost-ranger",
        "npc.severed-valleys.spectral-knight-sentinel",
        "npc.severed-valleys.spectral-soldier",
        "npc.severed-valleys.spectral-tracker"
    ]
    rr_data["population"]["resident_ids"] = rr_residents
    save_yaml(rr_path, rr_data)
    print("Updated reliquary-road.yaml with Silver Stag and Spectral sentinels.")

    print("=== Step 4: Re-assign All NPCs to the 3 Tiers ===")
    for npcf in (CATALOG / "npcs").glob("*.yaml"):
        ndata = load_yaml(npcf)
        nid = ndata.get("id")
        
        # Deduplicate aliases and keywords while we are here!
        if "aliases" in ndata and isinstance(ndata["aliases"], list):
            seen = set()
            clean_aliases = []
            for a in ndata["aliases"]:
                if a not in seen:
                    seen.add(a)
                    clean_aliases.append(a)
            ndata["aliases"] = clean_aliases

        if "keywords" in ndata and isinstance(ndata["keywords"], list):
            seen = set()
            clean_kw = []
            for k in ndata["keywords"]:
                if k not in seen:
                    seen.add(k)
                    clean_kw.append(k)
            ndata["keywords"] = clean_kw

        # Tier assignment
        if nid in bb_residents:
            if "thorne" in nid:
                ndata["location_ids"] = ["location.severed-valleys.thornes-folly", "location.severed-valleys.blackwood-basin"]
                ndata["area_ids"] = ["location.severed-valleys.blackwood-basin"]
            else:
                ndata["location_ids"] = ["location.severed-valleys.oakhaven", "location.severed-valleys.blackwood-basin"]
                ndata["area_ids"] = ["location.severed-valleys.blackwood-basin"]
        elif nid in rr_residents:
            ndata["location_ids"] = ["location.severed-valleys.reliquary-road"]
            ndata["area_ids"] = ["location.severed-valleys.reliquary-road"]
        else:
            # Everything else goes to Unassigned!
            ndata["location_ids"] = ["location.severed-valleys.unassigned"]
            ndata["area_ids"] = ["location.severed-valleys.unassigned"]
            
        save_yaml(npcf, ndata)

    print("=== Step 5: Assign Creatures, Factions, Items, Concepts ===")
    for folder_name in ["creatures", "factions", "items", "concepts"]:
        for fpath in (CATALOG / folder_name).glob("*.yaml"):
            data = load_yaml(fpath)
            fid = data.get("id", "")
            
            # Special check for Silver Stags
            if fid == "faction.severed-valleys.silver-stags":
                data["location_ids"] = ["location.severed-valleys.reliquary-road"]
            elif "reliquary" in fid or "countess" in fid:
                data["location_ids"] = ["location.severed-valleys.false-cathedral", "location.severed-valleys.reliquary-road"]
            else:
                data["location_ids"] = ["location.severed-valleys.unassigned"]
            
            # Deduplicate keywords if any
            if "keywords" in data and isinstance(data["keywords"], list):
                seen = set()
                clean_kw = []
                for k in data["keywords"]:
                    if k not in seen:
                        seen.add(k)
                        clean_kw.append(k)
                data["keywords"] = clean_kw

            save_yaml(fpath, data)

    # Clean asset tokens: deduplicate keywords
    for apath in (CATALOG / "assets").glob("token-*.yaml"):
        adata = load_yaml(apath)
        if "keywords" in adata and isinstance(adata["keywords"], list):
            seen = set()
            clean_kw = []
            for k in adata["keywords"]:
                if k not in seen:
                    seen.add(k)
                    clean_kw.append(k)
            adata["keywords"] = clean_kw
        save_yaml(apath, adata)

    print("Reorganization complete!")

if __name__ == "__main__":
    main()
