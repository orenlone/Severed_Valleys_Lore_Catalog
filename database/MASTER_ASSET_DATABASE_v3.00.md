# Master Asset Database & NPC Dossier Register v3.00

Reconciliation date: 2026-10-12

Master registry for the Severed Valleys token library, its rendered graphics, linked Lore Catalog identities, subfolder organization (`npcs/`, `beasts/`, `items/`, `hirelings/`), and remaining render queues.

## Authority and ownership

- Agro 5e (`C:\Work\Agro_Repos_v14\agro-5e\assets\tokens`) organizes tokens into four subfolders: `npcs/` (112 files), `beasts/` (46 files), `items/` (5 files), and `hirelings/` (5 experimental files).
- `Severed_Valleys_Lore_Catalog` (`assets/tokens`) maintains byte-identical copies in `npcs/` (112 files), `beasts/` (46 files), and `items/` (5 files), omitting the 5 experimental `hirelings/` tokens.
- Volume 1 contains 112 accepted NPC token files representing 108 rendered NPC identities (plus 1 unrendered `canon` NPC, Warden Kharvek Draath, and 44 `draft` unrendered NPCs = 153 NPCs in `catalog/npcs/`).
- Accepted token graphics control visible identity: ancestry/species, gender presentation, age presentation, physical description, and depicted equipment.
- Master Database 3.0 and the Volume 1 book are the reconciled production records. The Lore Catalog YAML is the validated structured world-information copy and must agree with them.
- The Scourge of Blackwood Basin is the only definite adventure. Only explicitly marked Scourge participants have locked adventure roles; all other NPCs remain reusable free agents.
- Unassigned NPCs (`location.severed-valleys.unassigned`, comprising 5 `canon` token-backed NPCs and 21 `draft` unrendered NPCs = 26 NPCs) have been completely severed from Blackwood Basin and are reserved for the upcoming High Fantasy region.

## Current token-library state

- The complete accepted Volume 1 registry contains 163 rendered token images (`112 npcs + 46 beasts + 5 items`) plus 5 experimental hireling tokens in `agro-5e/assets/tokens/hirelings/` (and 1 placeholder file in `Agro_Assets_WS/tokens_DONE/`).
- `5N_008_Harvest_Zealot.png`, `5N_009_Mist_Weaver_Cultist.png`, and `5N_011_Thorn_Bound_Warden.png` are classified as reusable `creature` records (`beasts/`), not individual NPCs.
- **The Red Countess** (`5N_006_Red_Countess_Illusion.png` and `5N_007_Red_Countess_Demon.png`) is classified as a named Boss Persona `npc` record (`npc.severed-valleys.red-countess` in `npcs/`).
- **Rauk of the White Breakers** (`SV_009_Gevor_Wolf_Sentinel.png`) is classified solely as an `npc` record (`npc.severed-valleys.gevor-wolf-apex-sentinel` in `npcs/`).
- **Damon King** has been renamed from `SVB_018_Damon_King.png` to `SV_156_Damon_King.png` (`TOKEN-SV-156`) in `npcs/`.
- The second Mist-Weaver token (`SVB_018_Mist_Weaver.png`) has been renamed to `SV_157_Seraphina_Veyl.png` (`TOKEN-SV-157`) in `npcs/` and assigned to the new Unassigned High Fantasy NPC **Seraphina Veyl** (`npc.severed-valleys.seraphina-veyl`).

## Counts

| Measure | Count |
| --- | ---: |
| filesystem_entries | 245 |
| rendered_token_images | 244 |
| placeholder_files | 1 |
| sv_files | 113 |
| svb_files | 26 |
| five_nights_files | 14 |
| srd_files | 10 |
| npc_token_files | 188 |
| rendered_npc_identities | 184 |
| lore_npc_identities | 153 |
| unrendered_npc_identities | 0 |
| creature_token_files | 46 |
| item_token_files | 5 |
| companion_hireling_token_files | 5 |
| experimental_hireling_token_files | 5 |
| unrendered_creature_identities | 3 |
| volume_1_npc_token_files | 112 |
| volume_1_npc_identities | 108 |
| volume_1_visual_audit_complete | 108 |
| volume_1_complete_actor_dossiers | 109 |
| agro_5e_current_filesystem_entries | 168 |
| agro_5e_current_rendered_token_images | 168 |
| pending_gemini_volume_1_token_imports | 0 |

## Volume 1 reconciled NPC register (`assets/tokens/npcs/` — 112 token files / 108 rendered NPCs)

| Token ID | Filename (`assets/tokens/npcs/`) | NPC / form | Stable ID | Race/species | Gender/pronouns | Class/archetype | CR | Home | Status |
| --- | --- | --- | --- | --- | --- | --- | ---: | --- | --- |
| TOKEN-SV-001 | `SV_001_Silver_Stag.png` | Aelwen Rookhorn, Silver Stag Ranger | `npc.severed-valleys.silver-stag-ranger` | Wood Elf | nonbinary or intentionally ungendered / they/them | Ranger (Horizon Walker) | 4 | `location.severed-valleys.reliquary-road` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-002 | `SV_002_Spectral_Soldier.png` | Uroka Ashshield, Spectral Soldier | `npc.severed-valleys.spectral-soldier` | Orc (Reborn spirit) | woman / she/her | Fighter (Battle Master) | 5 | `location.severed-valleys.reliquary-road` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-003 | `SV_003_Captain_Vaelan.png` | Captain Vaelen | `npc.severed-valleys.captain-vaelen` | High Elf (Reborn spirit) | man / he/him | Ranger (Monster Slayer) / Fighter | 8 | `location.severed-valleys.reliquary-road` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-004 | `SV_004_Romero_Aglasi.png` | Romero Aglasi | `npc.severed-valleys.romero-aglasi` | Human | man / he/him | Ranger (Hunter) | 4 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-005 | `SV_005_Woodsman_Guard.png` | Ivo Serrat, Woodsman Guard | `npc.severed-valleys.woodsman-guard` | Human | man / he/him | Fighter (Cavalier) | 4 | `location.severed-valleys.blackwood-basin` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-006 | `SV_006_Warden_Kaelen_Vane.png` | Warden Kaelen Vane | `npc.severed-valleys.warden-kaelen-vane` | Human | man / he/him | Fighter (Battle Master) | 7 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-007 | `SV_007_Scout_Branoc_Thorn.png` | Scout-Captain Branoc Thorn | `npc.severed-valleys.scout-captain-branoc-thorn` | Half-Elf | man / he/him | Ranger (Gloom Stalker) | 6 | `location.severed-valleys.the-ironwood-watch` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-009 | `SV_009_Gevor_Wolf_Sentinel.png` | Rauk of the White Breakers | `npc.severed-valleys.gevor-wolf-apex-sentinel` | Gevor-Wolf | man / he/him | Fighter (Psi Warrior) | 7 | `location.severed-valleys.blackwood-basin` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-010 | `SV_010_Lady_Vaeloria_Moon_Silver.png` | Lady Vaeloria | `npc.severed-valleys.lady-vaeloria` | High Elf | woman / she/her | Wizard (Abjuration) / Cleric (Knowledge) | 8 | `location.severed-valleys.reliquary-road` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-011 | `SV_011_Gorak_Ironwood_Berserker.png` | Warlord Gorak Skull-Cleaver | `npc.severed-valleys.warlord-gorak-skull-cleaver` | Tiefling | man / he/him | Barbarian (Ancestral Guardian) | 7 | `location.severed-valleys.blackwood-basin` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-012 | `SV_012_Sylvas_Moon_Scout.png` | Sylvas the Silent | `npc.severed-valleys.sylvas-the-silent` | Wood Elf | woman / she/her | Ranger (Gloom Stalker) | 6 | `location.severed-valleys.reliquary-road` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-013 | `SV_013_DFA_Lead_Archaeologist_Elias.png` | Elias Thorne — Study Portrait | `npc.severed-valleys.elias-thorne` | Human | man / he/him | Wizard (Abjuration) | 8 | `location.severed-valleys.thornes-folly` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-013b | `SV_013b_Elias_Thorne_Field.png` | Elias Thorne — Field Investigator Variant | `npc.severed-valleys.elias-thorne` | Human | man / he/him | Wizard (Abjuration) | 8 | `location.severed-valleys.thornes-folly` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-014 | `SV_014_DFA_Field_Archaeologist_Malik.png` | Malik Vance | `npc.severed-valleys.malik-vance` | Human | man / he/him | Wizard (War Magic) | 5 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-015 | `SV_015_DFA_Survey_Officer_Nia.png` | Nia Okoye | `npc.severed-valleys.nia-okoye` | Human | woman / she/her | Fighter (Battle Master) / Expert | 4 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-016 | `SV_016_DFA_Field_Guard_Vanguard.png` | Vanguard Varga | `npc.severed-valleys.vanguard-varga` | Fire Genasi | woman / she/her | Fighter (Eldritch Knight) | 4 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-017 | `SV_017_DFA_Excavation_Escort_Kraag.png` | Kraag | `npc.severed-valleys.kraag` | Orc | man / he/him | Fighter (Champion) | 4 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-018 | `SV_018_DFA_Abjuration_Arcanist_Lyra.png` | Lyra Moonweaver | `npc.severed-valleys.lyra-moonweaver` | High Elf | woman / she/her | Wizard (Abjuration) | 5 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-019 | `SV_019_DFA_Abjuration_Arcanist_Malakor.png` | Malakor Flame-Horn | `npc.severed-valleys.malakor-flame-horn` | Tiefling | man / he/him | Wizard (Abjuration) | 5 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-020 | `SV_020_DFA_Surveyor_Apprentice.png` | Mireya Sol, DFA Surveyor Apprentice | `npc.severed-valleys.dfa-surveyor-apprentice` | Human | woman / she/her | Expert Sidekick | 1 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-021 | `SV_021_High_Inquisitor_Crimson_Synod.png` | High Inquisitor Veyra Kain | `npc.severed-valleys.crimson-synod-high-inquisitor` | Human | woman / she/her | Cleric (Order Domain) | 7 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-022 | `SV_022_Synod_Zealot_Hammer_Bearer.png` | Kezia Vorr, Synod Hammer-Bearer | `npc.severed-valleys.synod-zealot-hammer-bearer` | Human | woman / she/her | Paladin (Oath of Conquest) | 3 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-023 | `SV_023_Synod_Censer_Bearer.png` | Samira Kesh, Synod Censer-Bearer | `npc.severed-valleys.synod-censer-bearer` | Human | woman / she/her | Cleric (Grave Domain) | 4 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-024 | `SV_024_Synod_Witch_Hunter.png` | Sorya Kett — Ritual Regalia | `npc.severed-valleys.synod-witch-hunter` | Human | woman / she/her | Ranger (Monster Slayer) | 6 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-025 | `SV_025_Synod_Witch_Hunter.png` | Sorya Kett — Field Attire | `npc.severed-valleys.synod-witch-hunter` | Human | woman / she/her | Ranger (Monster Slayer) | 6 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-026 | `SV_026_Master_Lantern_Bearer.png` | Zahra Venn, Master Lantern-Bearer | `npc.severed-valleys.master-lantern-bearer` | Human | woman / she/her | Ranger (Horizon Walker) | 6 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-027 | `SV_027_Lantern_Guard_Trail_Blade_Scout.png` | Illyra Fenwood, Lantern Trail-Blade | `npc.severed-valleys.lantern-guard-trail-blade` | Wood Elf | woman / she/her | Rogue (Scout) | 3 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-028 | `SV_028_Wax_Harvester_Apprentice.png` | Nkem Dara, Wax-Harvester Apprentice | `npc.severed-valleys.wax-harvester-apprentice` | Human | woman / she/her | Ranger / Expert Sidekick | 1 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-029 | `SV_029_Caravan_Master.png` | Tavik Ruun, Caravan Master | `npc.severed-valleys.caravan-master` | Human | man / he/him | Expert Sidekick | 1 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-030 | `SV_030_Driver_Coachman.png` | Azhara Khel | `npc.severed-valleys.azhara-khel` | Tiefling | woman / she/her | Rogue (Scout) | 3 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-031 | `SV_031_Pack_Mule_Draft_Handler.png` | Abeni Kole, Draft Handler | `npc.severed-valleys.pack-mule-draft-handler` | Human | woman / she/her | Expert Sidekick | 1 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-032 | `SV_032_Echo_Knight.png` | Echo Marshal Ossa-9 | `npc.severed-valleys.echo-knight-leader` | Dwarf (Agromantic echo) | woman / she/her | Fighter (Battle Master) | 8 | `location.severed-valleys.reliquary-road` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-033 | `SV_033_Echo_Knight.png` | Echo Knight Tal-3 | `npc.severed-valleys.echo-knight-soldier` | Human (Agromantic echo) | man / he/him | Fighter (Echo Knight) | 5 | `location.severed-valleys.reliquary-road` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-034 | `SV_034_Arch_Agromancer_Ghost.png` | Arch-Agromancer Sael Orun | `npc.severed-valleys.arch-agromancer-ghost` | High Elf (spirit) | man / he/him | Wizard (Transmutation) | 8 | `location.severed-valleys.blackwood-basin` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-035 | `SV_035_Valley_Village_Militia_Captain.png` | Captain Orsa Keln | `npc.severed-valleys.valley-village-militia-captain` | Orc | woman / she/her | Fighter (Battle Master) | 4 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-036 | `SV_036_Pitchfork_Peasant.png` | Leda Marrin | `npc.severed-valleys.pitchfork-peasant` | Human | woman / she/her | Warrior Sidekick | 0 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-037 | `SV_037_Torch_Bearing_Villager.png` | Vesha Korr | `npc.severed-valleys.torch-bearing-villager` | Tiefling | woman / she/her | Expert Sidekick | 1 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-038 | `SV_038_Vanya_Innkeeper.png` | Innkeeper Vanya | `npc.severed-valleys.innkeeper-vanya` | Human | woman / she/her | Expert Sidekick | 1 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-039 | `SV_039_High_Priestess_Zara_Parish_Of_The_Dawn.png` | High Priestess Zara | `npc.severed-valleys.high-priestess-zara` | Human | woman / she/her | Cleric (Light Domain) | 7 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-040 | `SV_040_Timber_Boss_Khorvath_Blackwood_Basin_Logging_Camp.png` | Timber Boss Khorvath | `npc.severed-valleys.timber-boss-kaelen` | Minotaur | man / he/him | Fighter (Champion) | 4 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-041 | `SV_041_Apothecary_Nasira_The_Old_Herbal_Dispensary.png` | Apothecary Na'sira | `npc.severed-valleys.apothecary-nasira` | Human | woman / she/her | Artificer (Alchemist) | 4 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-042 | `SV_042_Scout_Master_Baelen_Outskirt_Boundary_Rangers.png` | Scout Master Baelen | `npc.severed-valleys.scout-master-baelen` | Human | man / he/him | Ranger (Hunter) | 6 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-043 | `SV_043_Gorana_Blacksmith.png` | Blacksmith Gorana | `npc.severed-valleys.blacksmith-goran` | Orc | woman / she/her | Artificer (Battle Smith) | 4 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-044 | `SV_044_Maren_Guard_Captain.png` | Guard Captain Maren | `npc.severed-valleys.guard-captain-maren` | Tiefling | woman / she/her | Fighter (Cavalier) | 7 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-045 | `SV_045_Nix_Night_Courier.png` | Night-Courier Nix | `npc.severed-valleys.night-courier-nix` | Tabaxi | woman / she/her | Rogue (Scout) | 3 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-046 | `SV_046_Orlana_Deepwood_Herbalist.png` | Matron Orlana Deepwood | `npc.severed-valleys.mother-orla` | Wood Elf | woman / she/her | Druid (Circle of the Land) | 4 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-047 | `SV_047_Mountain_Trapper.png` | Theren Ashbough | `npc.severed-valleys.mountain-trapper` | Wood Elf | man / he/him | Ranger (Hunter) | 4 | `location.severed-valleys.blackwood-basin` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-048 | `SV_048_Mud_Market_Vendor.png` | Urda Moss | `npc.severed-valleys.mud-market-vendor` | Orc | woman / she/her | Expert Sidekick | 1 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-049 | `SV_049_Ghost_Captain_Alistair.png` | Ghost Captain Varkash Alistair | `npc.severed-valleys.ghost-captain-alistair` | Orc (Reborn spirit) | man / he/him | Fighter (Cavalier) | 8 | `location.severed-valleys.reliquary-road` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-050 | `SV_050_Spectral_Archer.png` | Eilira Dawntrail | `npc.severed-valleys.spectral-archer` | High Elf (Reborn spirit) | woman / she/her | Ranger (Hunter) | 5 | `location.severed-valleys.reliquary-road` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-051 | `SV_051_Spectral_Elf_Captain.png` | Captain Seralyth Venn | `npc.severed-valleys.spectral-elf-captain` | High Elf (Reborn spirit) | woman / she/her | Fighter (Battle Master) | 8 | `location.severed-valleys.reliquary-road` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-052 | `SV_052_Spectral_Tracker.png` | Cael Morcant | `npc.severed-valleys.spectral-tracker` | Wood Elf (Reborn spirit) | man / he/him | Ranger (Gloom Stalker) | 5 | `location.severed-valleys.reliquary-road` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-053 | `SV_053_Milo_Servant.png` | Milo the Servant | `npc.severed-valleys.milo-the-servant` | Goblin | man / he/him | Rogue (Thief) | 3 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-055 | `SV_055_Jorrak_Lighthouse_Keeper.png` | Jorrak the Lighthouse Keeper | `npc.severed-valleys.jonas-lighthouse-keeper` | Locathah | man / he/him | Expert Sidekick | 1 | `location.severed-valleys.unassigned` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-056 | `SV_056_Mad_Fisherman.png` | Harel Deepfin, the Mad Fisherman | `npc.severed-valleys.mad-fisherman` | Locathah | man / he/him | Warlock (Fathomless) | 5 | `location.severed-valleys.unassigned` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-057 | `SV_057_Lord_Malakor.png` | Lord Malakor the Vain | `npc.severed-valleys.lord-malakor-the-vain` | Dhampir (High Elf origin) | man / he/him | Rogue (Swashbuckler) / Bard | 7 | `location.severed-valleys.unassigned` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-059 | `SV_059_Ashen_Scavenger.png` | Grik Emberpick | `npc.severed-valleys.ashen-scavenger` | Goblin | man / he/him | Rogue (Thief) | 3 | `location.severed-valleys.unassigned` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-060 | `SV_060_Professor_Covy_Hale_DFA.png` | Professor Covy Hale | `npc.severed-valleys.professor-covy-hale` | Human | woman / she/her | Wizard (Divination) | 8 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-061 | `SV_061_Father_Lucian_Parish_Priest.png` | Father Lucian | `npc.severed-valleys.father-lucian` | Tiefling | man / he/him | Cleric (Life Domain) | 7 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-062 | `SV_062_Dr_Sera_Noll_DFA_Physician.png` | Dr. Sera Noll | `npc.severed-valleys.dr-sera-noll` | Human | man / he/him | Artificer (Alchemist) | 4 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-063 | `SV_063_Master_Sava_Rell_Lantern_Bearer.png` | Sava Rell | `npc.severed-valleys.sava-rell` | Mountain Dwarf | woman / she/her | Ranger (Horizon Walker) | 6 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-064 | `SV_064_Caravan_Master_Oren_Dask.png` | Oren Dask | `npc.severed-valleys.oren-dask` | Human | man / he/him | Bard (College of Eloquence) / Expert | 2 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-065 | `SV_065_Mara_Quist_DFA_Forewoman.png` | Mara Quist | `npc.severed-valleys.mara-quist` | Dwarf | woman / she/her | Fighter (Battle Master) | 4 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-066 | `SV_066_Damon_The_Initiate.png` | Damon the Initiate | `npc.severed-valleys.damon-the-initiate` | Human | man / he/him | Sorcerer (Clockwork Soul) | 5 | `location.severed-valleys.blackwood-basin` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-067 | `SV_067_Pellin_Quade_DFA_Gnome_Engineer.png` | Pellin Quade | `npc.severed-valleys.pellin-quade` | Rock Gnome | woman / she/her | Artificer (Artillerist) | 4 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-068 | `SV_068_Kest_Rall_Half_Orc_Miner.png` | Kest Rall | `npc.severed-valleys.kest-rall` | Half-Orc | woman / she/her | Fighter (Champion) | 4 | `location.severed-valleys.blackwood-basin` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-069 | `SV_069_Odara_Fenstone_Dwarf_Lampwright.png` | Odara Fenstone | `npc.severed-valleys.odo-fen` | Hill Dwarf | woman / she/her | Artificer | 4 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-070 | `SV_070_Tessan_Marr_Dwarf_Irrigation_Keeper.png` | Tessan Marr | `npc.severed-valleys.tessa-marr` | Mountain Dwarf | man / he/him | Expert Sidekick | 1 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-071 | `SV_071_Spectral_Ghost_Ranger.png` | Rook-in-Fog | `npc.severed-valleys.spectral-ghost-ranger` | Wood Elf (Reborn spirit) | nonbinary or intentionally ungendered / they/them | Ranger (Gloom Stalker) | 5 | `location.severed-valleys.reliquary-road` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-072 | `SV_072_Sister_Amelie_Voss.png` | Sister Amelie Voss | `npc.severed-valleys.sister-amelie-voss` | Human | woman / she/her | Cleric (Life Domain) | 4 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-073 | `SV_073_Widow_Ansel_Vey.png` | Widow Ansel Vey | `npc.severed-valleys.widow-ansel-vey` | Human | woman / she/her | Warlock (Archfey) / Expert | 5 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-074 | `SV_074_Councilor_Mara_Holt.png` | Councilor Mara Holt | `npc.severed-valleys.councilor-mara-holt` | Human | woman / she/her | Expert Sidekick / Noble | 2 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-075 | `SV_075_Councilor_Edrin_Vale.png` | Councilor Edrin Vale | `npc.severed-valleys.councilor-edrin-vale` | Human | woman / she/her | Rogue (Mastermind) / Noble | 2 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-076 | `SV_076_Clerk_Pell_Orrow.png` | Clerk Pell Orrow | `npc.severed-valleys.clerk-pell-orrow` | Human | man / he/him | Expert Sidekick | 1 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-077 | `SV_077_Miller_Brannic_Cole.png` | Brannic Cole | `npc.severed-valleys.brannic-cole` | Human | man / he/him | Fighter (Champion) / Expert | 4 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-078 | `SV_078_Baker_Hessa_Lorn.png` | Hessa Lorn | `npc.severed-valleys.hessa-lorn` | Human | woman / she/her | Expert Sidekick | 1 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-079 | `SV_079_Quartermaster_Della_Voss.png` | Della Voss | `npc.severed-valleys.della-voss` | Human | woman / she/her | Expert Sidekick | 1 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-080 | `SV_080_Reva_Marr_Refugee_Leader.png` | Reva Marr | `npc.severed-valleys.reva-marr` | High Elf | man / he/him | Fighter (Banneret) | 4 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-081 | `SV_081_Spectral_Knight_Sentinel.png` | Ser Calindor Mire | `npc.severed-valleys.spectral-knight-sentinel` | High Elf (Reborn spirit) | man / he/him | Fighter (Cavalier) | 5 | `location.severed-valleys.reliquary-road` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-088 | `SV_088_Amra_Pell.png` | Amra Pell | `npc.severed-valleys.amra-pell` | Human | man / he/him | Expert Sidekick | 1 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-089 | `SV_089_Barkeep_Garrick.png` | Garrick "Slate" Terran | `npc.severed-valleys.barkeep-garrick` | Earth Genasi | man / he/him | Expert Sidekick / Rogue | 1 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-090 | `SV_090_Berren_Holt.png` | Berren Holt | `npc.severed-valleys.berren-holt` | Half-Orc | woman / she/her | Ranger (Hunter) | 4 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-091 | `SV_091_Brann_Tal.png` | Brann Tal | `npc.severed-valleys.brann-tal` | Bronze Dragonborn | man / he/him | Artificer (Artillerist) | 4 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-092 | `SV_092_Brother_Auren.png` | Brother Auren | `npc.severed-valleys.brother-auren` | Firbolg | man / he/him | Cleric (Knowledge Domain) | 4 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-093 | `SV_093_Brother_Oren_Pell.png` | Brother Oren Pell | `npc.severed-valleys.brother-oren-pell` | Human | man / he/him | Cleric (Knowledge Domain) | 7 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-094 | `SV_094_Brother_Senn.png` | Brother Senn | `npc.severed-valleys.brother-senn` | Aasimar | man / he/him | Monk (Way of the Sun Soul) | 4 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-095 | `SV_095_Captain_Ressa_Dorn.png` | Captain Ressa Dorn | `npc.severed-valleys.captain-ressa-dorn` | Water Genasi | woman / she/her | Fighter (Battle Master) / Rogue | 4 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-096 | `SV_096_Celia_Morn.png` | Celia Morn | `npc.severed-valleys.celia-morn` | Fire Spirit / Planar Shade | woman / she/her | Warlock-like Spirit | 8 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-097 | `SV_097_Cera_Noll.png` | Cera Noll | `npc.severed-valleys.cera-noll` | Reborn (skeletal human) | woman / she/her | Fighter (Cavalier) | 5 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-098 | `SV_098_Cera_Deepmarker.png` | Cera Deepmarker | `npc.severed-valleys.cera-vell` | Deep Gnome | woman / she/her | Artificer (Battle Smith) | 4 | `location.severed-valleys.blackwood-basin` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-100 | `SV_100_Corren_Vey.png` | Corren Vey | `npc.severed-valleys.corren-vey` | Mountain Dwarf | man / he/him | Fighter / Expert | 5 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-109 | `SV_109_Former_Prior_Edras_Vale.png` | Former Prior Edras Vale | `npc.severed-valleys.former-prior-edras-vale` | Human | man / he/him | Cleric (Knowledge Domain) | 4 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-115 | `SV_115_Jessa_Pell.png` | Jessa Pell | `npc.severed-valleys.jessa-pell` | Human | woman / she/her | Expert Sidekick | 1 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-116 | `SV_116_Jesse_Reed.png` | Jesse Reed | `npc.severed-valleys.jessa-reed` | Human | man / he/him | Expert Sidekick | 0 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-117 | `SV_117_Jori_Nall.png` | Jori Nall | `npc.severed-valleys.joric-nall` | Human | woman / she/her | Commoner | 0 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-118 | `SV_118_Lio_Carrow.png` | Lio Carrow | `npc.severed-valleys.lio-carrow` | Human | woman / she/her | Wizard (Divination) / Expert | 5 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-128 | `SV_128_Marta_Reed.png` | Marta Reed | `npc.severed-valleys.marta-reed` | Human | woman / she/her | Expert Sidekick | 1 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-129 | `SV_129_Master_Corrin_Pell.png` | Master Corrin Pell | `npc.severed-valleys.master-corrin-pell` | Human | woman / she/her | Bard (College of Creation) | 5 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-139 | `SV_139_Professor_Ilyan_Corve.png` | Professor Ilyan Corve | `npc.severed-valleys.professor-ilyan-corve` | Reborn Human | man / he/him | Wizard (Necromancy) | 8 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-143 | `SV_143_Serena_Vale.png` | Serena Vale | `npc.severed-valleys.serena-vale` | Rock Gnome | woman / she/her | Artificer (Alchemist) | 4 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-144 | `SV_144_Sereth_Vale.png` | Sereth Vale | `npc.severed-valleys.sereth-vale` | Half-Elf (Shroud-corrupted) | man / he/him | Fighter (Rune Knight) | 7 | `location.severed-valleys.blackwood-basin` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-145 | `SV_145_Sergeant_Marek_Holt.png` | Sergeant Marek Holt | `npc.severed-valleys.sergeant-marek-holt` | Reborn Human (undead husk) | man / he/him | Undead Fighter | 5 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-146 | `SV_146_Sister_Talia_Fen.png` | Sister Talia Fen | `npc.severed-valleys.sister-talia-fen` | Human | woman / she/her | Cleric (Knowledge Domain) | 4 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-156 | `SV_156_Damon_King.png` | Damon King | `npc.severed-valleys.damon-king` | Human | man / he/him | Sorcerer (Clockwork Soul), reflavored as a renegade Agromancer | 6 | `location.severed-valleys.blackwood-basin` | canon; visual identity reconciled; dossier complete |
| TOKEN-SV-157 | `SV_157_Seraphina_Veyl.png` | Seraphina Veyl | `npc.severed-valleys.seraphina-veyl` | Human | woman / she/her | Wizard / Sorcerer (Storm & Mist Arcanist) | 5 | `location.severed-valleys.unassigned` | canon; visual identity reconciled; dossier complete |
| TOKEN-5N-001 | `5N_001_Elara_Lucid.png` | Elara Thorne — Lucid Form | `npc.severed-valleys.elara-thorne` | Human | woman / she/her | Wizard (Abjuration) | 5 | `location.severed-valleys.thornes-folly` | canon; visual identity reconciled; dossier complete |
| TOKEN-5N-002 | `5N_002_Elara_Corrupted.png` | Elara Thorne — Corrupted Form | `npc.severed-valleys.elara-thorne` | Human | woman / she/her | Wizard (Abjuration) | 5 | `location.severed-valleys.thornes-folly` | canon; visual identity reconciled; dossier complete |
| TOKEN-5N-003 | `5N_003_Lord_Thomas.png` | Lord Thomas Thorne | `npc.severed-valleys.lord-thomas` | Human | man / he/him | Noble / Expert Sidekick | 2 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-5N-004 | `5N_004_Lady_Eleanor.png` | Lady Eleanor Thorne | `npc.severed-valleys.lady-eleanor` | Human | woman / she/her | Noble / Cleric-like Warder | 2 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-5N-005 | `5N_005_Old_Barnaby.png` | Old Barnaby | `npc.severed-valleys.old-barnaby` | Dwarf | man / he/him | Rogue (Scout) | 3 | `location.severed-valleys.oakhaven` | canon; visual identity reconciled; dossier complete |
| TOKEN-5N-006 | `5N_006_Red_Countess_Illusion.png` | The Red Countess — Illusion Form | `npc.severed-valleys.red-countess` | Fiend (Demon) | woman / she/her | Fiend / Blood-Rite Sovereign (Illusion Form) | 10 | `location.severed-valleys.reliquary-road` | canon; visual identity reconciled; dossier complete |
| TOKEN-5N-007 | `5N_007_Red_Countess_Demon.png` | The Red Countess — True Demon Form | `npc.severed-valleys.red-countess` | Fiend (Demon) | woman / she/her | Fiend / Blood-Rite Sovereign (True Demon Form) | 10 | `location.severed-valleys.reliquary-road` | canon; visual identity reconciled; dossier complete |

## Identity and token decisions

- Elara Thorne: lucid (`5N_001_Elara_Lucid.png`) and corrupted (`5N_002_Elara_Corrupted.png`) portraits are one identity (`npc.severed-valleys.elara-thorne`).
- Elias Thorne: study (`SV_013_DFA_Lead_Archaeologist_Elias.png`) and field-investigator (`SV_013b_Elias_Thorne_Field.png`) portraits are one identity (`npc.severed-valleys.elias-thorne`).
- Sorya Kett: ritual-regalia (`SV_024_Synod_Witch_Hunter.png`) and field-attire (`SV_025_Synod_Witch_Hunter.png`) portraits are one identity (`npc.severed-valleys.synod-witch-hunter`).
- The Red Countess: illusion (`5N_006_Red_Countess_Illusion.png`) and true demon (`5N_007_Red_Countess_Demon.png`) portraits are one named boss persona (`npc.severed-valleys.red-countess`) in `catalog/npcs/` and `assets/tokens/npcs/`.
- Generic Scourge cult/mob adversaries (`5N_008_Harvest_Zealot.png`, `5N_009_Mist_Weaver_Cultist.png`, `5N_011_Thorn_Bound_Warden.png`) are classified as reusable `creature` records (`catalog/creatures/harvest-zealot.yaml`, `catalog/creatures/mist-weaver.yaml`, `catalog/creatures/thorn-bound-warden.yaml`) in `assets/tokens/beasts/`.
- Damon King (`npc.severed-valleys.damon-king`) has been renamed from `SVB_018_Damon_King.png` to `SV_156_Damon_King.png` (`TOKEN-SV-156`) and placed in `assets/tokens/npcs/`.
- The second Mist-Weaver token (`SVB_018_Mist_Weaver.png`) has been renamed to `SV_157_Seraphina_Veyl.png` (`TOKEN-SV-157`), placed in `assets/tokens/npcs/`, and assigned to the new Unassigned High Fantasy NPC **Seraphina Veyl** (`npc.severed-valleys.seraphina-veyl`).

## Dossier completion and review gate

- All 109 `canon` NPC identities (108 token-backed + 1 unrendered `warden-kray`) have complete Actor dossiers.
- All 44 `draft` NPC identities remain `status: draft` to track unrendered NPCs awaiting Volume 2 token production.

## Companion records

- `master_asset_database_v3.00.json` — machine-readable token registry, hashes, production states, and render queues.
- `VOLUME_1_NPCS_OF_BLACKWOOD_BASIN.md` — human- and AI-readable dossiers assembled from validated Lore YAML and this registry.
- `VOLUME_1_GEMINI_ACTOR_CREATION_INSTRUCTIONS.md` — Foundry-scribe handoff; currently held at the operator review gate.


## Companion hireling tokens (`assets/tokens/hirelings/` — 5 token files / 5 canon hireling identities)

| Token ID | Filename (`assets/tokens/hirelings/`) | Hireling Name | Stable ID | Lineage / Ancestry | Class / Archetype | Role Context | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| TOKEN-SV-HIR-001 | `SV_HIR_001_Lady_Aurelia_Dawnstrike.png` | Lady Aurelia Dawnstrike | `npc-hireling.severed-valleys.aurelia-dawnstrike` | Human | Paladin (Devotion) | Vanguard Anchor & Moral Leadership | canon; dossier complete |
| TOKEN-SV-HIR-002 | `SV_HIR_002_Malakor_Cinder_Vane.png` | Malakor Cinder Vane | `npc-hireling.severed-valleys.malakor-cinder-vane` | Tiefling | Rogue (Thief) / Evoker | Infiltration & Precision Mechanics | canon; dossier complete |
| TOKEN-SV-HIR-003 | `SV_HIR_003_Kethra_Wildwalker.png` | Kethra Wildwalker | `npc-hireling.severed-valleys.kethra-wildwalker` | Goliath | Barbarian (Berserker) / Monk | Frontline Brawler & Physical Leverage | canon; dossier complete |
| TOKEN-SV-HIR-004 | `SV_HIR_004_Korvash_Shadowfang.png` | Korvash Shadowfang | `npc-hireling.severed-valleys.korvash-shadowfang` | Dwarf | Ranger (Gloom Stalker) | Environmental Spotter & Sharpshooter | canon; dossier complete |
| TOKEN-SV-HIR-005 | `SV_HIR_005_Valen_Sunstrider.png` | Valen Sunstrider | `npc-hireling.severed-valleys.valen-sunstrider` | High Elf | Wizard (Evocation) / Cleric | Arcane Scholar & Restorative Medic | canon; dossier complete |


## The Vael Chronicles #1: Set 1 & Talon Outpost Tokens (`assets/tokens/npcs/` — 31 token files / 31 canon NPC identities)

| Token ID | Filename (`assets/tokens/npcs/`) | NPC Name | Stable ID | Lineage / Gender | Role Context | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| SV_164 | `SV_164_Joran_Vane.png` | Joran Vane | `npc.severed-valleys.joran-vane` | Human Man (he/him), weathered highland stock | Former Syndicate logistics factor seeking reliable contractors to rob Vey's Fortress before the Synod purges it. | canon; dossier complete |
| SV_165 | `SV_165_Hessa_Vale.png` | Hessa Vale | `npc.severed-valleys.hessa-vale` | Human Woman (she/her), mature alpine settler | Innkeeper, provisioner of warm hearths, and informal news broker. | canon; dossier complete |
| SV_166 | `SV_166_Deren_Cole.png` | Deren Cole | `npc.severed-valleys.deren-cole` | Stout Halfling Man (he/him) | Cook, brewer of small ale, cellar manager. | canon; dossier complete |
| SV_167 | `SV_167_Naelia_Fenn.png` | Naelia Fenn | `npc.severed-valleys.naelia-fenn` | Tabaxi Woman (she/her), lynx-patterned highland fur | Pack-mule and draft-beast wrangler, harness repair specialist. | canon; dossier complete |
| SV_168 | `SV_168_Tarek_Urzai.png` | Tarek Urzai | `npc.severed-valleys.tarek-urzai` | Tiefling Man (he/him), slate-charred horns and cinder-flecked brow | Weaponsmith, farrier, iron rim and wagon axle repairs. | canon; dossier complete |
| SV_169 | `SV_169_Zahra_Senn.png` | Zahra Senn | `npc.severed-valleys.zahra-senn` | Human Woman (she/her), Levantine settler descent | Sells cold-weather survival gear, rope, rations, torches, and lanterns. | canon; dossier complete |
| SV_170 | `SV_170_Factor_Devika_Vekar.png` | Factor Devika Vekar | `npc.severed-valleys.factor-devika-vekar` | Human Man (he/him), alpine civic official | Official representative of Eagle's Nest regional council; collects road tolls and inspects manifests. | canon; dossier complete |
| SV_171 | `SV_171_Sergeant_Rhazga_Holt.png` | Sergeant Rhazga Holt | `npc.severed-valleys.sergeant-rhazga-holt` | Half-Orc Woman (she/her), veteran sentinel | Commander of the twelve outpost guards; maintains order and protects the waystation perimeter. | canon; dossier complete |
| SV_172 | `SV_172_Sentry_Valeria_Sol.png` | Sentry Valeria Sol | `npc.severed-valleys.sentry-valeria-sol` | Human Woman (she/her), valley recruit | Sentry, checkpoint challenger, gate bar operator. | canon; dossier complete |
| SV_173 | `SV_173_Lookout_Kestin_Fenn.png` | Lookout Kestin Fenn | `npc.severed-valleys.lookout-kestin-fenn` | Half-Elf Woman (she/her) | Long-range scout, archery sentry, perimeter watch. | canon; dossier complete |
| SV_174 | `SV_174_Kaelen_Ashovar.png` | Scout Kaelen Ashovar | `npc.severed-valleys.kaelen-ashovar` | Half-Elf Man (he/him), highland scout | Mountain guide, avalanche scout, rope-runner. | canon; dossier complete |
| SV_175 | `SV_175_Tobina_Rell.png` | Tobina Rell | `npc.severed-valleys.tobina-rell` | Lightfoot Halfling Man (he/him) | Fast dispatch runner carrying sealed packets between Eagle's Nest and the valley outposts. | canon; dossier complete |
| SV_176 | `SV_176_Sentry_Lin_Kett.png` | Sentry Lin Kett | `npc.severed-valleys.sentry-lin-kett` | Human Woman (she/her), East Asian alpine mercenary | Front sentry and checkpoint challenger. | canon; dossier complete |
| SV_177 | `SV_177_Sentry_Vesa_Dorn.png` | Sentry Vesa Dorn | `npc.severed-valleys.sentry-vesa-dorn` | Human Woman (she/her), highland mercenary | Crossbow sentry covering the gate airlock. | canon; dossier complete |
| SV_158 | `SV_158_Factor_Rogha_Varkesh.png` | Factor Rogha Varkesh | `npc.severed-valleys.factor-rogha-varkesh` | Half-Orc Woman (she/her), alpine intake factor | Front desk toll collector, corrupt tariff officer, Syndicate fence. | canon; dossier complete |
| SV_178 | `SV_178_Captain_Marenna_Holt.png` | Captain Marenna Holt | `npc.severed-valleys.captain-marenna-holt` | Human Woman (she/her), stern mercenary commander | Commander of the Fortress perimeter guard; reports directly to Trade-Factor Sula Vahn. | canon; dossier complete |
| SV_162 | `SV_162_Vezha_the_Fox_Kethari.png` | Vezha The Fox Kethari | `npc.severed-valleys.vezha-the-fox-kethari` | Half-Orc Woman (she/her), sharp-featured operative | Syndicate alchemical procurement agent, illegal poison and star-dust broker. | canon; dossier complete |
| SV_160 | `SV_160_Scholar_Lyra_Vance.png` | Scholar Lyra Vance | `npc.severed-valleys.scholar-lyra-vance` | Human Woman (she/her), scholarly descent from Eagle's Nest | Captive researcher who uncovered the ancient Elen-Solaar star-gate lore; rescue target. | canon; dossier complete |
| SV_179 | `SV_179_Trade_Factor_Sula_Vahn.png` | Trade-Factor Sula Vahn | `npc.severed-valleys.trade-factor-sula-vahn` | Human Woman (she/her), imposing alpine matriarch | Master of the Fortress business front, former friend of Vey turned corrupt Syndicate ally. | canon; dossier complete |
| SV_159 | `SV_159_Master_Artificer_Corin_Nareth.png` | Master Artificer Corin Nareth | `npc.severed-valleys.master-artificer-corin-nareth` | Half-Elf Man (he/him), soot-streaked chief engineer | Chief engineer forced to maintain the bound fire elemental boiler heating the upper fortress. | canon; dossier complete |
| SV_180 | `SV_180_Stoker_Torga_Stone_Hand.png` | Stoker Torga Stone-Hand | `npc.severed-valleys.stoker-torga-stone-hand` | Half-Orc Woman (she/her), massive frame in charred leather | Heavy coal shovel operator and furnace damper stoker. | canon; dossier complete |
| SV_181 | `SV_181_Vault_Warden_Berren_Voss.png` | Vault Warden Berren Voss | `npc.severed-valleys.vault-warden-berren-voss` | Mountain Dwarf Man (he/him), plate armor & iron tower shield | Chief guardian of Sula Vahn's gold vault and star-iron lockboxes. | canon; dossier complete |
| SV_182 | `SV_182_Clerk_Amina_Adesina.png` | Clerk Amina Adesina | `npc.severed-valleys.clerk-amina-adesina` | Human Woman (she/her) (African diaspora), frail, ink-stained spectacles | Trade record-keeper, weigh-scale operator, caravan manifest accountant. | canon; dossier complete |
| SV_183 | `SV_183_Morgash_Stone_Cleaver.png` | Morgash Stone-Cleaver | `npc.severed-valleys.morgash-stone-cleaver` | Orc Woman (she/her), massive muscular build, shaved skull with ridge scars | Master of the heavy mechanical cargo hoist connecting the valley smuggling routes to the fortress. | canon; dossier complete |
| SV_163 | `SV_163_Broker_Kaela_Aglasi.png` | Broker Kaela Aglasi | `npc.severed-valleys.broker-kaela-aglasi` | Human Woman (she/her) (Mediterranean), calculating black-market fence | Quartermaster for covert shipments; bridges Sula Vahn's front with valley smugglers. | canon; dossier complete |
| SV_184 | `SV_184_Archer_Sylvas_Kest.png` | Archer Sylvas Kest | `npc.severed-valleys.archer-sylvas-kest` | Wood Elf Man (he/him), composite longbow, alpine leathers | High-angle marksman watching the trail approaches and the hoist platform. | canon; dossier complete |
| SV_185 | `SV_185_Lookout_Daryna_Vale.png` | Lookout Daryna Vale | `npc.severed-valleys.lookout-daryna-vale` | Human Woman (she/her) (Slavic), light crossbow & brass signal horn | Early warning lookout for the cliff hoist and cave mouth leading to 1C. | canon; dossier complete |
| SV_186 | `SV_186_Arch_Agromancer_Ansel_Vey.png` | Arch-Agromancer Ansel Vey | `npc.severed-valleys.arch-agromancer-ansel-vey` | Human Man (he/him), ancient, worn Agromantic robes, moss-threaded beard | Original owner of the Fortress, living recluse patron; despises Sula Vahn and the upstairs criminals. | canon; dossier complete |
| SV_187 | `SV_187_Oakenheart_the_Ancient.png` | Oakenheart the Ancient | `npc.severed-valleys.oakenheart-the-ancient` | Treant (he/they), living ironwood bark, moss beard, root-tangled limbs | Ancient guardian ally of Ansel Vey; protects the underground vegetation and natural cavern pools. | canon; dossier complete |
| SV_161 | `SV_161_Corbin_the_Rat.png` | Corbin The Rat | `npc.severed-valleys.corbin-the-rat` | Human Man (he/him), lean, dark cowl, twitching mustache | Secret agent sent by the Mayor of Eagle's Nest to document the Syndicate's illegal weapon-hoarding. | canon; dossier complete |
| SV_188 | `SV_188_Confessor_Ghorak_Varkesh.png` | Confessor Ghorak Varkesh | `npc.severed-valleys.confessor-ghorak-varkesh` | Half-Orc Man (he/him), imposing plate armor and scarlet liturgical vestments, prominent tusks, brand of the Crimson Synod | Covert Syndicate cult leader in the deep vault attempting to unseal the Star-Iron armaments. | canon; dossier complete |
