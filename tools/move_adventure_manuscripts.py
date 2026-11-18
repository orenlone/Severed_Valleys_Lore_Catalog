#!/usr/bin/env python3
"""Move adventure manuscripts to C:\\Work\\Agro_Farms\\SV_Idea_Factory\\docs\\source."""

import os
import shutil
import subprocess
from pathlib import Path

DEST = Path(r"C:\Work\Agro_Farms\SV_Idea_Factory\docs\source")
DEST.mkdir(parents=True, exist_ok=True)
print(f"Destination ready: {DEST}")

ROOT = Path(__file__).resolve().parents[1]
ADV_DIR = ROOT / "manuscripts" / "sources" / "adventures"

# 1. Copy ninety-two-dfa-lore-adventures-source.md
src_92 = ADV_DIR / "ninety-two-dfa-lore-adventures-source.md"
if src_92.exists():
    shutil.copy2(src_92, DEST / src_92.name)
    print(f"Copied {src_92.name} to {DEST}")

# 2. Extract git-tracked adventure manuscripts
tracked_files = [
    "critical-evaluation-arcade-oneshots-001-to-025.md",
    "critical-evaluation-arcade-oneshots-026-to-050.md",
    "critical-evaluation-arcade-oneshots-051-to-075.md",
    "critical-evaluation-arcade-oneshots-076-to-100.md",
    "critical-evaluation-oakhaven-entries-1-to-30.md",
    "critical-evaluation-traditional-oneshots-1-to-10.md",
    "evaluation-5-nights-of-horror.md",
    "evaluation-arcade-100-oneshots.md",
    "evaluation-oakhaven-beginning-1-to-5.md",
    "evaluation-oakhaven-dfa-23-to-30.md",
    "evaluation-oakhaven-roads-13-to-22.md",
    "evaluation-oakhaven-village-6-to-12.md",
    "evaluation-traditional-10-oneshots.md",
    "master-design-document-5-nights-of-horror-a-gothic-mini-campaign.md",
]

for fname in tracked_files:
    git_path = f"manuscripts/sources/adventures/{fname}"
    res = subprocess.run(["git", "show", f"HEAD:{git_path}"], cwd=ROOT, capture_output=True)
    if res.returncode == 0:
        (DEST / fname).write_bytes(res.stdout)
        print(f"Extracted {fname} to {DEST}")

# 3. Remove manuscripts/sources/adventures from Lore Catalog
if ADV_DIR.exists():
    shutil.rmtree(ADV_DIR)
    print("Removed manuscripts/sources/adventures from Lore Catalog")

# 4. Remove reference to manuscript.severed-valleys.ninety-two-dfa-lore-adventures-source from catalog records
target_ms = "manuscript.severed-valleys.ninety-two-dfa-lore-adventures-source"
updated_count = 0

for p in (ROOT / "catalog").rglob("*.yaml"):
    content = p.read_text(encoding="utf-8")
    if target_ms in content:
        import yaml
        data = yaml.safe_load(content)
        if "source_manuscripts" in data and isinstance(data["source_manuscripts"], list):
            data["source_manuscripts"] = [m for m in data["source_manuscripts"] if m != target_ms]
            # Write back cleanly
            rendered = yaml.dump(data, sort_keys=False, allow_unicode=True, width=1000)
            p.write_text(rendered, encoding="utf-8")
            updated_count += 1

print(f"Updated {updated_count} catalog records to clean source_manuscripts reference.")
