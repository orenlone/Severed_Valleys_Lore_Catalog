# Schemas

JSON Schemas define version 2 catalog records, manuscript and ingestion front
matter, and maintained index structures. `taxonomy.yaml` defines the
controlled content terms and collections used by this repository.

Schemas validate structure. They do not decide whether a claim is canon.

Record schemas use `common.schema.json` for stable IDs, provenance, source
references, epistemic claims, publication metadata, and shared routing fields.
Adventure development stage is independent of editorial status. Controlled
terms duplicated in JSON Schema are checked against `taxonomy.yaml` by the
catalog validator.

Run validation from the repository root after installing
`requirements-validation.txt`:

```powershell
python tools/validate_catalog.py
```

Schema version 2 was established before initial lore ingestion, so no populated
catalog records required migration from version 1. All 805 current catalog
records use schema version 2. The shared `area_ids` field provides broad
Agromancy Games Area membership while `location_ids` retains exact-place
relationships.

## Current state and change boundary

Eighteen JSON Schemas plus `taxonomy.yaml` define the established catalog
structure. Normal ingestion fixes or enriches records so they comply with these
schemas. An agent must not loosen validation, add fields, create record types,
or change controlled terms merely to make new intake material fit. A genuine
modeling gap is preserved and reported to the operator for a separate,
explicit architecture decision.

The operator-authorized `deity` schema represents non-actor concepts and
patrons. Its direct-play presence field does not turn a deity into an actor;
any manifested avatar must use a separate NPC or creature record.
