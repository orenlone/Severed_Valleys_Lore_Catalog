# Catalog Tools

Install validation dependencies in an isolated environment:

```powershell
python -m pip install -r requirements-validation.txt
```

Run the maintained validator from the repository root:

```powershell
python tools/validate_catalog.py
```

Run validator unit tests with:

```powershell
python -m unittest discover -s tools -p "test_*.py"
```

Open the offline catalog search page at `tools/catalog-search/index.html`.
Its result cards open human-readable record sheets with stable relationship
navigation, linked assets, full structured data, the original YAML, and an
in-app viewer for maintained Markdown source manuscripts. Tags and keywords
open exact result facets. After changing catalog records, manuscripts, or
`indexes/canon-index.yaml`, refresh its browser snapshot with:

```powershell
.\.validation-venv\Scripts\python.exe tools\build_catalog_search.py
```

The validator checks JSON Schema validity, taxonomy/schema alignment, typed
templates, maintained indexes, catalog records, reference and index coverage,
location integrity, manuscript and ingestion front matter, adventure local
structure, grouping, source variants, development-stage gates, and exact
offline-search snapshot synchronization, including full detail, reverse-link,
asset lookup, and manuscript-viewer data.

Schema success proves structural consistency, not canon authority. Operator
approval and conflict handling remain separate requirements.

## Current state and use

The maintained validator currently covers 19 schemas, 15 YAML templates, 804
catalog records, 24 manuscripts, two ingestion records, and both maintained
indexes. Its fifteen unit tests exercise expected validation failures, snapshot
publication safeguards, complete navigation data, and the passing path.

Agents must run the validator and unit tests after ingestion. They must not
weaken or rewrite validation rules to accommodate malformed intake; fix the
ingested data or report a genuine architecture gap for separate operator
approval.

Validation also enforces typed deity references and rejects a deity ID used as
an adventure scene participant.
