from __future__ import annotations

import tempfile
import unittest
import re
from html.parser import HTMLParser
from pathlib import Path

from tools import build_catalog_search as builder


class IdCollector(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.ids: set[str] = set()

    def handle_starttag(self, _tag: str, attrs: list[tuple[str, str | None]]) -> None:
        for name, value in attrs:
            if name == "id" and value:
                self.ids.add(value)


class CatalogSearchBuildTests(unittest.TestCase):
    def test_internal_payload_contains_complete_navigation_data(self) -> None:
        index = builder.load_yaml(builder.INDEX_PATH)
        payload = builder.build_payload(index, "internal")
        record_ids = {entry["id"] for entry in index["records"]}

        self.assertEqual(record_ids, set(payload["detailsById"]))
        self.assertEqual(len(index["records"]), payload["metadata"]["record_count"])
        self.assertEqual("internal", payload["metadata"]["profile"])
        self.assertTrue(payload["assetFilesById"])
        self.assertTrue(payload["reverseLinksById"])
        self.assertGreaterEqual(payload["metadata"]["manuscript_count"], 23)
        self.assertEqual(len(payload["manuscriptsById"]), payload["metadata"]["manuscript_count"])
        self.assertTrue(payload["manuscriptReverseLinksById"])

    def test_player_profile_excludes_drafts_and_internal_records(self) -> None:
        public_id = "npc.severed-valleys.public-guide"
        internal_id = "npc.severed-valleys.secret-guide"
        entries = [
            self.index_entry(public_id),
            self.index_entry(internal_id),
        ]
        details = {
            public_id: self.record(public_id, "canon", "player-facing", [internal_id]),
            internal_id: self.record(internal_id, "canon", "gm-only", []),
        }

        records, sanitized = builder.prepare_profile(entries, details, "player")

        self.assertEqual([public_id], [entry["id"] for entry in records])
        self.assertEqual([], sanitized[public_id]["related_ids"])
        self.assertNotIn("knowledge", sanitized[public_id])
        self.assertNotIn("provenance", sanitized[public_id])

    def test_restricted_profile_is_blocked_without_publication_target(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            output_path = Path(temporary_directory) / "player-data.js"
            with self.assertRaisesRegex(ValueError, "publication_target is None"):
                builder.assert_profile_authorized(
                    {"publication_target": "None", "product_id": "None"},
                    "player",
                    output_path,
                )

    def test_dotted_non_id_strings_are_preserved(self) -> None:
        value = {"filename": "portrait.final.png"}
        self.assertEqual(
            value,
            builder.filter_missing_references(value, set()),
        )

    def test_interface_declares_every_required_element(self) -> None:
        html_path = builder.ROOT / "tools" / "catalog-search" / "index.html"
        app_path = builder.ROOT / "tools" / "catalog-search" / "app.js"
        parser = IdCollector()
        parser.feed(html_path.read_text(encoding="utf-8"))
        selectors = set(
            re.findall(
                r'querySelector\("#([a-z0-9-]+)"\)',
                app_path.read_text(encoding="utf-8"),
            )
        )
        self.assertEqual(set(), selectors - parser.ids)

    def test_pagination_has_an_explicit_hidden_rule(self) -> None:
        css = (
            builder.ROOT / "tools" / "catalog-search" / "styles.css"
        ).read_text(encoding="utf-8")
        app = (
            builder.ROOT / "tools" / "catalog-search" / "app.js"
        ).read_text(encoding="utf-8")
        self.assertIn("[hidden]", css)
        self.assertIn(".load-more[hidden]", css)
        self.assertIn("const PAGE_SIZE = 24", app)
        self.assertIn("elements.loadMore.hidden = remaining === 0", app)

    def test_sidebar_facets_are_keyboard_accessible_controls(self) -> None:
        app = (
            builder.ROOT / "tools" / "catalog-search" / "app.js"
        ).read_text(encoding="utf-8")
        css = (
            builder.ROOT / "tools" / "catalog-search" / "styles.css"
        ).read_text(encoding="utf-8")
        self.assertIn("function sidebarChip", app)
        self.assertIn('button.type = "button"', app)
        self.assertIn('state.modes.add(value)', app)
        self.assertIn('state.catalogFacet = { kind: action, value, label: displayText }', app)
        self.assertIn(".filter-action:focus-visible", css)

    def test_npc_adventure_appearances_use_scene_titles_and_record_links(self) -> None:
        app = (
            builder.ROOT / "tools" / "catalog-search" / "app.js"
        ).read_text(encoding="utf-8")
        deployed_app = (builder.ROOT / "dist" / "app.js").read_text(encoding="utf-8")
        self.assertIn('recordLink(adventure.id, "npc-adv-title")', app)
        self.assertIn('Structure Beat \\d+|Encounter Scene|Untitled Scene', app)
        self.assertIn('`${storedTitle || "Scene"} — ${objective}`', app)
        self.assertNotIn('sc.name || "Encounter Scene"', app)
        html = (
            builder.ROOT / "tools" / "catalog-search" / "index.html"
        ).read_text(encoding="utf-8")
        self.assertIn('./app.js?v=20260915-adventure-filters', html)

    def test_area_and_specific_location_filters_are_distinct(self) -> None:
        html = (
            builder.ROOT / "tools" / "catalog-search" / "index.html"
        ).read_text(encoding="utf-8")
        app = (
            builder.ROOT / "tools" / "catalog-search" / "app.js"
        ).read_text(encoding="utf-8")
        self.assertIn('id="area-filter"', html)
        self.assertIn('id="location-filter"', html)
        self.assertIn("function refreshLocationOptions", app)
        self.assertIn("(record.area_ids || []).includes(elements.area.value)", app)

    def test_adventure_asset_and_mechanic_filters_use_structured_evidence(self) -> None:
        html = (
            builder.ROOT / "tools" / "catalog-search" / "index.html"
        ).read_text(encoding="utf-8")
        app = (
            builder.ROOT / "tools" / "catalog-search" / "app.js"
        ).read_text(encoding="utf-8")
        self.assertIn('id="rendered-token-filter"', html)
        self.assertIn('id="mechanic-style-filter"', html)
        self.assertIn('tags.has("arcade-one-shot")', app)
        self.assertIn('tags.has("simulation-mechanic")', app)
        self.assertIn('(asset.tags || []).includes("token")', app)
        self.assertIn('linkedAssetIds(details, true).some(isRenderedTokenAsset)', app)

    def test_manuscript_viewer_routes_and_renders_offline_content(self) -> None:
        app = (
            builder.ROOT / "tools" / "catalog-search" / "app.js"
        ).read_text(encoding="utf-8")
        markdown = (
            builder.ROOT / "tools" / "catalog-search" / "markdown.js"
        ).read_text(encoding="utf-8")
        self.assertIn("function manuscriptHash", app)
        self.assertIn("function renderManuscript", app)
        self.assertIn("function returnFromManuscript", app)
        self.assertIn("window.SeveredValleysMarkdown = { render }", markdown)
        self.assertNotIn("innerHTML", markdown)

    def test_core_lore_manuscript_contains_renderable_body(self) -> None:
        manuscripts = builder.load_manuscripts()
        manuscript = manuscripts[
            "manuscript.severed-valleys.severed-valleys-core-lore-source"
        ]
        self.assertEqual("Severed Valleys — Core Lore", manuscript["title"])
        self.assertIn("## Gar De Shah", manuscript["body"])
        self.assertEqual("maintained-lore", manuscript["manuscriptRole"])

    @staticmethod
    def index_entry(record_id: str) -> dict:
        return {
            "id": record_id,
            "path": f"catalog/npcs/{record_id.rsplit('.', 1)[-1]}.yaml",
            "record_type": "npc",
            "title": record_id,
            "aliases": [],
            "status": "canon",
            "collection_ids": ["severed-valleys"],
            "location_ids": [],
            "area_ids": [],
            "keywords": [],
            "tags": ["npc"],
            "summary": "Test record.",
            "adventure_facets": None,
        }

    @staticmethod
    def record(record_id: str, status: str, visibility: str, related_ids: list[str]) -> dict:
        return {
            "schema_version": 2,
            "id": record_id,
            "record_type": "npc",
            "title": record_id,
            "aliases": [],
            "status": status,
            "visibility": visibility,
            "summary": "Test record.",
            "collection_ids": ["severed-valleys"],
            "location_ids": [],
            "area_ids": [],
            "keywords": [],
            "tags": ["npc"],
            "related_ids": related_ids,
            "asset_ids": [],
            "knowledge": {"public_facts": [], "gm_only_facts": [], "secrets": []},
            "provenance": {"source": "internal"},
        }


if __name__ == "__main__":
    unittest.main()
