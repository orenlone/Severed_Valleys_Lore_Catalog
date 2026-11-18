from __future__ import annotations

import copy
import json
import tempfile
import unittest
from pathlib import Path

import yaml

from tools import validate_catalog as validator


class AdventureValidationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.adventure_template = yaml.safe_load(
            (validator.TEMPLATES / "adventure.yaml").read_text(encoding="utf-8")
        )
        cls.relationship_template = yaml.safe_load(
            (validator.TEMPLATES / "relationship.yaml").read_text(encoding="utf-8")
        )

    def test_seed_template_passes_adventure_rules(self) -> None:
        results = validator.Results()
        validator.check_adventure(
            copy.deepcopy(self.adventure_template), "adventure-template", results
        )
        self.assertEqual([], results.errors)

    def test_runnable_stage_rejects_missing_run_information(self) -> None:
        record = copy.deepcopy(self.adventure_template)
        record["adventure"]["identity"]["development_stage"] = "runnable"
        results = validator.Results()
        validator.check_adventure(record, "incomplete-runnable", results)
        self.assertTrue(results.errors)
        self.assertTrue(any("runnable" in message for message in results.errors))

    def test_missing_scene_reference_is_rejected(self) -> None:
        record = copy.deepcopy(self.adventure_template)
        record["adventure"]["structure"]["acts"] = [
            {
                "act_id": "opening",
                "title": "Opening",
                "summary": "",
                "scene_ids": ["missing-scene"],
            }
        ]
        results = validator.Results()
        validator.check_adventure(record, "missing-scene", results)
        self.assertTrue(any("missing scene" in message for message in results.errors))

    def test_deity_cannot_be_scene_participant(self) -> None:
        record = copy.deepcopy(self.adventure_template)
        record["adventure"]["structure"]["scenes"] = [
            {
                "scene_id": "opening",
                "title": "Opening",
                "scene_type": "roleplay",
                "objective": "Establish the patron's indirect influence.",
                "location_ids": [],
                "participant_ids": ["deity.severed-valleys.example-patron"],
                "encounter_ids": [],
                "prerequisite_scene_ids": [],
                "revelation_ids": [],
                "outcome_ids": [],
                "optional": False,
                "manuscript_anchor": "",
                "source_references": [],
                "notes": "",
            }
        ]
        results = validator.Results()
        validator.check_adventure(record, "deity-participant", results)
        self.assertTrue(any("non-actor deity" in message for message in results.errors))

    def test_stale_catalog_search_snapshot_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            directory = Path(temporary_directory)
            index_path = directory / "canon-index.yaml"
            index_path.write_text("records: []\n", encoding="utf-8")
            snapshot_path = directory / "catalog-data.js"
            payload = {
                "metadata": {"source_sha256": "stale", "record_count": 0},
                "records": [],
            }
            snapshot_path.write_text(
                validator.CATALOG_SEARCH_PREFIX + json.dumps(payload) + ";\n",
                encoding="utf-8",
            )
            original_path = validator.CATALOG_SEARCH_DATA
            validator.CATALOG_SEARCH_DATA = snapshot_path
            try:
                results = validator.Results()
                validator.check_catalog_search_snapshot(index_path, {"records": []}, results)
            finally:
                validator.CATALOG_SEARCH_DATA = original_path
            self.assertTrue(any("stale canon-index snapshot" in message for message in results.errors))

    def test_reciprocal_relationship_requires_reciprocal_type(self) -> None:
        record = copy.deepcopy(self.relationship_template)
        record["reciprocal"] = True
        record["reciprocal_type"] = None
        results = validator.Results()
        validator.check_reference_types(record, "relationship-template", results)
        self.assertTrue(any("reciprocal_type" in message for message in results.errors))


class MapInformationSchemaTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.schemas = {
            name: json.loads((validator.SCHEMAS / name).read_text(encoding="utf-8"))
            for name in ["common.schema.json", "map.schema.json"]
        }
        cls.registry = validator.Registry()
        for name, schema in cls.schemas.items():
            cls.registry = cls.registry.with_resource(
                name, validator.Resource.from_contents(schema)
            )
        cls.template = yaml.safe_load(
            (validator.TEMPLATES / "map.yaml").read_text(encoding="utf-8")
        )

    def check_schema(self, record: dict) -> list[str]:
        results = validator.Results()
        validator.validate_instance(
            record, "map.schema.json", "map-test", self.schemas,
            self.registry, results,
        )
        return results.errors

    def test_locked_map_text_survives_yaml_and_snapshot_serialization(self) -> None:
        record = copy.deepcopy(self.template)
        record["map_data"]["backstory"] = "Vey’s Dungeon shelters an exhausted wizard."
        record["map_data"]["synopsis"] = "Room G01\n  └── G07 → H01\n"
        restored = yaml.safe_load(yaml.safe_dump(record, allow_unicode=True))
        restored = json.loads(json.dumps(restored, ensure_ascii=False))
        self.assertEqual(record, restored)
        self.assertEqual([], self.check_schema(restored))

    def test_map_prose_rejects_structured_replacement(self) -> None:
        record = copy.deepcopy(self.template)
        record["map_data"]["synopsis"] = {"rewritten": "Not the locked text"}
        self.assertTrue(self.check_schema(record))

    def test_existing_map_shape_remains_valid(self) -> None:
        record = copy.deepcopy(self.template)
        del record["map_data"]["backstory"]
        del record["map_data"]["synopsis"]
        self.assertEqual([], self.check_schema(record))


if __name__ == "__main__":
    unittest.main()
