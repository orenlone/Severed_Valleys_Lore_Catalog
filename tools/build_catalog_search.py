#!/usr/bin/env python3
"""Build the static browser snapshot used by the local catalog search page."""

from __future__ import annotations

import argparse
import copy
import hashlib
import json
import subprocess
from pathlib import Path
from typing import Any

try:
    import yaml
except ImportError as exc:  # pragma: no cover - only exercised without dependencies
    raise SystemExit(
        "PyYAML is required. Run this script with the repository validation environment."
    ) from exc


ROOT = Path(__file__).resolve().parents[1]
INDEX_PATH = ROOT / "indexes" / "canon-index.yaml"
MANUSCRIPTS_PATH = ROOT / "manuscripts"
DEFAULT_OUTPUT_PATH = ROOT / "tools" / "catalog-search" / "catalog-data.js"
PREFIX = "window.SEVERED_VALLEYS_CATALOG = "
PROFILES = ("internal", "gm", "player", "product")

AUTHORING_ONLY_KEYS = {
    "canon_dependencies",
    "claims",
    "conflict_ids",
    "notes",
    "provenance",
    "readiness",
    "source_manuscripts",
    "source_references",
    "source_variants",
}

PLAYER_BASE_FIELDS = {
    "schema_version",
    "id",
    "record_type",
    "title",
    "aliases",
    "status",
    "visibility",
    "summary",
    "collection_ids",
    "location_ids",
    "area_ids",
    "keywords",
    "tags",
    "related_ids",
    "asset_ids",
}


def load_yaml(path: Path) -> dict[str, Any]:
    value = yaml.safe_load(path.read_text(encoding="utf-8-sig"))
    if not isinstance(value, dict):
        raise ValueError(f"{path.relative_to(ROOT).as_posix()} must contain a mapping")
    return value


def catalog_revision() -> str | None:
    try:
        result = subprocess.run(
            ["git", "rev-parse", "HEAD"],
            cwd=ROOT,
            check=True,
            capture_output=True,
            text=True,
        )
    except (OSError, subprocess.CalledProcessError):
        return None
    revision = result.stdout.strip()
    return revision or None


def load_details(index_records: list[dict[str, Any]]) -> dict[str, dict[str, Any]]:
    details: dict[str, dict[str, Any]] = {}
    for entry in index_records:
        record_path = ROOT / entry["path"]
        record = load_yaml(record_path)
        if record.get("id") != entry["id"]:
            raise ValueError(
                f"{entry['path']} contains {record.get('id')!r}, expected {entry['id']!r}"
            )
        details[entry["id"]] = record
    return details


def split_manuscript(path: Path) -> tuple[dict[str, Any], str]:
    text = path.read_text(encoding="utf-8-sig")
    lines = text.splitlines(keepends=True)
    if not lines or lines[0].strip() != "---":
        raise ValueError(f"{path.relative_to(ROOT).as_posix()} has no YAML front matter")
    closing_index = next(
        (index for index, line in enumerate(lines[1:], start=1) if line.strip() == "---"),
        None,
    )
    if closing_index is None:
        raise ValueError(f"{path.relative_to(ROOT).as_posix()} has unclosed YAML front matter")
    front_matter = yaml.safe_load("".join(lines[1:closing_index]))
    if not isinstance(front_matter, dict):
        raise ValueError(f"{path.relative_to(ROOT).as_posix()} front matter must be a mapping")
    return front_matter, "".join(lines[closing_index + 1 :])


def load_manuscripts() -> dict[str, dict[str, Any]]:
    manuscripts: dict[str, dict[str, Any]] = {}
    for path in sorted(MANUSCRIPTS_PATH.rglob("*.md")):
        if path.name.lower() == "readme.md":
            continue
        front_matter, body = split_manuscript(path)
        manuscript_id = front_matter.get("id")
        if not isinstance(manuscript_id, str):
            raise ValueError(f"{path.relative_to(ROOT).as_posix()} has no manuscript ID")
        if manuscript_id in manuscripts:
            raise ValueError(f"Duplicate manuscript ID {manuscript_id!r}")
        manuscripts[manuscript_id] = {
            "id": manuscript_id,
            "path": path.relative_to(ROOT).as_posix(),
            "title": front_matter.get("title", manuscript_id),
            "status": front_matter.get("status"),
            "visibility": front_matter.get("visibility"),
            "manuscriptRole": front_matter.get("manuscript_role"),
            "sourceMode": front_matter.get("source_mode"),
            "frontMatter": front_matter,
            "body": body,
        }
    return manuscripts


def manuscript_source_hash(manuscripts: dict[str, dict[str, Any]]) -> str:
    digest = hashlib.sha256()
    for manuscript in manuscripts.values():
        path = ROOT / manuscript["path"]
        digest.update(manuscript["path"].encode("utf-8"))
        digest.update(b"\0")
        digest.update(path.read_bytes())
        digest.update(b"\0")
    return digest.hexdigest()


def build_manuscript_reverse_links(
    details: dict[str, dict[str, Any]],
    manuscripts: dict[str, dict[str, Any]],
) -> dict[str, list[str]]:
    known_record_ids = set(details)
    reverse: dict[str, set[str]] = {manuscript_id: set() for manuscript_id in manuscripts}
    for record_id, record in details.items():
        for manuscript_id in record.get("source_manuscripts", []):
            if manuscript_id in reverse:
                reverse[manuscript_id].add(record_id)
    for manuscript_id, manuscript in manuscripts.items():
        subject_ids = manuscript["frontMatter"].get("subject_ids", [])
        reverse[manuscript_id].update(
            subject_id for subject_id in subject_ids if subject_id in known_record_ids
        )
    return {
        manuscript_id: sorted(record_ids)
        for manuscript_id, record_ids in reverse.items()
        if record_ids
    }


def referenced_record_ids(value: Any, known_ids: set[str]) -> set[str]:
    if isinstance(value, str):
        return {value} if value in known_ids else set()
    if isinstance(value, list):
        references: set[str] = set()
        for item in value:
            references.update(referenced_record_ids(item, known_ids))
        return references
    if isinstance(value, dict):
        references = set()
        for item in value.values():
            references.update(referenced_record_ids(item, known_ids))
        return references
    return set()


def build_reverse_links(
    details: dict[str, dict[str, Any]],
) -> dict[str, list[str]]:
    known_ids = set(details)
    reverse: dict[str, set[str]] = {record_id: set() for record_id in details}
    for source_id, record in details.items():
        for target_id in referenced_record_ids(record, known_ids) - {source_id}:
            reverse[target_id].add(source_id)
    return {
        record_id: sorted(source_ids)
        for record_id, source_ids in reverse.items()
        if source_ids
    }


def strip_authoring_fields(value: Any) -> Any:
    if isinstance(value, list):
        return [strip_authoring_fields(item) for item in value]
    if isinstance(value, dict):
        return {
            key: strip_authoring_fields(item)
            for key, item in value.items()
            if key not in AUTHORING_ONLY_KEYS and key != "sha256"
        }
    return value


def record_allowed(record: dict[str, Any], profile: str) -> bool:
    if profile == "internal":
        return True
    if record.get("status") != "canon":
        return False
    visibility = record.get("visibility")
    if profile == "player":
        return visibility in {"public", "player-facing"}
    return visibility in {"public", "player-facing", "gm-only"}


def sanitize_record(record: dict[str, Any], profile: str) -> dict[str, Any]:
    if profile == "internal":
        return copy.deepcopy(record)
    if profile == "player":
        return {
            key: copy.deepcopy(value)
            for key, value in record.items()
            if key in PLAYER_BASE_FIELDS
        }
    return strip_authoring_fields(record)


def filter_missing_references(
    value: Any,
    included_ids: set[str],
    known_ids: set[str] | None = None,
) -> Any:
    """Remove catalog IDs that a restricted profile is not allowed to expose."""
    known_ids = included_ids if known_ids is None else known_ids
    if isinstance(value, list):
        filtered = []
        for item in value:
            if isinstance(item, str) and item in known_ids and item not in included_ids:
                continue
            filtered.append(filter_missing_references(item, included_ids, known_ids))
        return filtered
    if isinstance(value, dict):
        return {
            key: filter_missing_references(item, included_ids, known_ids)
            for key, item in value.items()
        }
    if isinstance(value, str) and value in known_ids and value not in included_ids:
        return None
    return value


def prepare_profile(
    index_records: list[dict[str, Any]],
    full_details: dict[str, dict[str, Any]],
    profile: str,
) -> tuple[list[dict[str, Any]], dict[str, dict[str, Any]]]:
    included_ids = {
        record_id
        for record_id, record in full_details.items()
        if record_allowed(record, profile)
    }
    records = [copy.deepcopy(entry) for entry in index_records if entry["id"] in included_ids]
    details = {
        record_id: filter_missing_references(
            sanitize_record(record, profile), included_ids, set(full_details)
        )
        for record_id, record in full_details.items()
        if record_id in included_ids
    }
    if profile != "internal":
        for entry in records:
            entry["location_ids"] = [item for item in entry["location_ids"] if item in included_ids]
            entry["area_ids"] = [item for item in entry["area_ids"] if item in included_ids]
            pass
    return records, details


def assert_profile_authorized(index: dict[str, Any], profile: str, output_path: Path) -> None:
    if profile == "internal":
        return
    if output_path.resolve() == DEFAULT_OUTPUT_PATH.resolve():
        raise ValueError("Restricted profiles require a separate --output path.")
    if str(index.get("publication_target", "None")) == "None":
        raise ValueError(
            f"Cannot build the {profile!r} profile while publication_target is None."
        )
    if profile == "product" and str(index.get("product_id", "None")) == "None":
        raise ValueError("Cannot build the product profile while product_id is None.")


def build_payload(index: dict[str, Any], profile: str) -> dict[str, Any]:
    index_records = index["records"]
    full_details = load_details(index_records)
    records, details = prepare_profile(index_records, full_details, profile)
    manuscripts = load_manuscripts() if profile == "internal" else {}
    asset_files = {
        record_id: record["file"]
        for record_id, record in details.items()
        if record.get("record_type") == "asset" and isinstance(record.get("file"), dict)
    }
    return {
        "metadata": {
            "repository": index["repository"],
            "repository_role": index["repository_role"],
            "world_id": index["world_id"],
            "primary_collection_id": index["primary_collection_id"],
            "last_updated": index["last_updated"],
            "record_count": len(records),
            "manuscript_count": len(manuscripts),
            "source_path": "indexes/canon-index.yaml",
            "source_sha256": hashlib.sha256(INDEX_PATH.read_bytes()).hexdigest(),
            "manuscript_source_sha256": manuscript_source_hash(manuscripts) if manuscripts else None,
            "catalog_revision": catalog_revision(),
            "profile": profile,
            "data_policy": (
                "complete internal authoring view"
                if profile == "internal"
                else "controlled sanitized publication view"
            ),
        },
        "records": records,
        "detailsById": details,
        "reverseLinksById": build_reverse_links(details),
        "assetFilesById": asset_files,
        "manuscriptsById": manuscripts,
        "manuscriptReverseLinksById": build_manuscript_reverse_links(details, manuscripts),
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--profile", choices=PROFILES, default="internal")
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT_PATH,
        help="Destination JavaScript file. Restricted profiles require a separate path.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    output_path = args.output if args.output.is_absolute() else ROOT / args.output
    index = load_yaml(INDEX_PATH)
    try:
        assert_profile_authorized(index, args.profile, output_path)
        payload = build_payload(index, args.profile)
    except ValueError as exc:
        raise SystemExit(str(exc)) from exc

    rendered = PREFIX + json.dumps(
        payload,
        ensure_ascii=False,
        separators=(",", ":"),
    ) + ";\n"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(rendered, encoding="utf-8", newline="\n")
    print(f"Wrote {output_path.relative_to(ROOT).as_posix()}")

    # Also synchronize dist/ folder
    dist_dir = ROOT / "dist"
    dist_dir.mkdir(parents=True, exist_ok=True)
    (dist_dir / "catalog-data.js").write_text(rendered, encoding="utf-8", newline="\n")
    web_src = ROOT / "tools" / "catalog-search"
    for web_file in ["index.html", "styles.css", "app.js", "markdown.js"]:
        if (web_src / web_file).exists():
            import shutil as sh
            sh.copy2(web_src / web_file, dist_dir / web_file)
    print(f"Wrote dist/index.html and dist/catalog-data.js")
    print(f"Profile: {args.profile}")
    print(f"Records: {len(payload['records'])}")
    print(f"Source SHA-256: {payload['metadata']['source_sha256']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
