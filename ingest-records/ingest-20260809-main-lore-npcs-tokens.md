---
schema_version: 2
batch_id: ingest-20260809-main-lore-npcs-tokens
status: complete
source_root: docs/main-lore-docs plus dump/npc-tokens-workspace
scope: Ingest all supplied Severed Valleys lore, adventure, NPC, bestiary, relic, and current token material into the existing YAML catalog architecture.
protected_source_paths:
  - docs/main-lore-docs/governance-and-lore
started_on: "2026-08-09"
completed_on: "2026-08-09"
---

# Ingestion Record: Main Lore, NPCs, Bestiary, Adventures, and Current Tokens

## Authority and constraints

- Operator instructions: Ingest all scoped material using the existing catalog architecture; finish the governed ingestion; do not create backups; do not plan assets that are not supplied.
- Files may be moved: yes, within the governed ingestion workflow.
- Allowed transformations: source classification, content-preserving normalization, editorial reconciliation against stronger lore, stable-ID assignment, asset renaming or movement, and YAML extraction.
- Canon promotion authorized: no; created records remain draft unless a pre-existing explicit canon decision applies.
- Git operations authorized: no staging, commit, push, branch, or remote operation.
- Required stopping point: validated complete ingestion with search facets, indexes, source coverage, asset coverage, and an empty processed intake queue.
- Pilot or bulk gate: operator explicitly authorized completion of the full scoped ingestion without a separate stop after the pilot.

## Inventory

| Original path | Bytes | SHA-256 | Document class | Source family | Protected | Notes |
| --- | ---: | --- | --- | --- | --- | --- |
| docs/main-lore-docs/adventure-lists/CRITICAL_EVALUATION_ARCADE_ONESHOTS_001_TO_025.md | 11592 | 149EEE5F0158A787D146FE1739D07A61D30205831A26F3383697BF3DB8432888 | markdown-source | arcade-adventure-corpus | no | |
| docs/main-lore-docs/adventure-lists/CRITICAL_EVALUATION_ARCADE_ONESHOTS_026_TO_050.md | 10591 | C3AC5112C333F3C01875F8C0D0D3B4887F7F464762F388E43847252989021B25 | markdown-source | arcade-adventure-corpus | no | |
| docs/main-lore-docs/adventure-lists/CRITICAL_EVALUATION_ARCADE_ONESHOTS_051_TO_075.md | 11894 | FFCAEB6ED0D4415CD665053BF2F6707CCE519D2466772A4377D847A0FE5BD73A | markdown-source | arcade-adventure-corpus | no | |
| docs/main-lore-docs/adventure-lists/CRITICAL_EVALUATION_ARCADE_ONESHOTS_076_TO_100.md | 13065 | 72579F15FB15D87795ED2D44ABB20550D3AE7673C359823C20D217968141522A | markdown-source | arcade-adventure-corpus | no | |
| docs/main-lore-docs/adventure-lists/CRITICAL_EVALUATION_OAKHAVEN_ENTRIES_1_TO_30.md | 29110 | A1F5C482241B5FBAF6B1E76FFB3DD6CF33130C870679828A65FE0A63C361DEFF | markdown-source | dofa-oakhaven-adventures | no | |
| docs/main-lore-docs/adventure-lists/CRITICAL_EVALUATION_TRADITIONAL_ONESHOTS_1_TO_10.md | 11560 | 05A7EF4573E4251E7B23B46346B26B7B9B7DC8E291D8845AFDB22EE95AF6A169 | markdown-source | traditional-adventure-corpus | no | |
| docs/main-lore-docs/adventure-lists/EVALUATION_5_NIGHTS_OF_HORROR.md | 5239 | 918C2B34AB23914AF16107CA0660C11B54617165726D59533353AD777758C3E8 | markdown-source | five-nights-horror | no | |
| docs/main-lore-docs/adventure-lists/EVALUATION_ARCADE_100_ONESHOTS.md | 34034 | 616C3D2EF4CAB814649CEF34B21D5940F7F9DEC247E416CDD39F6EDC7C9E7E35 | markdown-source | arcade-adventure-corpus | no | |
| docs/main-lore-docs/adventure-lists/EVALUATION_OAKHAVEN_BEGINNING_1_TO_5.md | 11650 | 9A83E2C1EEE4FDC20FB28A61749430F9AB4291A956AAE6465B2AB5B1F2137FC4 | markdown-source | dofa-oakhaven-adventures | no | |
| docs/main-lore-docs/adventure-lists/EVALUATION_OAKHAVEN_DFA_23_TO_30.md | 11133 | 9B51EA2B6AB1599BD7AFA38E2F71F4532701FAAE826EC9CE7E844B324800DE1B | markdown-source | dofa-oakhaven-adventures | no | |
| docs/main-lore-docs/adventure-lists/EVALUATION_OAKHAVEN_ROADS_13_TO_22.md | 11470 | EEF82BEF94F8B41B386906C8D396A6AB5E73D8D30528C77858AD4F00056CF61E | markdown-source | dofa-oakhaven-adventures | no | |
| docs/main-lore-docs/adventure-lists/EVALUATION_OAKHAVEN_VILLAGE_6_TO_12.md | 9713 | 85099A1062D18DF64DF7CF8467E20A2331978A36563B1142FE436C5D9466FD87 | markdown-source | dofa-oakhaven-adventures | no | |
| docs/main-lore-docs/adventure-lists/EVALUATION_SCOURGE_OF_BLACKWOOD_BASIN.md | 4463 | 908B0336A9B16C80C74B19EED907B4947EC1E9B49E37EFD88AF9B4FE65F520E3 | markdown-source | scourge-blackwood-basin | no | |
| docs/main-lore-docs/adventure-lists/EVALUATION_TRADITIONAL_10_ONESHOTS.md | 12526 | EBEC54D1CB8B695D2EC0C433471460CACC88EC8BFA6359F8F3DC701137F2E13A | markdown-source | traditional-adventure-corpus | no | |
| docs/main-lore-docs/adventure-lists/Hemingway Severed Valleys.md | 4040 | 98D8EE21B453204ED5643A0054E4595B76FAC2EC9C10DBA8AE2E7ED5F46AADEB | markdown-source | hemingway-setting-source | no | |
| docs/main-lore-docs/adventure-lists/MASTER DESIGN DOCUMENT_ 5 NIGHTS OF HORROR (A Gothic Mini-Campaign).md | 25742 | D331CCA36CCCD7F3293895AFC227F05966C01D39895718FDA3EF2920A2772EA9 | markdown-source | five-nights-horror | no | |
| docs/main-lore-docs/adventure-lists/The Scourge of Blackwood Basin.md | 5215 | 6CF38E112D5CBC32D46FB1B6F42824730AA31F3F014A4DBD1A9EAA05D29D174C | markdown-source | scourge-blackwood-basin | no | |
| docs/main-lore-docs/adventure-lists/The_92_DOFA_Lore_Adventures.md | 465290 | 49F11DEC30C0A4952E4B2B5FFA0C21411D89C6C693EFEDAA6E01EA6DB9941294 | markdown-source | dofa-oakhaven-adventures | no | |
| docs/main-lore-docs/governance-and-lore/Raveloft_Redefined.md | 5030 | 21AC0FE499EA0E908510DB9B79209BD3C2EDB86B58E0F58A194BA8DD8788077B | markdown-source | governance-lore | yes | |
| docs/main-lore-docs/governance-and-lore/Severed_Valleys-Core_Lore.md | 7757 | 589A83957249047A0A0B5C85A59195AE5EE0A4598501E4DF407B9E04D17C5350 | markdown-source | governance-lore | yes | |
| docs/main-lore-docs/governance-and-lore/The_Backstory_of_Damon_and_the_Severed_Valleys.md | 1584 | AF9851ACCFB9A3FEBFC93C3F026A02290517E23465AB803E9442DAD6A0CE31B2 | markdown-source | governance-lore | yes | |
| docs/main-lore-docs/governance-and-lore/World_Setting_for_agromancy_5e.md | 8183 | C2E129961A23BA544EE571D96AE1E4D9973B44628FC36BC9DFF420CF3700BA9E | markdown-source | governance-lore | yes | |
| dump/npc-tokens-workspace/MASTER ASSET REGISTER_ List of NPCs & Bestiary in the Realm - PREPARED.md | 32945 | 8CD7F4F9E7D5A90AAB7ABF45530F5AECF485AAF99BB01DB902CA5ACAD8CAA740 | markdown-source | npc-bestiary-prepared-source | no | |
| dump/npc-tokens-workspace/tokens/10_Lady_Vaeloria_Moon_Silver.jpg | 759611 | D9BA7E23D140112D9045FD34CA602D22B4677C2114B74EEC86F6F3FF08EC90EE | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/SV_001_Berserker.png | 7126014 | 766087B5A42728BBB3D6FF51AD626E7E5B2CAE8E430D95E5FC4641D6AFA44208 | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/12_Sylvas_Moon_Scout.jpg | 745017 | 141E666FB6997EA30E387FB6A53D3E5B1EDD7C788F90557F82A111F14553F9A5 | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/SV_002_Woodsman_Guard.png | 5765707 | 751647D40BA5C7FBB6933CB14100B17D90E0CCBC0752CDFCC0AEDB879222CF8C | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/13b_DFA_Field_Archaeologist_Malik.jpg | 452951 | DE9443EB3519275CB915C734827FABC9AC36949A6368433A49E1741423871633 | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/SV_003_Nia.png | 772997 | B9B92EC9B33875561D3585BF6E8D371F31571EFCC67B8819FD1D394E80DC31F7 | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/SV_004_Vanguard.png | 6675277 | 5024E437F88BACA8105D39E2E1C03C38A100F0DBC4AB738491F4CC9FB736211C | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/SV_00SV_042_Guard.png | 6879052 | 71DF4B122739EE204F9B8C7E4188A68EEDBB28A0E7A2DDBF05898927986F995F | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/SV_006_Lyra.png | 8791639 | 6D85C249CA18891A339FE9A7639B8ADE9B2B830C8BBC4FE0B17DF022C088104C | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/SV_007_Malakor.png | 8461123 | 18BC639E248CCEF4253DFAF06BA46F08544C421F8851387B79CB1C5DE33C2577 | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/17_DFA_Surveyor_Apprentice.jpg | 964618 | 1124D74E0EF37F7DAEE74B222D7D0E760BA621E22254071A4429AA91C530FA6C | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/SV_008_Synod.png | 7498127 | 8DD1DDC78E5F471BD5F50F4546E164E1C988966A98F615B44F4BBC2C0EEABDEC | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/SV_009_Bearer.png | 8041183 | AA68743E64F94A149749F8E603816B990CB9E892C25F4150833CB2F9FB7A4DB5 | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/SV_010_Stag.png | 5774772 | 5DC9C9B62BE6E6DDDB3F881EBE3F509AB2D2D2FF3AAF0CF95E794AD7B33A5985 | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/SV_011_Censer_Bearer.png | 7924088 | CF81209CB93E0BDF314DCE6EB8B244649A459476A8C16C21BCC3643C960E8581 | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/SV_012_Hunter.png | 7746472 | 46BBA98E3BCED36663283481047ECE028EDA04EE0B254EA976F28066DD739C4A | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/SV_013_Hunter.png | 8400500 | 38E8FDFA67793B411B97EE49C909C79B24EE22E45CC0407FA87D082DBF841B44 | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/SV_014_Bearer.png | 8566104 | E3CFD9AAB1C1FF34D88A358D7919729A1545206583BFA067AEE1896ABFE19A47 | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/SV_015_Scout.png | 8623988 | C12FA7526F0ABEF51BBC4E60D91E78EC73499D3A36A608E3ACFAF909AA010C6D | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/SV_016_Apprentice.png | 6084881 | B93E54A3C12B9108112E528A95B83B7BA64BECF6677AE7D1CA5FDCDF216E17FF | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/SV_017_Master.png | 1537029 | 3065F17DB432A3DDAA3D1D822C5DA4788FCD7BB5B50F58FC1CE4BCEF5A2FCFC2 | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/SV_018_Coachman.png | 6403212 | 8A9A40D7172D9B0C2DE856A149593C2F679EE5D296EFDE104F80AE529914222F | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/SV_019_Handler.png | 5539360 | 571EC1D448980C0729705F293F53964B502653512E90EE97A8A449534E4B9AA2 | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/SV_020_Knight.png | 7921704 | 3D6D92FF0CEF730729E6FE6051BC0B65E3AD794D1795DEC7302D64C04AEA085B | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/SV_021_Knight.png | 1631459 | 04AF274B9DF870A8D9DCA0110064924E8A8C3BABB58E2DC8A54FE549421A1D3C | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/SV_022_Ghost.png | 8849733 | 92CC2F6E448C02F60BF068400592A1BEB16262A1537A30F53958BDD5254B91CC | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/SV_023_Soldier.png | 6565997 | 2129DA120BAD76E566CA9D787AA8E88B34F81112C34E43CF35A0D2FE28D96E9E | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/SV_024_Captain.png | 6408443 | 03D4B7D84640204F009E2DE6BA5F864E8AAB98DD6A8F79AB071E43653C9DEF0C | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/SV_025_Peasant.png | 1565630 | 5CBCD505C0D46D74BD904208350FAA71855566953AE35C8F4080C2610BFB7BE5 | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/SV_026_Torch_Bearing_Villager.png | 7353417 | 434CE6A4E8BDC954EA03781509932B511CC2719D14539397A3D9D54DD21A7D42 | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/SV_027_Innkeeper.png | 6381122 | E66B617B1D23194A57B77470E447FC63140E46FC4B124A5122BD83A75440E4E5 | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/SV_028_Dawn.png | 9847342 | 3EF7EF52F662B07AC22A86AB8E919217C97382212D40A21BACB441B2FFB0B36F | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/SV_029_Camp.png | 7543586 | ABB41D8799149D2E0A86685B2F2297EC4208ACDB2B234D059A3FA45ED9E0C54C | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/36_Apothecary_Na’sira_The_Old_Herbal_Dispensary.jpg | 886594 | CB0002846852377B32C40108546A5D75E8C7A77069C14A3736B7CC99C4C77A1E | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/SV_030_Rangers.png | 1794907 | E565BE5B16C683194638E2AB2F8D99AE88101AFADA808FD142BC247B4CD494CC | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/38_Goran_Blacksmith.jpg.jpg | 392307 | 1E6BB042F2761855DCB07DC28CD63CC5E8E8E756FC247803B84E07E376066BB4 | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/39_Maren_Guard_Captain.jpg | 438700 | 63A313F729325741EE1EA62E459C3D1FEC74A783B36539EF5B51AC4C1CD810E7 | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/SV_031_Vaelan.png | 6870339 | 19FF66B6728EAE73C61DEF6870997B4AD82A820ECB5F2F14614238D7433031AF | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/SV_032_Courier.png | 7569243 | 55A2C5DA39D3AE47CF64F5B69B3FD3A0A3543907B31DE9F2087714964EB7A9E7 | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/SV_033_Herbalist.png | 8821049 | 5DAA71F3B3798743F89E4C484848ADF5954B3CDE09CFF135CD2EECEF500E3CD2 | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/42_Mountain_Trapper.jpg | 483383 | AD25B52A2C17299F9C3839A3A0E521E8536B53664202721305C07D47592B5CA9 | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/43_Mud_Market_Vendor.jpg | 466515 | 64B329714A1E226A41D9730056F731BF18040CE3FA140DD4F91DCEF0324329C3 | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/44_Ghost_Captain_Alistair.jpg | 471065 | 22343EC93A81541F05098E2807B8C38A64478154870774D8FDB2952A6C998455 | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/45_Spectral_Archer.jpg | 402844 | 8FBAB18827607DF40455C2EAB2B57EEF5CF3BC17836AB677EC51C0B4B584FB63 | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/45b_Spectral_Elf_Captain.jpg | 803730 | 878EE7153FBAA0608A5309737DC2031D1336BD7D9D822900FB109ED7892237D6 | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/46_Spectral_Tracker.jpg | 426748 | C9703934C3851550A2ADF18563E4681348145FE3B68E92649FABD3F91C008A91 | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/47_Milo_Servant.jpg | 404550 | 57504B6572FA2BD3E8285FAC65DAC464CD9482E2A0B8A6BBE8E42E63BF6C1310 | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/48_Blood_Sworn_Sentinel.jpg | 485774 | 2D683450BE8E9533DD2D7226A8D3189DE73F6EE9E3F4CF14F7A45912D882087E | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/SV_034_Keeper.png | 7538389 | 20B3850CA58D4EC58A98D74EAFA5EAA57B32576F2B2535EC36BCD54542788BCD | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/SV_035_Aglasi.png | 7032736 | 0A0691DE0D8F483BC2A5BE66D3A8B20DCE1E3733800AABDB12016AC843DEED2F | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/SV_036_Fisherman.png | 7681385 | 54C85B65F7882780BC28CE45A6EF8F306415B38F407FC969E58ADFC00602A392 | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/SV_037_Malakor.png | 1818932 | E177D6E9C558AE187C4ADB8B98BBD2147EBF6F6FE992B23E9E9B02EC16D93806 | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/52_Ash_Ghost_Remnant.jpg | 968607 | 2BBBD3A1AD742C909D134707032C800A397A58BC50BF8403F76A22470BCA317D | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/SV_038_Scavenger.png | 1567941 | C7FF4D1A85A6E4FC5D095055BFF58D967A8FEAA1452964F119AFBFE872A4A6CB | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/SV_039_Dfa.png | 828156 | 7736016B20BCA42FC6CA909447603FEC32F910AF9DA4098B3D22FB689EEC7DE2 | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/SV_040_Priest.png | 858704 | 823B2C63A3658BAA910F4D78860F16E4F677B3FAD35AC0DEC434B7F0CDCC0ECD | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/56_Dr_Sera_Noll_DFA_Physician.jpg | 954689 | 7C5D3A7B71A73D012E8AFD94DEE5022F91323289EE93158F7A80B1B1455874D8 | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/57_Master_Sava_Rell_Lantern_Bearer.jpg | 826639 | 75D19067D8200C8BBFBF2D0C03C40AB97DCFD1C7E1695848B96ABD6E8DCC8AAC | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/SV_041_Dask.png | 653964 | E900CA1404EB30A5688CB40B822B59B04B9204E83D5EE730BF464BF84C0887A3 | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/59_Mara_Quist_DFA_Forewoman.jpg | 622391 | ABC98F3D0A109D08EB8FC57147123DC36B82CB5C89C68BA151D43E7DECC34B4B | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/SV_042_Guard.png | 6480699 | 8FF32A57AF95449823ED35A15ACF45B505A2E71B68F451FFEA533FD70C65EFB4 | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/60_Damon_The_Initiate.jpg | 212743 | 2541B72B1276A43611A726966EB8927BED019B9BE11678F2A499C35A8D56C102 | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/61_Pellin_Quade_DFA_Gnome_Engineer.jpg | 985071 | 1C15B462110351A323DE1612F7C556452B84591B19C59E9FF5579ADD8857119B | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/SV_043_Miner.png | 664551 | 4940A1176D1474F82178D2CF2EFBE21B1D10E4282C61378DD7697B554C012EEE | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/SV_044_Lampwright.png | 697571 | 840AB0BDC6CFE22E546C63BF61E568CF19FC092FAF32F25592000C9C58B65C65 | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/SV_045_Keeper.png | 613366 | 81946CE6A362A7965B9D3C1273233A59B1E1B63C282162BEB0D077E19AA19728 | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/SV_046_Ranger.png | 681842 | 1798278CF5C2A4FB35AA07DEA6CA41FFF865C83BC3D2962DC53DBBEC951156A7 | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/SV_047_Voss.png | 705994 | 4F26692B6342F0C8A1457E031FA3851D313C7D6C9434B99E4981FECAD8FA0D9D | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/SV_048_Vey.png | 746394 | 9452913A6BE4427CE2E35206567E442BEA67798B30FEC526DE9BDE7E801C4681 | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/SV_049_Holt.png | 719744 | FFF70A895C398ACD4B8B2E6881B7685B032CC0A89DA0B3929DF4DB02DA2FD33E | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/SV_050_Vale.png | 715347 | 885501CA6093BF61FD504FD383130F63E6D15062420325BD9FBE93D8E78489C0 | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/SV_051_Vane.png | 5835917 | BF2EA664DCE0E3EFE3FC34741D97E94BC4060AD20A6F44291B2BB9335DEC1695 | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/SV_052_Orrow.png | 705795 | 6610A00B9CD97783D584E2DFE37FAE9B7FC5AB919728A75EECC1BFE5BC288F36 | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/SV_053_Cole.png | 689366 | 89705B4517FA432876AB937F97942358DD5E6592A8AE3E17344000A5DEC0A6CA | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/SV_054_Lorn.png | 793863 | 86D232B69E12775FC8C019D4AA4A499A91420633A7DDDACDC8E5E34109A316C2 | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/SV_055_Voss.png | 788593 | 6C45392C05BBEBC36431FC03ABE223BF6497414CA323B775347FD92E74EEBD2E | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/SV_056_Leader.png | 706726 | 319EF393D2628A5C8ADD16B37E7D172AC36D1AA51FD3610C784EB329FB1E19E7 | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/SV_057_Sentinel.png | 797895 | 2E692888C6259F39933B583CFC1EECEE4A819E29654BDB27817C4E98D1AE7C3A | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/7_Scout_Branoc_Thorn.jpg | 900071 | BA249EE6BE1E34B402FA28D24D2B5C1A78514E854888EBE1799E1265B822F16B | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/SV_058_Hound.png | 6534999 | 6623D5F5BDFC602451C8DD399FAE8D550533462B20A517CD5EE8A4AD42679887 | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/SV_059_Sentinel.png | 7497289 | FD769B0F7CD81808C3DACC13DB19AF19AC2403EDF74E40BECBFCF75D11B1861E | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/SV_060_SV_060_Relic_Calculating_Skull.png | 772154 | 4C76EC207E5BC28B053B8260581297E014D20A6DF42FCB5DFD3CDA44E3E98DD5 | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/SV_061_SV_061_Relic_Fossilized_Thought.png | 756712 | 5B88840B111A11BF9CC87ABCD47FCCBABD1CDAEAB794832E4DCDF85A0006C0C0 | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/SV_062_SV_062_Relic_Sanguine_Map.png | 939551 | 99EDFD399CA6B1D36C04FA94F4E21A6CD4D8D7006CE137FF525BA4A4CFE1C55A | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/SV_063_Relic_Talisman_Of_The_Beyond.png | 767486 | B2BBD40B4EB46A661C0973B865E0F1610CF1D294E8602DC9DD660A3F8C44F8B5 | token-image | current-token-assets | no | |
| dump/npc-tokens-workspace/tokens/SV_064_SV_064_Relic_Thornes_Fog_Recorder.png | 755310 | B3C5D533FF44C0A0A772399FB832641A67E1320A698DCA274CAD13269BF725B0 | token-image | current-token-assets | no | |

## Source families and duplicate analysis

| Source family | Files | Relationship | Preferred source | Evidence | Outcome |
| --- | ---: | --- | --- | --- | --- |
| arcade-adventure-corpus | 5 | aggregation, evaluation, and segmented critical review | Segmented critical evaluations for routing; aggregation retained as source variant. | Filename, headings, full-text comparison, SHA-256 | 91 retained concepts represented by adventure records; rejected concepts are not active catalog records. |
| current-token-assets | 86 | distinct binary assets | Each supplied binary is independently inventoried and linked. | Filename, visual contact-sheet review, dimensions, SHA-256 | 86 asset records linked to 85 subjects; bytes preserved; files renamed and grouped semantically. |
| dofa-oakhaven-adventures | 6 | aggregation, subset evaluation, and expansion | The DFA-adventure aggregation for complete prose; subset evaluations for routing and correction. | Titles, premises, numbered sections, full-text comparison, SHA-256 | 91 retained DFA records plus 22 additional Oakhaven concepts; overlapping concepts retained as source variants. |
| five-nights-horror | 2 | origin, evaluation, and developed rewrite | Evaluated three-night structure, reconciled against operator identity rulings. | Headings, scenes, NPC rosters, full-text comparison, SHA-256 | One campaign and three ordered campaign-chapter records. |
| governance-lore | 4 | independent overlap and maintained authority | Resolve per subject using core lore and operator rulings. | Subject-by-subject comparison and explicit source hierarchy. | Preserved as four manuscripts; stronger core lore routed into foundational draft records; weaker backstory/comparison claims remain supporting evidence. |
| hemingway-setting-source | 1 | overlapping prose source | Retain as an independent supporting manuscript. | Full-text comparison and SHA-256 | Preserved and reverse-linked to the matching locations, factions, item, concept, event, and NPC. |
| npc-bestiary-prepared-source | 1 | editorial synthesis | Prepared synthesis plus cited higher-authority sources. | Entity and token reconciliation, visual audit, operator rulings. | Preserved as a source manuscript and routed to 149 NPCs, 44 creatures, Gar De Shah's deity record, 8 items, related records, and 86 assets where applicable. |
| scourge-blackwood-basin | 2 | origin, evaluation, and alternate development | Original and evaluation compared as variants. | Campaign premise, structure, participants, locations, SHA-256 | Retained as a compressed two-session alternate of the reconciled three-chapter campaign. |
| traditional-adventure-corpus | 2 | evaluation and critical review | Critical evaluation for routing; evaluated source retained as origin variant. | Stable one-shot number, title, premise, full-text comparison, SHA-256 | 10 numbered concepts reconciled into 10 adventure records. |

- Exact checksum duplicate groups: 0.
- No exact byte-for-byte duplicates were found among the 109 inputs.

## Adventure candidate registry

| Candidate | Titles and aliases | Premise/objective | Locations and entities | Source files | Existing candidate IDs | Resolution |
| --- | --- | --- | --- | --- | --- | --- |
| arcade-one-shots | Retained concepts from `One-Shot 001` through `One-Shot 100`; alternate titles retained as aliases | Arcade-inspired tactical one-shot concepts | Source-extracted setting locations and matched participants | Five arcade manuscripts | `adventure.severed-valleys.arcade-*` | 91 records; rejected concepts are excluded from the active catalog. |
| traditional-one-shots | Ten named level-3 concepts | Grounded traditional combat, investigation, and dungeon one-shots | Source-extracted setting locations and matched participants | Two traditional manuscripts | `adventure.severed-valleys.traditional-*` | 10 records; origin and critical rewrites merged. |
| DFA lore adventures | Retained numbered named adventures | Developed Agromancy, Snarf, DFA, Silver Stag, and community premises | Full source structure plus matched entities | `ninety-two-dfa-lore-adventures-source.md` | `adventure.severed-valleys.dfa-*` | 91 developed-draft records. |
| Oakhaven concepts | Subset evaluations and critical entries | Oakhaven village, road, wilderness, and DFA adventure material | Oakhaven and source-extracted sites | Five Oakhaven manuscripts | `adventure.severed-valleys.oakhaven-*` plus source variants on matching DFA records | 22 additional retained concepts; exact and high-confidence premise matches merged. |
| Scourge / 5 Nights | `The Scourge of Blackwood Basin`; `5 Nights of Horror`; three chapter titles | Rescue and Reliquary campaign arc | Blackwood Basin, Oakhaven, ascent, Ghost Woods, Sanguine Reliquary | Four campaign manuscripts | `adventure.severed-valleys.scourge-*` | One campaign plus three ordered chapters; two-session version retained as alternate. |

## Identity decisions and protected-source review

- Operator rulings applied: Vanya and Garrick are separate; Kaelen Vane and Warden Kharvek Draath are separate; Elara is Elias Thorne's niece; Echo Knight Leader and Echo Knight Soldier are separate; two Synod Witch-Hunter images share one NPC; Elias, Malik, and Nia are distinct; Lyra and Malakor Flame-Horn are distinct.
- Silver Stags remain independent of the Agromancers and the Shattering. Asset colocation of spectral patrols and Agromantic echoes is a browsing taxonomy, not a faction or historical merger.
- Named or socially specific actors were extracted as `npc` records. Reusable monster/stat-block types were extracted as `creature` records; this specifically places Blood-Sworn Sentinel and Ash-Ghost Remnant under creatures.
- `Professor Covy Hale` is the operator-confirmed correct name, and her stable-ID references were corrected throughout the catalog.
- `Captain Vaelan` was retained as a legacy filename alias of `Captain Vaelen`.
- Adventure-only placeholders such as “local residents,” “chosen wielder,” or “rival expedition leader” remain source roles rather than being inflated into persistent world entities.
- No normalized NPC title or alias is shared by two records.
- Decision log created: `docs/logs/canon-decisions/decision-20260809-npc-token-identity-and-grouping.md`.

## Outcomes

| Source path | Classification | Contribution type | Stable IDs | Final paths | Transformation | Source locators | Outcome |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `docs/main-lore-docs/governance-and-lore/*.md` | maintained lore and supporting sources | content-preserving normalization and extraction | foundational location, faction, concept, deity, event, story, creature, item, and NPC IDs | `manuscripts/sources/lore/*.md`; `catalog/{locations,factions,concepts,deities,events,stories,creatures,items,npcs}/*.yaml` | Added manuscript front matter, relocated prose, extracted subject records | Original heading anchors retained in source references | processed |
| `docs/main-lore-docs/adventure-lists/*.md` | adventure sources and evaluations | origin, rewrite, expansion, or alternate variants | 228 adventure IDs plus linked NPC, creature, deity, faction, item, concept, event, and location IDs | `manuscripts/sources/adventures/*.md`; `catalog/adventures/*.yaml` | Added manuscript front matter, relocated prose, reconciled concepts, extracted routing records | Numbered adventure/entry headings and section anchors | processed |
| `dump/npc-tokens-workspace/MASTER ASSET REGISTER_ List of NPCs & Bestiary in the Realm - PREPARED.md` | editorial synthesis | editorial synthesis and source routing | NPC, creature, deity, faction, item, relationship, and asset IDs | `manuscripts/sources/lore/npc-bestiary-lore-compilation-source.md` | Removed two absent tracker-path references, preserved applied rulings, added reverse routing | Named section and entity anchors | processed |
| `dump/npc-tokens-workspace/tokens/*` | current graphic-token assets | operator-supplied assets | 86 asset IDs linked to 85 subject IDs | `assets/tokens/<semantic-lore-group>/<subject-name>.<ext>`; `catalog/assets/*.yaml` | Descriptive rename and semantic relocation only; image bytes unchanged | Entire image plus original name/hash in provenance | processed |

## Claims and continuity review

- Objective facts extracted: core geography, organizations, identity rulings, entity roles, the Shattering's established function, the Shroud's function, and current asset-to-subject identity.
- Attributed beliefs or rumors: retained in preserved source prose unless the structured record clearly identifies the speaker and epistemic status.
- Known falsehoods or deceptions: adventure deceptions remain within adventure source/manuscript context rather than becoming general world facts.
- Uncertain or inferred claims: Damon architecture, unnamed role identities, creature sapience not established by source, and exact adventure geography remain explicitly draft or unknown.
- Conditional or alternate outcomes: all adventure outcomes remain non-canonical; the compressed two-session Scourge is an `alternate` source variant.
- Events created or updated: `event.severed-valleys.shattering` created as `draft`.
- Concepts created or updated: Agromancy, the Shroud, and the mathematical structure of consciousness created as `draft`.
- Temporary adventure state kept out of general world records: yes; no adventure outcome was promoted into persistent continuity.

## Duplicates

No exact checksum duplicates were found. Semantic reconciliation completed as follows:

- Arcade aggregate and segmented reviews merged by stable one-shot number.
- Traditional evaluations merged by stable one-shot number and premise.
- DFA and Oakhaven material merged by exact title plus high-confidence premise matches; reused Oakhaven numbers alone were not treated as identity.
- Campaign sources reconciled into one campaign and three ordered chapters; compressed Scourge material retained as an alternate.
- Entity aliases were normalized and audited; no two NPC records share a normalized title or alias.
- The two Witch-Hunter images are the only two-assets/one-subject case. Echo Knight images attach to two separate NPCs.

## Canon and continuity review

- Canon records considered: none existed at batch start.
- Draft or disputed material considered: all scoped source documents.
- Continuity-conflict records created or updated: none; identified identity and Silver Stag/Agromancer conflicts were resolved by explicit operator rulings and the supplied source hierarchy.
- Canon-decision logs created: `decision-20260809-npc-token-identity-and-grouping` and the post-ingestion `decision-20260809-deity-record-model-and-classifications`.
- Operator decisions still required: none for this ingestion. Future canon promotion, publication, runtime assignment, or mechanics reconciliation requires separate authority.
- Canon impact: all 704 catalog records and all 23 manuscripts remain `draft`; no automatic promotion occurred.

## Retrospective reconciliation

- Source families rechecked: all nine families reconciled after record and asset creation.
- Candidate identities rechecked: normalized NPC title/alias collision audit returned zero collisions; 85 token subjects resolve to 80 NPC/creature records and 5 item records.
- Earlier draft records revisited: the catalog contained no YAML records at batch start; all records created in this batch were included in the retrospective pass.
- Chronology and relationships rechecked: the Shattering remains undated; Elara family, Vanya ownership, and Garrick service relationships resolve bidirectionally where required.
- Adventure stage gates rechecked: 132 records are `outline`; 96 are `developed-draft`; none claim runnable, playtested, or publication-ready status.
- Corpus coverage result: all 109 inventory inputs are assigned to 23 manuscripts or 86 asset records; no input is unassigned and no processed payload remains in `dump/`.

## Unresolved items

- No unresolved ingestion item remains.
- Product, intended games, runtime, publication, handoff, and consumer assignments remain `None`.
- No mechanics/stat-block equivalence was asserted from SRD comparison names; those comparisons remain notes only.

## Validation

- [x] Every payload file has path, size, SHA-256, and initial classification.
- [x] Exact checksum duplicates were reviewed.
- [x] Exact and semantic near duplicates were reviewed.
- [x] Every adventure candidate has an identity outcome.
- [x] Protected-source comparison is complete.
- [x] Record schemas and taxonomy pass.
- [x] Manuscript front matter passes.
- [x] Stable IDs and references resolve.
- [x] Canon index contains each record exactly once.
- [x] Location index contains every location exactly once.
- [x] Source references and contribution types are recorded.
- [x] Status and adventure development stage are accurate.
- [x] Truth, belief, rumor, uncertainty, and conditions remain distinct.
- [x] Retrospective reconciliation is complete for the scope.
- [x] No processed file remains in dump.
- [x] Applicable assets use Git LFS. No token in this batch was individually assigned to LFS; the repository policy permits small web-ready tokens to remain ordinary Git objects.

## Operator review gate

- Pilot or bulk phase: operator-authorized full bulk ingestion.
- Review requested: after complete validated draft ingestion.
- Approval required before next phase: canon promotion, publication, Foundry export, or Git operations.
- Operator response: full ingestion authorized; no backup creation needed.

## Git evidence

- Starting branch and commit: `main` at `860da8725cf46b365dd7f7c8e68be5b94e427b52`.
- Ending branch and commit: `main` at `860da8725cf46b365dd7f7c8e68be5b94e427b52`; no Git commit was authorized or created.
- Worktree status before: dirty working tree containing the prepared architecture and scoped source intake.
- Worktree status after: dirty with 782 reported paths (45 modified, 1 deleted, and 736 untracked), comprising the pre-existing worktree plus this uncommitted ingestion output; no file is staged.
- Commits created: none.
- Remote operations: none.

### Starting worktree status

 M .gitignore
 M README.md
 M catalog/README.md
 M docs/GOVERNANCE_AND_ORGANIZATIONAL_PROCESS.md
 M docs/README.md
 M docs/architecture/CANON_DISCOVERY_PROTOCOL.md
 M docs/architecture/CONTENT_MODEL.md
 M docs/architecture/EDITORIAL_STATUS.md
 M docs/architecture/IDS_AND_FILENAMES.md
 M docs/architecture/LOCATION_AWARENESS.md
 M docs/architecture/RELATIONSHIPS_AND_REFERENCES.md
 M docs/guides/AGENT_CANON_CHECKLIST.md
 M docs/guides/CONTENT_CURATOR_GUIDE.md
 M docs/guides/DUMP_AND_INGESTION_WORKFLOW.md
 M docs/logs/canon-decisions/README.md
 M docs/logs/continuity-conflicts/README.md
 M docs/logs/ingestion/README.md
 D "docs/writing/RPG Dev Life Cycle - Narrative Concept Development for a TTRPG.md"
 M dump/README.md
 M indexes/README.md
 M indexes/canon-index.yaml
 M indexes/location-index.yaml
 M ingest-records/README.md
 M manuscripts/README.md
 M schemas/README.md
 M schemas/adventure.schema.json
 M schemas/asset.schema.json
 M schemas/common.schema.json
 M schemas/creature.schema.json
 M schemas/encounter.schema.json
 M schemas/faction.schema.json
 M schemas/item.schema.json
 M schemas/location.schema.json
 M schemas/npc.schema.json
 M schemas/relationship.schema.json
 M schemas/story.schema.json
 M schemas/taxonomy.yaml
 M templates/asset.yaml
 M templates/canon-decision.md
 M templates/continuity-conflict.md
 M templates/generic-record.yaml
 M templates/ingestion-record.md
 M templates/location.yaml
 M templates/manuscript.md
 M templates/npc.yaml
 M templates/relationship.yaml
?? catalog/concepts/
?? catalog/events/
?? docs/architecture/ADVENTURE_INFORMATION_MODEL.md
?? docs/guides/ADVENTURE_INGESTION_AND_RECONCILIATION_PROTOCOL.md
?? docs/main-lore-docs/
?? docs/reports/
?? dump/npc-tokens-workspace/
?? requirements-validation.txt
?? schemas/canon-index.schema.json
?? schemas/concept.schema.json
?? schemas/event.schema.json
?? schemas/ingestion-front-matter.schema.json
?? schemas/location-index.schema.json
?? schemas/manuscript-front-matter.schema.json
?? templates/README.md
?? templates/adventure.yaml
?? templates/concept.yaml
?? templates/creature.yaml
?? templates/encounter.yaml
?? templates/event.yaml
?? templates/faction.yaml
?? templates/item.yaml
?? templates/story.yaml
?? tools/
