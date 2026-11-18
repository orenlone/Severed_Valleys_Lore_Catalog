#!/usr/bin/env python3
"""Patch catalog search index.html and app.js for lore focus."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SEARCH_DIR = ROOT / "tools" / "catalog-search"

def patch_index():
    path = SEARCH_DIR / "index.html"
    text = path.read_text(encoding="utf-8")
    
    # 1. Search placeholder & help
    text = re.sub(
        r'placeholder="[^"]+"',
        'placeholder="Try an NPC, location, creature, faction, deity, tag, or stable ID\u2026"',
        text,
        count=1
    )
    text = text.replace(
        "All words must match. Use Area for broad geography and Specific location / site for an exact place.",
        "All words must match. Use Top-tier location for regional boundaries and Specific location for an exact place."
    )
    
    # 2. Remove adventures-only button
    text = re.sub(r'\s*<button class="button secondary" id="adventures-only" type="button">Adventures only</button>', '', text)
    
    # 3. Remove adventure stage and play modes details blocks
    text = re.sub(r'\s*<details open>\s*<summary>Adventure stage</summary>[\s\S]*?</details>', '', text)
    text = re.sub(r'\s*<details>\s*<summary>Play modes[\s\S]*?</details>', '', text)
    
    # 4. Update Token assets summary
    text = text.replace('<summary>Adventure assets</summary>', '<summary>Token assets</summary>')
    text = re.sub(r'title="Adventure cast includes[^"]+"', 'title="Record is a rendered token asset or is an NPC/creature with a linked rendered token image."', text)
    
    # 5. Replace select filters block
    old_selects_regex = r'<div class="select-filters">[\s\S]*?</div>\s*</aside>'
    new_selects = '''<div class="select-filters">
          <label for="area-filter">Top-tier location</label>
          <select id="area-filter">
            <option value="">Any location tier</option>
            <option value="location.severed-valleys.blackwood-basin">Blackwood Basin</option>
            <option value="location.severed-valleys.reliquary-road">Reliquary Road</option>
            <option value="location.severed-valleys.unassigned">Unassigned</option>
          </select>

          <label for="location-filter">Specific location / site</label>
          <select id="location-filter">
            <option value="">Any specific location</option>
          </select>

          <label for="faction-filter">Associated faction</label>
          <select id="faction-filter">
            <option value="">Any faction</option>
          </select>

          <label for="deity-filter">Associated deity</label>
          <select id="deity-filter">
            <option value="">Any deity</option>
          </select>
        </div>
      </aside>'''
    text = re.sub(old_selects_regex, new_selects, text)
    
    path.write_text(text, encoding="utf-8")
    print("index.html patched successfully.")

if __name__ == "__main__":
    patch_index()
