#!/usr/bin/env python3
"""Validate the Severed Valleys lore catalog and its routing surfaces."""

from __future__ import annotations

import datetime as _datetime
import hashlib
import json
import re
import sys
from pathlib import Path
from typing import Any, Iterable

try:
    import yaml
    from jsonschema import Draft202012Validator
    from jsonschema.exceptions import SchemaError
    from referencing import Registry, Resource
except ImportError as exc:  # pragma: no cover - exercised only without dependencies
    print(
        "Validation dependencies are missing. Run: "
        "python -m pip install -r requirements-validation.txt",
        file=sys.stderr,
    )
    print(f"Missing dependency: {exc}", file=sys.stderr)
    raise SystemExit(2)


ROOT = Path(__file__).resolve().parents[1]
SCHEMAS = ROOT / "schemas"
CATALOG = ROOT / "catalog"
MANUSCRIPTS = ROOT / "manuscripts"
INGEST_RECORDS = ROOT / "ingest-records"
TEMPLATES = ROOT / "templates"
INDEXES = ROOT / "indexes"
CATALOG_SEARCH_DATA = ROOT / "tools" / "catalog-search" / "catalog-data.js"
CATALOG_SEARCH_PREFIX = "window.SEVERED_VALLEYS_CATALOG = "

STABLE_ID_RE = re.compile(
    r"^[a-z0-9]+(?:-[a-z0-9]+)*\.[a-z0-9]+(?:-[a-z0-9]+)*\.[a-z0-9]+(?:-[a-z0-9]+)*$"
)

TYPE_FOLDERS = {
    "npc": "npcs",
    "creature": "creatures",
    "deity": "deities",
    "location": "locations",
    "faction": "factions",
    "story": "stories",
    "adventure": "adventures",
    "encounter": "encounters",
    "event": "events",
    "concept": "concepts",
    "item": "items",
    "asset": "assets",
    "relationship": "relationships",
    "map": "maps",
    "npc-hireling": "npc-hirelings",
}


class Results:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []
        self.counts: dict[str, int] = {
            "schemas": 0,
            "templates": 0,
            "records": 0,
            "manuscripts": 0,
            "ingestion_records": 0,
            "indexes": 0,
        }

    def error(self, message: str) -> None:
        self.errors.append(message)

    def warning(self, message: str) -> None:
        self.warnings.append(message)


def rel(path: Path) -> str:
    return path.resolve().relative_to(ROOT).as_posix()


def normalize_yaml(value: Any) -> Any:
    if isinstance(value, (_datetime.date, _datetime.datetime)):
        return value.isoformat()
    if isinstance(value, dict):
        return {key: normalize_yaml(item) for key, item in value.items()}
    if isinstance(value, list):
        return [normalize_yaml(item) for item in value]
    return value


def load_yaml(path: Path, results: Results) -> Any:
    try:
        with path.open("r", encoding="utf-8-sig") as stream:
            return normalize_yaml(yaml.safe_load(stream))
    except Exception as exc:  # PyYAML exposes several parser exception classes
        results.error(f"{rel(path)}: YAML parse failed: {exc}")
        return None


def extract_front_matter(path: Path, results: Results) -> Any:
    try:
        lines = path.read_text(encoding="utf-8-sig").splitlines()
    except Exception as exc:
        results.error(f"{rel(path)}: could not read Markdown: {exc}")
        return None
    if not lines or lines[0].strip() != "---":
        results.error(f"{rel(path)}: missing YAML front matter")
        return None
    try:
        end = next(index for index, line in enumerate(lines[1:], start=1) if line.strip() == "---")
    except StopIteration:
        results.error(f"{rel(path)}: unterminated YAML front matter")
        return None
    try:
        return normalize_yaml(yaml.safe_load("\n".join(lines[1:end])))
    except Exception as exc:
        results.error(f"{rel(path)}: front matter parse failed: {exc}")
        return None


def iter_yaml_files(root: Path) -> Iterable[Path]:
    if not root.exists():
        return []
    return sorted([*root.rglob("*.yaml"), *root.rglob("*.yml")])


def json_path(parts: Iterable[Any]) -> str:
    rendered = "$"
    for part in parts:
        rendered += f"[{part}]" if isinstance(part, int) else f".{part}"
    return rendered


def validate_instance(
    instance: Any,
    schema_name: str,
    label: str,
    schemas: dict[str, dict[str, Any]],
    registry: Registry,
    results: Results,
) -> None:
    schema = schemas[schema_name]
    validator = Draft202012Validator(schema, registry=registry)
    for error in sorted(
        validator.iter_errors(instance),
        key=lambda item: tuple(str(part) for part in item.absolute_path),
    ):
        results.error(f"{label}: {json_path(error.absolute_path)}: {error.message}")


def nested(mapping: dict[str, Any], *path: str) -> Any:
    value: Any = mapping
    for part in path:
        value = value[part]
    return value


def check_taxonomy_alignment(
    taxonomy: dict[str, Any], schemas: dict[str, dict[str, Any]], results: Results
) -> None:
    checks = [
        ("record_types", nested(schemas["common.schema.json"], "$defs", "baseRecord", "properties", "record_type", "enum")),
        ("editorial_statuses", nested(schemas["common.schema.json"], "$defs", "baseRecord", "properties", "status", "enum")),
        ("visibility_levels", nested(schemas["common.schema.json"], "$defs", "baseRecord", "properties", "visibility", "enum")),
        ("intended_games", nested(schemas["common.schema.json"], "$defs", "publication", "properties", "intended_game", "enum")),
        ("evidence_kinds", nested(schemas["common.schema.json"], "$defs", "sourceReference", "properties", "evidence_kind", "enum")),
        ("epistemic_statuses", nested(schemas["common.schema.json"], "$defs", "claim", "properties", "epistemic_status", "enum")),
        ("epistemic_statuses", schemas["relationship.schema.json"]["allOf"][1]["properties"]["epistemic_status"]["enum"]),
        ("relationship_types", nested(schemas["relationship.schema.json"], "$defs", "relationshipType", "enum")),
        ("geography_kinds", schemas["location.schema.json"]["allOf"][1]["properties"]["geography"]["properties"]["location_kind"]["enum"]),
        ("biome_roles", schemas["location.schema.json"]["allOf"][1]["properties"]["geography"]["properties"]["biomes"]["items"]["properties"]["role"]["enum"]),
        ("ingestion_batch_statuses", schemas["ingestion-front-matter.schema.json"]["properties"]["status"]["enum"]),
        ("record_types", schemas["canon-index.schema.json"]["$defs"]["entry"]["properties"]["record_type"]["enum"]),
        ("geography_kinds", schemas["location-index.schema.json"]["$defs"]["entry"]["properties"]["location_kind"]["enum"]),
    ]
    # The adventure schema path includes arrays, so handle all nested controlled
    # lists explicitly below rather than hiding them behind generic traversal.
    adventure = schemas["adventure.schema.json"]
    adventure_props = adventure["allOf"][1]["properties"]["adventure"]["properties"]
    checks.extend(
        [
            ("adventure_kinds", adventure_props["identity"]["properties"]["adventure_kind"]["enum"]),
            ("adventure_kinds", schemas["canon-index.schema.json"]["$defs"]["adventureFacets"]["properties"]["adventure_kind"]["enum"]),
            ("adventure_development_stages", adventure_props["identity"]["properties"]["development_stage"]["enum"]),
            ("adventure_development_stages", schemas["canon-index.schema.json"]["$defs"]["adventureFacets"]["properties"]["development_stage"]["enum"]),
            ("adventure_play_modes", adventure_props["play_profile"]["properties"]["play_modes"]["items"]["enum"]),
            ("adventure_play_modes", schemas["canon-index.schema.json"]["$defs"]["adventureFacets"]["properties"]["play_modes"]["items"]["enum"]),
            ("adventure_scene_types", adventure["$defs"]["scene"]["properties"]["scene_type"]["enum"]),
            ("adventure_outcome_kinds", adventure["$defs"]["outcome"]["properties"]["outcome_kind"]["enum"]),
            ("source_contribution_types", adventure["$defs"]["sourceVariant"]["properties"]["contribution_type"]["enum"]),
            ("encounter_kinds", schemas["encounter.schema.json"]["allOf"][1]["properties"]["encounter"]["properties"]["encounter_kind"]["enum"]),
            ("event_time_kinds", schemas["event.schema.json"]["allOf"][1]["properties"]["event"]["properties"]["time"]["properties"]["time_kind"]["enum"]),
            ("temporal_certainties", schemas["event.schema.json"]["allOf"][1]["properties"]["event"]["properties"]["time"]["properties"]["certainty"]["enum"]),
            ("concept_kinds", schemas["concept.schema.json"]["allOf"][1]["properties"]["concept"]["properties"]["concept_kind"]["enum"]),
            ("deity_kinds", schemas["deity.schema.json"]["allOf"][1]["properties"]["deity"]["properties"]["deity_kind"]["enum"]),
            ("deity_play_presence_modes", schemas["deity.schema.json"]["allOf"][1]["properties"]["deity"]["properties"]["direct_play_presence"]["enum"]),
            ("story_kinds", schemas["story.schema.json"]["allOf"][1]["properties"]["story"]["properties"]["story_kind"]["enum"]),
            ("manuscript_roles", schemas["manuscript-front-matter.schema.json"]["properties"]["manuscript_role"]["enum"]),
            ("manuscript_source_modes", schemas["manuscript-front-matter.schema.json"]["properties"]["source_mode"]["enum"]),
        ]
    )
    for taxonomy_key, schema_values in checks:
        taxonomy_values = taxonomy.get(taxonomy_key)
        if taxonomy_values != schema_values:
            results.error(
                f"schemas/taxonomy.yaml: {taxonomy_key} does not exactly match schema enum: "
                f"taxonomy={taxonomy_values!r}, schema={schema_values!r}"
            )


def collect_stable_ids(value: Any) -> set[str]:
    found: set[str] = set()
    if isinstance(value, dict):
        for item in value.values():
            found.update(collect_stable_ids(item))
    elif isinstance(value, list):
        for item in value:
            found.update(collect_stable_ids(item))
    elif isinstance(value, str) and STABLE_ID_RE.fullmatch(value):
        found.add(value)
    return found


def collect_record_ids(value: Any) -> set[str]:
    """Collect stable catalog IDs while leaving manuscript IDs to their registry."""
    return {
        stable_id
        for stable_id in collect_stable_ids(value)
        if not stable_id.startswith("manuscript.")
    }


def collect_values_for_key(value: Any, key: str) -> list[Any]:
    found: list[Any] = []
    if isinstance(value, dict):
        for current_key, item in value.items():
            if current_key == key:
                found.append(item)
            found.extend(collect_values_for_key(item, key))
    elif isinstance(value, list):
        for item in value:
            found.extend(collect_values_for_key(item, key))
    return found


def check_record_path_and_identity(
    path: Path, record: dict[str, Any], collection_ids: set[str], results: Results
) -> None:
    record_id = record.get("id", "")
    record_type = record.get("record_type", "")
    if not STABLE_ID_RE.fullmatch(record_id):
        return
    id_type, id_collection, slug = record_id.split(".")
    if id_type != record_type:
        results.error(f"{rel(path)}: ID type {id_type!r} does not match record_type {record_type!r}")
    if id_collection not in collection_ids:
        results.error(f"{rel(path)}: ID collection {id_collection!r} is not declared in taxonomy")
    if path.stem != slug:
        results.error(f"{rel(path)}: filename stem must match ID slug {slug!r}")
    expected_folder = TYPE_FOLDERS.get(record_type)
    try:
        catalog_parts = path.resolve().relative_to(CATALOG.resolve()).parts
    except ValueError:
        catalog_parts = ()
    if expected_folder and (not catalog_parts or catalog_parts[0] != expected_folder):
        results.error(
            f"{rel(path)}: {record_type!r} records belong in catalog/{expected_folder}/"
        )
    for collection_id in record.get("collection_ids", []):
        if collection_id not in collection_ids:
            results.error(f"{rel(path)}: unknown collection_id {collection_id!r}")
    if record.get("status") == "disputed" and not record.get("conflict_ids"):
        results.error(f"{rel(path)}: disputed record must identify at least one conflict_id")


def check_reference_types(record: dict[str, Any], label: str, results: Results) -> None:
    typed_paths: list[tuple[list[str], str]] = [
        (["location_ids"], "location"),
        (["area_ids"], "location"),
        (["asset_ids"], "asset"),
        (["provenance", "source_asset_id"], "asset"),
    ]
    record_type = record.get("record_type")
    if record_type == "adventure":
        for key, expected_type in {
            "npc_ids": "npc",
            "creature_ids": "creature",
            "deity_ids": "deity",
            "faction_ids": "faction",
            "item_ids": "item",
            "encounter_ids": "encounter",
            "event_ids": "event",
            "concept_ids": "concept",
        }.items():
            typed_paths.append((["adventure", "content_links", key], expected_type))
        typed_paths.extend(
            [
                (["adventure", "grouping", "parent_adventure_id"], "adventure"),
                (["adventure", "grouping", "component_adventure_ids"], "adventure"),
                (["adventure", "grouping", "ordered_component_adventure_ids"], "adventure"),
                (["adventure", "continuity", "resulting_event_ids"], "event"),
                (["adventure", "publication_support", "map_asset_ids"], "asset"),
                (["adventure", "publication_support", "handout_asset_ids"], "asset"),
                (["adventure", "publication_support", "art_asset_ids"], "asset"),
                (["adventure", "publication_support", "audio_asset_ids"], "asset"),
            ]
        )
    elif record_type == "npc":
        typed_paths.extend(
            [
                (["identity", "species_id"], "creature"),
                (["continuity", "home_location_id"], "location"),
                (["continuity", "current_location_id"], "location"),
                (["continuity", "faction_ids"], "faction"),
                (["continuity", "relationship_ids"], "relationship"),
                (["continuity", "event_ids"], "event"),
            ]
        )
    elif record_type == "creature":
        typed_paths.extend(
            [
                (["identity", "parent_creature_id"], "creature"),
                (["ecology", "habitat_location_ids"], "location"),
                (["ecology", "harvested_material_item_ids"], "item"),
            ]
        )
    elif record_type == "deity":
        typed_paths.extend(
            [
                (["deity", "associated_faction_ids"], "faction"),
                (["deity", "associated_location_ids"], "location"),
                (["deity", "associated_concept_ids"], "concept"),
            ]
        )
    elif record_type == "location":
        typed_paths.extend(
            [
                (["geography", "parent_location_id"], "location"),
                (["geography", "child_location_ids"], "location"),
                (["geography", "contained_location_ids"], "location"),
                (["geography", "connected_location_ids"], "location"),
                (["population", "resident_ids"], "npc"),
                (["population", "creature_ids"], "creature"),
                (["population", "faction_ids"], "faction"),
                (["story_links", "story_ids"], "story"),
                (["story_links", "adventure_ids"], "adventure"),
                (["story_links", "encounter_ids"], "encounter"),
                (["story_links", "event_ids"], "event"),
                (["story_links", "concept_ids"], "concept"),
                (["maps", "primary_map_asset_id"], "asset"),
                (["maps", "other_map_asset_ids"], "asset"),
                (["current_condition", "effective_from_event_id"], "event"),
            ]
        )
    elif record_type == "faction":
        typed_paths.extend(
            [
                (["organization", "leader_ids"], "npc"),
                (["organization", "parent_faction_id"], "faction"),
                (["organization", "branch_faction_ids"], "faction"),
                (["organization", "territory_location_ids"], "location"),
            ]
        )
    elif record_type == "story":
        typed_paths.extend(
            [
                (["story", "event_ids"], "event"),
                (["story", "concept_ids"], "concept"),
                (["story", "adventure_ids"], "adventure"),
            ]
        )
    elif record_type == "encounter":
        typed_paths.append((["encounter", "adventure_ids"], "adventure"))
    elif record_type == "event":
        typed_paths.extend(
            [
                (["event", "time", "relative_to_event_ids"], "event"),
                (["event", "faction_ids"], "faction"),
                (["event", "cause_event_ids"], "event"),
                (["event", "consequence_event_ids"], "event"),
                (["event", "preceding_event_ids"], "event"),
                (["event", "following_event_ids"], "event"),
                (["event", "outcome_of_adventure_id"], "adventure"),
            ]
        )
    elif record_type == "item":
        typed_paths.extend(
            [
                (["item", "ownership", "current_location_ids"], "location"),
                (["item", "ownership", "relationship_ids"], "relationship"),
                (["item", "history", "event_ids"], "event"),
            ]
        )
    elif record_type == "relationship":
        typed_paths.extend(
            [
                (["start_event_id"], "event"),
                (["end_event_id"], "event"),
            ]
        )
    for path, expected_type in typed_paths:
        value: Any = record
        try:
            for part in path:
                value = value[part]
        except (KeyError, TypeError):
            continue
        references = value if isinstance(value, list) else ([] if value is None else [value])
        for reference in references:
            if isinstance(reference, str) and STABLE_ID_RE.fullmatch(reference):
                actual_type = reference.split(".", 1)[0]
                if actual_type != expected_type:
                    results.error(
                        f"{label}: {'.'.join(path)} contains {reference!r}; expected {expected_type} ID"
                    )
    if record_type == "relationship":
        reciprocal = record.get("reciprocal")
        reciprocal_type = record.get("reciprocal_type")
        if reciprocal and reciprocal_type is None:
            results.error(f"{label}: reciprocal relationship requires reciprocal_type")
        if not reciprocal and reciprocal_type is not None:
            results.error(f"{label}: non-reciprocal relationship must set reciprocal_type to null")


def check_adventure(record: dict[str, Any], label: str, results: Results) -> None:
    if record.get("record_type") != "adventure":
        return
    adventure = record["adventure"]
    structure = adventure["structure"]
    ids_by_kind = {
        "act": [item["act_id"] for item in structure["acts"]],
        "scene": [item["scene_id"] for item in structure["scenes"]],
        "revelation": [item["revelation_id"] for item in structure["revelations"]],
        "branch": [item["branch_id"] for item in structure["branches"]],
        "outcome": [item["outcome_id"] for item in structure["outcomes"]],
    }
    for kind, identifiers in ids_by_kind.items():
        if len(identifiers) != len(set(identifiers)):
            results.error(f"{label}: duplicate local {kind} ID")
    scenes = set(ids_by_kind["scene"])
    revelations = set(ids_by_kind["revelation"])
    outcomes = set(ids_by_kind["outcome"])
    for act in structure["acts"]:
        for scene_id in act["scene_ids"]:
            if scene_id not in scenes:
                results.error(f"{label}: act {act['act_id']!r} references missing scene {scene_id!r}")
    for scene in structure["scenes"]:
        for participant_id in scene["participant_ids"]:
            if participant_id.startswith("deity."):
                results.error(
                    f"{label}: scene {scene['scene_id']!r} lists non-actor deity "
                    f"{participant_id!r} as a participant; use adventure.content_links.deity_ids"
                )
        for scene_id in scene["prerequisite_scene_ids"]:
            if scene_id not in scenes:
                results.error(f"{label}: scene {scene['scene_id']!r} references missing prerequisite scene {scene_id!r}")
        for revelation_id in scene["revelation_ids"]:
            if revelation_id not in revelations:
                results.error(f"{label}: scene {scene['scene_id']!r} references missing revelation {revelation_id!r}")
        for outcome_id in scene["outcome_ids"]:
            if outcome_id not in outcomes:
                results.error(f"{label}: scene {scene['scene_id']!r} references missing outcome {outcome_id!r}")
    for revelation in structure["revelations"]:
        for scene_id in revelation["available_in_scene_ids"]:
            if scene_id not in scenes:
                results.error(f"{label}: revelation {revelation['revelation_id']!r} references missing scene {scene_id!r}")
        for prerequisite in revelation["prerequisite_revelation_ids"]:
            if prerequisite not in revelations:
                results.error(f"{label}: revelation {revelation['revelation_id']!r} references missing prerequisite {prerequisite!r}")
    for branch in structure["branches"]:
        if branch["from_scene_id"] not in scenes:
            results.error(f"{label}: branch {branch['branch_id']!r} starts from missing scene {branch['from_scene_id']!r}")
        for scene_id in branch["to_scene_ids"]:
            if scene_id not in scenes:
                results.error(f"{label}: branch {branch['branch_id']!r} references missing destination scene {scene_id!r}")
        for outcome_id in branch["outcome_ids"]:
            if outcome_id not in outcomes:
                results.error(f"{label}: branch {branch['branch_id']!r} references missing outcome {outcome_id!r}")
    for outcome in structure["outcomes"]:
        for scene_id in outcome["next_scene_ids"]:
            if scene_id not in scenes:
                results.error(f"{label}: outcome {outcome['outcome_id']!r} references missing next scene {scene_id!r}")

    grouping = adventure["grouping"]
    components = set(grouping["component_adventure_ids"])
    ordered = grouping["ordered_component_adventure_ids"]
    if not set(ordered).issubset(components):
        results.error(f"{label}: ordered component adventures must be a subset of component_adventure_ids")

    profile = adventure["play_profile"]
    for minimum_key, maximum_key in [
        ("level_min", "level_max"),
        ("party_size_min", "party_size_max"),
        ("estimated_hours_min", "estimated_hours_max"),
        ("expected_sessions_min", "expected_sessions_max"),
    ]:
        minimum, maximum = profile[minimum_key], profile[maximum_key]
        if minimum is not None and maximum is not None and minimum > maximum:
            results.error(f"{label}: {minimum_key} cannot exceed {maximum_key}")

    all_assets = set(record.get("asset_ids", []))
    support = adventure["publication_support"]
    for key in ["map_asset_ids", "handout_asset_ids", "art_asset_ids", "audio_asset_ids"]:
        if not set(support[key]).issubset(all_assets):
            results.error(f"{label}: adventure.publication_support.{key} must be a subset of asset_ids")

    stage = adventure["identity"]["development_stage"]
    quick = adventure["dm_quick_reference"]
    has_structure = bool(structure["scenes"] or grouping["component_adventure_ids"])
    waiver = bool(adventure["readiness"]["operator_waiver_notes"].strip())
    if stage in {"outline", "developed-draft", "runnable", "playtested", "publication-ready"} and not has_structure:
        results.error(f"{label}: {stage} adventure requires scenes or component adventures")
    if stage in {"developed-draft", "runnable", "playtested", "publication-ready"}:
        missing = [key for key in ["hook", "primary_objective", "stakes", "starting_state"] if not quick[key].strip()]
        if missing and not waiver:
            results.error(f"{label}: {stage} adventure is missing DM quick-reference fields {missing}")
    if stage in {"runnable", "playtested", "publication-ready"}:
        required_profile = [
            "estimated_hours_min",
            "estimated_hours_max",
            "expected_sessions_min",
            "expected_sessions_max",
        ]
        missing_profile = [key for key in required_profile if profile[key] is None]
        if not profile["play_modes"]:
            missing_profile.append("play_modes")
        if missing_profile and not waiver:
            results.error(f"{label}: {stage} adventure is missing play-profile fields {missing_profile}")
        if adventure["runnable_manuscript_id"] is None and not waiver:
            results.error(f"{label}: {stage} adventure requires runnable_manuscript_id or an operator waiver")
    if stage in {"playtested", "publication-ready"} and not adventure["readiness"]["playtest_evidence"] and not waiver:
        results.error(f"{label}: {stage} adventure requires playtest evidence or an operator waiver")
    if stage == "publication-ready" and not adventure["readiness"]["publication_notes"].strip():
        results.error(f"{label}: publication-ready adventure requires publication_notes")
    if any(item["contribution_type"] == "conflicting" for item in adventure["source_variants"]) and not record.get("conflict_ids"):
        results.error(f"{label}: conflicting source variant requires a conflict_id")
    variant_keys = [
        (
            item["source_reference"]["source_path"],
            item["source_reference"]["locator"],
            item["contribution_type"],
        )
        for item in adventure["source_variants"]
    ]
    if len(variant_keys) != len(set(variant_keys)):
        results.error(f"{label}: duplicate source variant entry")


def expected_adventure_facets(record: dict[str, Any]) -> dict[str, Any] | None:
    if record.get("record_type") != "adventure":
        return None
    adventure = record["adventure"]
    profile = adventure["play_profile"]
    links = adventure["content_links"]
    return {
        "adventure_kind": adventure["identity"]["adventure_kind"],
        "development_stage": adventure["identity"]["development_stage"],
        "level_min": profile["level_min"],
        "level_max": profile["level_max"],
        "estimated_hours_min": profile["estimated_hours_min"],
        "estimated_hours_max": profile["estimated_hours_max"],
        "play_modes": profile["play_modes"],
        "faction_ids": links["faction_ids"],
        "deity_ids": links["deity_ids"],
        "participant_ids": sorted(set(links["npc_ids"] + links["creature_ids"])),
        "parent_adventure_id": adventure["grouping"]["parent_adventure_id"],
        "component_adventure_ids": adventure["grouping"]["component_adventure_ids"],
    }


def snapshot_record_references(value: Any, known_ids: set[str]) -> set[str]:
    if isinstance(value, str):
        return {value} if value in known_ids else set()
    if isinstance(value, list):
        references: set[str] = set()
        for item in value:
            references.update(snapshot_record_references(item, known_ids))
        return references
    if isinstance(value, dict):
        references = set()
        for item in value.values():
            references.update(snapshot_record_references(item, known_ids))
        return references
    return set()


def expected_snapshot_reverse_links(
    records_by_id: dict[str, dict[str, Any]],
) -> dict[str, list[str]]:
    known_ids = set(records_by_id)
    reverse: dict[str, set[str]] = {record_id: set() for record_id in records_by_id}
    for source_id, record in records_by_id.items():
        for target_id in snapshot_record_references(record, known_ids) - {source_id}:
            reverse[target_id].add(source_id)
    return {
        record_id: sorted(source_ids)
        for record_id, source_ids in reverse.items()
        if source_ids
    }


def expected_search_manuscripts(
    manuscript_by_id: dict[str, tuple[dict[str, Any], Path]],
) -> dict[str, dict[str, Any]]:
    expected: dict[str, dict[str, Any]] = {}
    for manuscript_id, (front_matter, path) in sorted(
        manuscript_by_id.items(), key=lambda item: item[1][1].as_posix()
    ):
        text = path.read_text(encoding="utf-8-sig")
        lines = text.splitlines(keepends=True)
        closing_index = next(
            index
            for index, line in enumerate(lines[1:], start=1)
            if line.strip() == "---"
        )
        expected[manuscript_id] = {
            "id": manuscript_id,
            "path": rel(path),
            "title": front_matter["title"],
            "status": front_matter["status"],
            "visibility": front_matter["visibility"],
            "manuscriptRole": front_matter["manuscript_role"],
            "sourceMode": front_matter["source_mode"],
            "frontMatter": front_matter,
            "body": "".join(lines[closing_index + 1 :]),
        }
    return expected


def expected_manuscript_source_hash(manuscripts: dict[str, dict[str, Any]]) -> str:
    digest = hashlib.sha256()
    for manuscript in manuscripts.values():
        path = ROOT / manuscript["path"]
        digest.update(manuscript["path"].encode("utf-8"))
        digest.update(b"\0")
        digest.update(path.read_bytes())
        digest.update(b"\0")
    return digest.hexdigest()


def expected_manuscript_reverse_links(
    records_by_id: dict[str, dict[str, Any]],
    manuscripts: dict[str, dict[str, Any]],
) -> dict[str, list[str]]:
    known_record_ids = set(records_by_id)
    reverse: dict[str, set[str]] = {manuscript_id: set() for manuscript_id in manuscripts}
    for record_id, record in records_by_id.items():
        for manuscript_id in record.get("source_manuscripts", []):
            if manuscript_id in reverse:
                reverse[manuscript_id].add(record_id)
    for manuscript_id, manuscript in manuscripts.items():
        reverse[manuscript_id].update(
            subject_id
            for subject_id in manuscript["frontMatter"].get("subject_ids", [])
            if subject_id in known_record_ids
        )
    return {
        manuscript_id: sorted(record_ids)
        for manuscript_id, record_ids in reverse.items()
        if record_ids
    }


def check_catalog_search_snapshot(
    canon_index_path: Path,
    canon_index: dict[str, Any],
    results: Results,
    records_by_id: dict[str, dict[str, Any]] | None = None,
    manuscript_by_id: dict[str, tuple[dict[str, Any], Path]] | None = None,
) -> None:
    if not CATALOG_SEARCH_DATA.exists():
        results.error(
            "tools/catalog-search/catalog-data.js: missing offline search snapshot; "
            "run tools/build_catalog_search.py"
        )
        return
    try:
        rendered = CATALOG_SEARCH_DATA.read_text(encoding="utf-8").strip()
        if not rendered.startswith(CATALOG_SEARCH_PREFIX) or not rendered.endswith(";"):
            raise ValueError("expected window.SEVERED_VALLEYS_CATALOG assignment")
        payload = json.loads(rendered[len(CATALOG_SEARCH_PREFIX) : -1])
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        results.error(f"tools/catalog-search/catalog-data.js: invalid snapshot: {exc}")
        return

    expected_hash = hashlib.sha256(canon_index_path.read_bytes()).hexdigest()
    metadata = payload.get("metadata", {})
    if metadata.get("source_sha256") != expected_hash:
        results.error(
            "tools/catalog-search/catalog-data.js: stale canon-index snapshot; "
            "run tools/build_catalog_search.py"
        )
    if metadata.get("record_count") != len(canon_index.get("records", [])):
        results.error("tools/catalog-search/catalog-data.js: record_count is stale")
    if metadata.get("profile") != "internal":
        results.error("tools/catalog-search/catalog-data.js: maintained snapshot must use the internal profile")
    if payload.get("records") != canon_index.get("records"):
        results.error("tools/catalog-search/catalog-data.js: records do not match canon-index.yaml")
    if records_by_id is not None:
        if payload.get("detailsById") != records_by_id:
            results.error("tools/catalog-search/catalog-data.js: detail records are stale or incomplete")
        expected_assets = {
            record_id: record["file"]
            for record_id, record in records_by_id.items()
            if record.get("record_type") == "asset" and isinstance(record.get("file"), dict)
        }
        if payload.get("assetFilesById") != expected_assets:
            results.error("tools/catalog-search/catalog-data.js: asset lookup is stale or incomplete")
        if payload.get("reverseLinksById") != expected_snapshot_reverse_links(records_by_id):
            results.error("tools/catalog-search/catalog-data.js: reverse-link lookup is stale or incomplete")
    if manuscript_by_id is not None:
        expected_manuscripts = expected_search_manuscripts(manuscript_by_id)
        if metadata.get("manuscript_count") != len(expected_manuscripts):
            results.error("tools/catalog-search/catalog-data.js: manuscript_count is stale")
        if payload.get("manuscriptsById") != expected_manuscripts:
            results.error("tools/catalog-search/catalog-data.js: manuscript viewer data is stale or incomplete")
        if metadata.get("manuscript_source_sha256") != expected_manuscript_source_hash(expected_manuscripts):
            results.error("tools/catalog-search/catalog-data.js: manuscript source hash is stale")
        if records_by_id is not None and payload.get("manuscriptReverseLinksById") != expected_manuscript_reverse_links(records_by_id, expected_manuscripts):
            results.error("tools/catalog-search/catalog-data.js: manuscript reverse links are stale or incomplete")


def main() -> int:
    results = Results()

    schemas: dict[str, dict[str, Any]] = {}
    registry = Registry()
    for path in sorted(SCHEMAS.glob("*.schema.json")):
        try:
            schema = json.loads(path.read_text(encoding="utf-8"))
            Draft202012Validator.check_schema(schema)
        except (json.JSONDecodeError, SchemaError) as exc:
            results.error(f"{rel(path)}: invalid JSON Schema: {exc}")
            continue
        schemas[path.name] = schema
        schema_id = schema.get("$id", path.name)
        resource = Resource.from_contents(schema)
        registry = registry.with_resource(schema_id, resource)
        registry = registry.with_resource(path.resolve().as_uri(), resource)
        results.counts["schemas"] += 1

    required_schema_names = {
        "common.schema.json",
        "canon-index.schema.json",
        "location-index.schema.json",
        "manuscript-front-matter.schema.json",
        "ingestion-front-matter.schema.json",
        *{f"{record_type}.schema.json" for record_type in TYPE_FOLDERS},
    }
    missing_schemas = required_schema_names - set(schemas)
    for schema_name in sorted(missing_schemas):
        results.error(f"schemas/: missing {schema_name}")
    if missing_schemas:
        return finish(results)

    for record_type in TYPE_FOLDERS:
        schema_name = f"{record_type}.schema.json"
        try:
            declared_type = schemas[schema_name]["allOf"][1]["properties"]["record_type"]["const"]
        except (KeyError, IndexError, TypeError):
            results.error(f"schemas/{schema_name}: missing record_type const in typed schema")
            continue
        if declared_type != record_type:
            results.error(f"schemas/{schema_name}: record_type const is {declared_type!r}, expected {record_type!r}")

    taxonomy = load_yaml(SCHEMAS / "taxonomy.yaml", results)
    if not isinstance(taxonomy, dict):
        results.error("schemas/taxonomy.yaml: expected a mapping")
        return finish(results)
    if taxonomy.get("schema_version") != 2:
        results.error("schemas/taxonomy.yaml: schema_version must be 2")
    check_taxonomy_alignment(taxonomy, schemas, results)
    taxonomy_collections = {item["id"] for item in taxonomy.get("collections", []) if isinstance(item, dict) and "id" in item}

    records_by_id: dict[str, dict[str, Any]] = {}
    record_paths: dict[str, Path] = {}
    for path in iter_yaml_files(CATALOG):
        record = load_yaml(path, results)
        if not isinstance(record, dict):
            results.error(f"{rel(path)}: catalog record must be a mapping")
            continue
        record_type = record.get("record_type")
        schema_name = f"{record_type}.schema.json"
        if schema_name not in schemas:
            results.error(f"{rel(path)}: no schema for record_type {record_type!r}")
            continue
        validate_instance(record, schema_name, rel(path), schemas, registry, results)
        check_record_path_and_identity(path, record, taxonomy_collections, results)
        check_reference_types(record, rel(path), results)
        check_adventure(record, rel(path), results)
        record_id = record.get("id")
        if record_id in records_by_id:
            results.error(f"{rel(path)}: duplicate record ID also found at {rel(record_paths[record_id])}")
        elif isinstance(record_id, str):
            records_by_id[record_id] = record
            record_paths[record_id] = path
        results.counts["records"] += 1

    manuscript_by_id: dict[str, tuple[dict[str, Any], Path]] = {}
    for path in sorted(MANUSCRIPTS.rglob("*.md")) if MANUSCRIPTS.exists() else []:
        if path.name.lower() == "readme.md":
            continue
        front_matter = extract_front_matter(path, results)
        if not isinstance(front_matter, dict):
            continue
        validate_instance(front_matter, "manuscript-front-matter.schema.json", rel(path), schemas, registry, results)
        manuscript_id = front_matter.get("id")
        if isinstance(manuscript_id, str):
            if manuscript_id in manuscript_by_id:
                results.error(f"{rel(path)}: duplicate manuscript ID")
            manuscript_by_id[manuscript_id] = (front_matter, path)
            if STABLE_ID_RE.fullmatch(manuscript_id):
                _, manuscript_collection, manuscript_slug = manuscript_id.split(".")
                if path.stem != manuscript_slug:
                    results.error(f"{rel(path)}: filename stem must match manuscript ID slug {manuscript_slug!r}")
                if manuscript_collection not in taxonomy_collections:
                    results.error(f"{rel(path)}: manuscript collection {manuscript_collection!r} is not declared in taxonomy")
        adventure_id = front_matter.get("adventure_id")
        if front_matter.get("manuscript_role") == "runnable-adventure" and adventure_id is None:
            results.error(f"{rel(path)}: runnable-adventure manuscript requires adventure_id")
        if adventure_id is not None and adventure_id not in front_matter.get("subject_ids", []):
            results.error(f"{rel(path)}: adventure_id must also appear in subject_ids")
        if front_matter.get("source_mode") in {"original-source", "content-preserving-normalization", "editorial-synthesis"} and not front_matter.get("source_paths"):
            results.error(f"{rel(path)}: source-derived manuscript mode requires source_paths")
        results.counts["manuscripts"] += 1

    ingestion_batches: set[str] = set()
    for path in sorted(INGEST_RECORDS.rglob("*.md")) if INGEST_RECORDS.exists() else []:
        if path.name.lower() == "readme.md":
            continue
        front_matter = extract_front_matter(path, results)
        if not isinstance(front_matter, dict):
            continue
        validate_instance(front_matter, "ingestion-front-matter.schema.json", rel(path), schemas, registry, results)
        batch_id = front_matter.get("batch_id")
        if isinstance(batch_id, str):
            if batch_id in ingestion_batches:
                results.error(f"{rel(path)}: duplicate ingestion batch ID {batch_id!r}")
            ingestion_batches.add(batch_id)
            expected_name = batch_id + ".md"
            if path.name != expected_name:
                results.error(f"{rel(path)}: filename must be {expected_name!r}")
        results.counts["ingestion_records"] += 1

    # Templates validate structurally but do not participate in reference or
    # index integrity. The intentionally generic placeholder is syntax-only.
    for path in iter_yaml_files(TEMPLATES):
        template = load_yaml(path, results)
        if path.name == "generic-record.yaml":
            results.counts["templates"] += 1
            continue
        if not isinstance(template, dict):
            results.error(f"{rel(path)}: template must be a mapping")
            continue
        record_type = template.get("record_type")
        schema_name = f"{record_type}.schema.json"
        if schema_name not in schemas:
            results.error(f"{rel(path)}: no schema for template record_type {record_type!r}")
            continue
        validate_instance(template, schema_name, rel(path), schemas, registry, results)
        check_adventure(template, rel(path), results)
        results.counts["templates"] += 1

    manuscript_template = extract_front_matter(TEMPLATES / "manuscript.md", results)
    if isinstance(manuscript_template, dict):
        validate_instance(manuscript_template, "manuscript-front-matter.schema.json", "templates/manuscript.md", schemas, registry, results)
    ingestion_template = extract_front_matter(TEMPLATES / "ingestion-record.md", results)
    if isinstance(ingestion_template, dict):
        validate_instance(ingestion_template, "ingestion-front-matter.schema.json", "templates/ingestion-record.md", schemas, registry, results)

    canon_index_path = INDEXES / "canon-index.yaml"
    canon_index = load_yaml(canon_index_path, results)
    if isinstance(canon_index, dict):
        validate_instance(canon_index, "canon-index.schema.json", rel(canon_index_path), schemas, registry, results)
        check_catalog_search_snapshot(
            canon_index_path,
            canon_index,
            results,
            records_by_id,
            manuscript_by_id,
        )
        results.counts["indexes"] += 1
    else:
        canon_index = {"records": []}
    location_index_path = INDEXES / "location-index.yaml"
    location_index = load_yaml(location_index_path, results)
    if isinstance(location_index, dict):
        validate_instance(location_index, "location-index.schema.json", rel(location_index_path), schemas, registry, results)
        results.counts["indexes"] += 1
    else:
        location_index = {"locations": []}

    # Resolve catalog references after all record IDs are known.
    all_ids = set(records_by_id)
    for record_id, record in records_by_id.items():
        references = collect_record_ids(record) - {record_id}
        for reference in sorted(references - all_ids):
            results.error(f"{rel(record_paths[record_id])}: unresolved record reference {reference!r}")
        for manuscript_id in record.get("source_manuscripts", []):
            if manuscript_id not in manuscript_by_id:
                results.error(f"{rel(record_paths[record_id])}: unresolved manuscript reference {manuscript_id!r}")
        for batch_id in record.get("provenance", {}).get("ingestion_batch_ids", []):
            if batch_id not in ingestion_batches:
                results.error(f"{rel(record_paths[record_id])}: unresolved ingestion batch {batch_id!r}")
        for batch_id in collect_values_for_key(record, "ingestion_batch_id"):
            if batch_id is not None and batch_id not in ingestion_batches:
                results.error(f"{rel(record_paths[record_id])}: source reference uses unknown batch {batch_id!r}")

    for manuscript_id, (front_matter, path) in manuscript_by_id.items():
        references = collect_record_ids(front_matter)
        for reference in sorted(references - all_ids):
            results.error(f"{rel(path)}: unresolved record reference {reference!r}")
        for batch_id in front_matter.get("ingestion_batch_ids", []):
            if batch_id not in ingestion_batches:
                results.error(f"{rel(path)}: unresolved ingestion batch {batch_id!r}")
        for batch_id in collect_values_for_key(front_matter, "ingestion_batch_id"):
            if batch_id is not None and batch_id not in ingestion_batches:
                results.error(f"{rel(path)}: source reference uses unknown batch {batch_id!r}")
        adventure_id = front_matter.get("adventure_id")
        if adventure_id is not None and not adventure_id.startswith("adventure."):
            results.error(f"{rel(path)}: adventure_id must reference an adventure record")

    for record_id, record in records_by_id.items():
        if record.get("record_type") != "adventure":
            continue
        manuscript_id = record["adventure"]["runnable_manuscript_id"]
        if manuscript_id is None or manuscript_id not in manuscript_by_id:
            continue
        front_matter, manuscript_path = manuscript_by_id[manuscript_id]
        if front_matter.get("manuscript_role") != "runnable-adventure":
            results.error(f"{rel(record_paths[record_id])}: runnable manuscript {manuscript_id!r} does not have runnable-adventure role")
        if front_matter.get("adventure_id") != record_id:
            results.error(f"{rel(manuscript_path)}: adventure_id must be {record_id!r}")

    # Canon index must be a one-to-one routing view of catalog records.
    index_entries = canon_index.get("records", []) if isinstance(canon_index, dict) else []
    seen_index_ids: set[str] = set()
    for entry in index_entries:
        entry_id = entry.get("id")
        if entry_id in seen_index_ids:
            results.error(f"indexes/canon-index.yaml: duplicate entry for {entry_id!r}")
        seen_index_ids.add(entry_id)
        record = records_by_id.get(entry_id)
        if record is None:
            results.error(f"indexes/canon-index.yaml: entry {entry_id!r} has no catalog record")
            continue
        expected = {
            "id": entry_id,
            "path": rel(record_paths[entry_id]),
            "record_type": record["record_type"],
            "title": record["title"],
            "aliases": record["aliases"],
            "status": record["status"],
            "collection_ids": record["collection_ids"],
            "location_ids": record["location_ids"],
            "area_ids": record["area_ids"],
            "keywords": record["keywords"],
            "tags": record["tags"],
            "summary": record["summary"],
            "adventure_facets": expected_adventure_facets(record),
        }
        if entry != expected:
            results.error(f"indexes/canon-index.yaml: entry {entry_id!r} is stale or not normalized")
    missing_index = all_ids - seen_index_ids
    for record_id in sorted(missing_index):
        results.error(f"indexes/canon-index.yaml: missing record {record_id!r}")

    # Location relationships and location index coverage.
    location_records = {record_id: record for record_id, record in records_by_id.items() if record.get("record_type") == "location"}
    for record_id, record in records_by_id.items():
        for area_id in record.get("area_ids", []):
            area_record = location_records.get(area_id)
            if area_record is not None and area_record["geography"]["location_kind"] != "area":
                results.error(
                    f"{rel(record_paths[record_id])}: area_ids entry {area_id!r} is not an Area location"
                )
    for location_id, record in location_records.items():
        geography = record["geography"]
        parent = geography["parent_location_id"]
        if parent is not None:
            parent_record = location_records.get(parent)
            if parent_record is None:
                results.error(f"{rel(record_paths[location_id])}: parent_location_id is not a location")
            elif location_id not in parent_record["geography"]["child_location_ids"]:
                results.error(f"{rel(record_paths[location_id])}: parent does not list this location as a child")
        for child in geography["child_location_ids"]:
            child_record = location_records.get(child)
            if child_record and child_record["geography"]["parent_location_id"] != location_id:
                results.error(f"{rel(record_paths[location_id])}: child {child!r} does not point back to parent")
        for connected in geography["connected_location_ids"]:
            connected_record = location_records.get(connected)
            if connected_record and location_id not in connected_record["geography"]["connected_location_ids"]:
                results.error(f"{rel(record_paths[location_id])}: connection to {connected!r} is not reciprocal")

    location_entries = location_index.get("locations", []) if isinstance(location_index, dict) else []
    seen_location_ids: set[str] = set()
    for entry in location_entries:
        location_id = entry.get("id")
        if location_id in seen_location_ids:
            results.error(f"indexes/location-index.yaml: duplicate entry for {location_id!r}")
        seen_location_ids.add(location_id)
        record = location_records.get(location_id)
        if record is None:
            results.error(f"indexes/location-index.yaml: entry {location_id!r} has no location record")
            continue
        ancestors: list[str] = []
        cursor = record["geography"]["parent_location_id"]
        visited = {location_id}
        while cursor is not None:
            if cursor in visited:
                results.error(f"{rel(record_paths[location_id])}: location ancestry cycle at {cursor!r}")
                break
            visited.add(cursor)
            ancestors.append(cursor)
            parent_record = location_records.get(cursor)
            if parent_record is None:
                break
            cursor = parent_record["geography"]["parent_location_id"]
        ancestors.reverse()
        expected = {
            "id": location_id,
            "path": rel(record_paths[location_id]),
            "title": record["title"],
            "aliases": record["aliases"],
            "status": record["status"],
            "location_kind": record["geography"]["location_kind"],
            "parent_location_id": record["geography"]["parent_location_id"],
            "area_ids": record["area_ids"],
            "ancestor_location_ids": ancestors,
            "child_location_ids": record["geography"]["child_location_ids"],
            "contained_location_ids": record["geography"]["contained_location_ids"],
            "connected_location_ids": record["geography"]["connected_location_ids"],
            "keywords": record["keywords"],
            "tags": record["tags"],
            "summary": record["summary"],
        }
        if entry != expected:
            results.error(f"indexes/location-index.yaml: entry {location_id!r} is stale or not normalized")
    for location_id in sorted(set(location_records) - seen_location_ids):
        results.error(f"indexes/location-index.yaml: missing location {location_id!r}")

    return finish(results)


def finish(results: Results) -> int:
    print("Severed Valleys catalog validation")
    for name, count in results.counts.items():
        print(f"- {name}: {count}")
    print(f"- warnings: {len(results.warnings)}")
    print(f"- errors: {len(results.errors)}")
    for warning in results.warnings:
        print(f"WARNING: {warning}")
    for error in results.errors:
        print(f"ERROR: {error}")
    if results.errors:
        print("RESULT: FAILED")
        return 1
    print("RESULT: PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
