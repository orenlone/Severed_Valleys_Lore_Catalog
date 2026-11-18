# Lore Extraction and Distribution Architecture Audit

Audit date: 2026-08-04  
Repository: `Severed_Valleys_Lore_Catalog`  
World: `severed-valleys`  
Scope: read-only architecture audit plus this new report; no lore ingestion or canon action

## Evidence-classification convention

Every material conclusion in this report uses one of the classifications required by the assignment:

- **Directly established** — expressly stated or structurally enforced by the repository.
- **Strongly implied** — supported by several compatible rules, but not stated as one complete rule.
- **Permitted but not specified** — the structures can hold the information, but the editorial procedure is not defined.
- **Conflict** — repository sources are incompatible or one structure expects a concept another structure does not provide.
- **Unknown** — the repository does not provide enough evidence. The required wording is used where appropriate: **I did not find evidence supporting that rule.**
- **Recommendation** — a proposed response to an established gap, not current architecture and not approved canon or governance.

Abbreviated evidence references used in the matrix are: **[GOV]** `docs/GOVERNANCE_AND_ORGANIZATIONAL_PROCESS.md`; **[CM]** `docs/architecture/CONTENT_MODEL.md`; **[DISC]** `docs/architecture/CANON_DISCOVERY_PROTOCOL.md`; **[STAT]** `docs/architecture/EDITORIAL_STATUS.md`; **[ID]** `docs/architecture/IDS_AND_FILENAMES.md`; **[REL]** `docs/architecture/RELATIONSHIPS_AND_REFERENCES.md`; **[LOC]** `docs/architecture/LOCATION_AWARENESS.md`; **[ASSET]** `docs/architecture/ASSET_POLICY.md`; **[CUR]** `docs/guides/CONTENT_CURATOR_GUIDE.md`; **[ING]** `docs/guides/DUMP_AND_INGESTION_WORKFLOW.md`; **[CHECK]** `docs/guides/AGENT_CANON_CHECKLIST.md`; **[COMMON]** `schemas/common.schema.json`; **[TYPE]** the applicable type schema; **[TAX]** `schemas/taxonomy.yaml`; **[TPL]** the applicable template; **[IDX]** the two maintained indexes; **[LOG]** the ingestion, conflict, and decision templates and folder instructions.

## 1. Executive summary

**Finding — Strongly implied:** The repository already contains a coherent foundational distribution architecture. It is not an empty shell and should not be redesigned from first principles. Taken together, the governance, content model, ingestion guide, relationship rules, location rules, indexes, schemas, and templates establish this basic model:

```text
heterogeneous source document
  -> dated intake batch and inventory
  -> duplicate/canon search and classification
  -> one or more complementary maintained representations
       - substantial prose in manuscripts
       - reusable facts and routing in typed YAML records
       - material multi-entity facts in relationship records
       - binaries plus asset metadata in assets/asset records
  -> explicit dependencies, ordinary associations, and geography
  -> canon and location routing indexes
  -> ingestion provenance and unresolved-conflict records
  -> operator canon decisions when required
  -> reproducible derived output, never a new source of lore authority
```

Evidence: [GOV] sections 3–18; [CM] in full; [ING] “Processing sequence”; [REL] “Relationship records” and “Dependency rule”; [LOC] “Required location fields” and “Reading location context”; [IDX].

**Finding — Directly established:** The three major representations are complementary, not three mandatory documents for every subject. A single adventure normally needs one structured adventure record and one linked runnable manuscript; reusable world facts are routed to the existing entity/relationship records they actually govern, and Foundry material remains derived output or asset references. The architecture does not require an “internal dossier,” a DM adventure, and a Foundry specification as three permanent prose files. [CM] “Three representations,” “Catalog records,” “Manuscripts,” and “Derived output”; `manuscripts/README.md`; `exports/README.md`.

**Finding — Directly established:** Authority, record-level editorial status, stable identity, non-silent conflict handling, index integrity, relationship/dependency distinction, location ancestry, asset provenance, batch inventory/checksums/outcomes, and the publication boundary are already well defined. [AGENTS], [GOV], [STAT], [ID], [REL], [LOC], [ASSET], [ING], [LOG].

**Finding — Strongly implied:** The placement rules are distributed across multiple documents. An ingestion agent must combine at least the content model, ingestion workflow, relationship rules, location rules, canon discovery protocol, schemas, taxonomy, and templates. No single existing document gives a field-by-field decision procedure for a complex source containing adventure structure, facts, rumors, branches, and overlaps. [CM], [ING], [REL], [LOC], [DISC], [COMMON], [TYPE], [TAX], [TPL].

**Finding — Permitted but not specified:** Broad type objects let the current schemas accept substantial NPC, creature, location, story, adventure, encounter, and item content, but several schemas do not structurally define their inner fields. In particular, `adventure.schema.json`, `story.schema.json`, `encounter.schema.json`, and `item.schema.json` accept named objects without defining a preservation or editorial contract. This is flexibility, not a complete production specification. The schema README itself warns that schemas validate structure and do not decide canon.

**Finding — Unknown/gap:** The current system is not yet sufficiently specified for reliable, repeatable bulk ingestion of the source corpus without additional operator-approved decisions. The principal gaps are:

1. no authoritative finished-adventure information model covering seed maturity, runnable structure, search/product grouping, reusable lore links, 5e preparation data, and later snapshot/Foundry derivation;
2. no structured statement-level truth model for rumor, lie, mistaken belief, propaganda, unreliable narration, temporal truth, or alternate/conditional outcomes;
3. no bulk entity-resolution and corpus-reconciliation procedure for aliases, near duplicates, candidate matches, late discoveries, and reopening earlier work;
4. provenance is strong at file/batch level but does not consistently identify which source supplied which field or whether a claim was stated versus inferred; manuscript front matter has no provenance block;
5. event identifiers are referenced by schemas/templates while `event` is not a record type, schema, or catalog folder;
6. some important lore classes—world history, cosmology, cultural practices, and terminology—have no explicitly assigned typed destination beyond the broad `story` record and manuscripts;
7. relationship vocabulary is not schema-enforced and one example uses `membership` while the taxonomy specifies `member-of`;
8. record-level editorial status does not distinguish adventure development maturity from canon authority;
9. the current single collection does not define campaign/product grouping or the query facets needed to select related adventures by region, faction, level, duration, or use case.

Evidence for each gap is developed in sections 6–14 and 18–19.

**Determination:** The foundational extraction/distribution architecture is substantially designed, but the production ingestion contract is incomplete. A generic synthesis document should not be added yet because it would either repeat existing governance or silently decide the unresolved adventure, truth-status, provenance, and corpus-reconciliation questions. The next appropriate design action is the operator-approved adventure schema/protocol requested for this catalog, followed by an agent-neutral bulk extraction and reconciliation procedure. Those are recommendations, not changes made by this audit.

Although the supplied assignment names Antigravity with Gemini, this report evaluates the architecture for any ingestion agent. Current operator direction is that Codex will supervise and ultimately perform ingestion; Gemini’s audit material is diagnostic and read-only, not authority.

## 2. Repository revision inspected

- Repository root: `C:\Users\david\Agro_Repos_General\Severed_Valleys_Lore_Catalog`
- Branch: `main`
- HEAD inspected: `860da8725cf46b365dd7f7c8e68be5b94e427b52`
- HEAD subject: `Establish Severed Valleys lore catalog identity`
- Upstream state at baseline: `main...origin/main`
- Applicable agent instruction files found: root `AGENTS.md` only.

The worktree was not clean before this audit. The preserved baseline contained:

```text
 D "docs/writing/RPG Dev Life Cycle - Narrative Concept Development for a TTRPG.md"
?? "docs/Catalog File Tree - August 5, 2026.txt"
?? docs/Foundry_Snapshot.txt
```

The tracked deletion was performed before this audit at the operator’s explicit request and the deleted document was excluded from audit evidence as instructed. The two untracked files were treated as operator-owned material and were not edited. This audit adds only the report named in the assignment. No staging, commit, push, remote operation, or Git configuration change was made.

## 3. Complete evidence inventory

The inventory includes every existing repository file found to materially govern extraction, placement, authority, provenance, discovery, validation, or derived output. Empty `.gitkeep` files are folder-preservation markers, not governing evidence.

| Path | Role | Relevant sections / definitions | Explicit rules | Encoded rules | Implications | Limitations | Conflicts |
|---|---|---|---|---|---|---|---|
| `AGENTS.md` | Enforceable repository operating instructions | “Canon authority”; “Mandatory context and canon discovery”; “Index integrity”; “Stable records and references”; “Continuity conflicts”; “Intake queue”; “Assets and Git LFS”; “Repository boundaries”; “File and Git operations” | Operator is final canon authority; status governs authority; bounded discovery and context declaration are mandatory; every record is indexed exactly once; no silent conflict resolution; dump must be processed completely | Requires the front identity block in responses and enumerates final-report/Git requirements | Governs agent behavior above ordinary guides; makes indexes and conflict escalation operational requirements | Does not define field-level extraction decisions or inner adventure structure | None found within its scope |
| `CATALOG_METADATA.md` | Repository/world identity and unassigned consumer metadata | “Meaning of `None`”; “Preserved capabilities” | `None` is an intentional unassigned value, not missing data; lore catalog remains consumer-agnostic | Fixes world and primary collection identity while product/game/runtime/publication/handoff remain `None` | Lore may later serve game, publishing, and Foundry consumers without changing authority | Does not define ingestion placement | None |
| `README.md` | Human entry point and repository map | “Authority model”; “Repository map”; “Working pipeline”; “Start here” | Operator authority and status model; outlines source-to-export pipeline and folder ownership | Routes readers to mandatory governance, schemas, and guides | Confirms architecture is intentionally layered | Overview only; not a decision procedure | None |
| `.gitattributes` | Asset storage mechanics | LFS rules for maps, audio, video, source art, editable art and lossless media | Large/source media use Git LFS; `.gitkeep` remains ordinary text | File patterns enforce LFS filters | Asset destinations have operational storage consequences | Does not establish licensing/canon | None |
| `.gitignore` | Excludes local residue and generated output | Generated exports and indexes patterns | Generated Foundry exports and generated indexes remain reproducible/non-authoritative | Ignores `exports/foundry/*` and `indexes/generated/*`, preserving `.gitkeep` | Generated products cannot be relied on as maintained lore | Does not validate export reproducibility | Compatible with [CM] and `exports/README.md` |
| `docs/README.md` | Documentation router | “Start here”; “Architecture”; “Operating guides”; “Governance records” | Identifies governing reading set and role of logs, schemas, and indexes | None beyond links | Establishes intended reading order | No extraction rules of its own | None |
| `docs/GOVERNANCE_AND_ORGANIZATIONAL_PROCESS.md` | Complete operating model | Sections 1–21, especially “Authority hierarchy,” “Organizational layers,” “Dependencies and relationships,” “Location awareness,” “Intake process,” “Creating a new record,” “Conflict handling,” “Creative and implementation handoff,” “Publication boundary,” “Validation and completion” | Defines authority hierarchy, status handling, folder roles, discovery, references, intake, validation, conflict escalation, derived handoff, and Git discipline | Requires typed records, stable IDs, index updates, provenance, location context, and schema validation | Primary architectural synthesis; source facts may distribute across complementary representations | Does not give a detailed heterogeneous-document extraction decision tree or finished-adventure contract | None material; some terminology is broader than schema enforcement |
| `docs/architecture/CONTENT_MODEL.md` | Representation and authority model | “Three representations”; “Catalog records”; “Manuscripts”; “Assets and asset records”; “Relationships”; “Canon dependencies versus related IDs”; “Derived output” | YAML records hold exact facts/routing; manuscripts hold substantial prose; assets hold binaries; representations complement rather than become disconnected duplicates; derived output is non-authoritative | None; editorial architecture | Establishes that one source may generate several linked representations without requiring several prose artifacts | Does not define which individual adventure elements must be structured | None |
| `docs/architecture/CANON_DISCOVERY_PROTOCOL.md` | Bounded lore discovery | “Sources of authority”; steps 1–8; “What to do when nothing matches”; “What to do when sources conflict”; “Maintaining the routing system” | Load routing/taxonomy, build task signature, match indexes, search sources, expand dependencies/location, close graph, declare context; escalate conflicts | Depends on maintained index fields and stable references | Avoids full-repo reads for ordinary tasks while preserving reproducible context | Does not define an initial corpus-wide survey or bulk reconciliation pass | None; scope differs from bulk-ingestion needs |
| `docs/architecture/EDITORIAL_STATUS.md` | Record-level canon lifecycle | “Status meanings”; “Promotion checklist”; “Revision rule” | Defines `draft`, `canon`, `disputed`, `deprecated`; promotion requires source/provenance, contradiction checks, relationship/location/index validation, operator authorization | Status enum is also encoded in common schema/taxonomy | Keeps unreviewed source material from silently becoming canon | Status applies to records, not individual assertions or adventure production maturity | None |
| `docs/architecture/IDS_AND_FILENAMES.md` | Stable entity/manuscript identity | “Record IDs”; “Manuscript IDs”; “Filenames”; “Duplicate names” | Three-part stable record IDs; display-name changes retain ID and old name becomes alias; duplicates are disambiguated | Common schema pattern accepts three lowercase hyphenated components; templates demonstrate IDs | Supports rename-safe references and alias-based discovery | Does not define bulk candidate matching, concealed identity, or unresolved matches | Type segment is procedurally a record type but common schema does not constrain it to taxonomy |
| `docs/architecture/LOCATION_AWARENESS.md` | Geography and spatial context | “Geography hierarchy”; “Required location fields”; “Reading location context”; “Spatial evidence”; “Runtime distinction” | Defines ancestry, contained/connected distinctions, population/story/map links, propagation and runtime/current-location distinctions | Location schema/template encode hierarchy and access arrays; location index routes ancestry | Separates permanent geography from runtime presence and supports reusable spatial context | Temporary adventure condition, rumors, and historical state are not given a complete placement procedure | Narrative hierarchy lists core levels while taxonomy additionally permits dungeon, settlement, and room; not necessarily incompatible but underexplained |
| `docs/architecture/RELATIONSHIPS_AND_REFERENCES.md` | Reference selection and first-class relations | “Reference rule”; “Inline references”; “Relationship records”; “Dependency rule”; “Broken references” | Stable IDs for references; relationship record when fact has explanation/status/history/secrecy/POV; dependencies are mandatory interpretive context; related IDs are ordinary associations | Common and relationship schemas/templates encode these links | Prevents prose duplication and supports temporal/secret/disputed relations | Does not provide a comprehensive extraction decision tree for every relationship class | Example terminology uses `membership` in one context while taxonomy uses `member-of` |
| `docs/architecture/ASSET_POLICY.md` | Binary/asset governance | “Storage”; “Binary files”; “Provenance”; “Preservation” | Store assets by purpose, use LFS, create asset records, preserve provenance and source masters, avoid destructive replacement | Asset schema/template plus `.gitattributes` support rules | Maps/media remain traceable and reusable across lore and products | Does not define rights-review workflow beyond metadata | None |
| `docs/guides/CONTENT_CURATOR_GUIDE.md` | Human/agent editorial workflow | “Before editing content”; “Adding a new entity”; “Updating canon”; “Writing summaries and keywords”; “Choosing dependencies”; “Location work”; “Finishing a change” | Search before create; use templates; set status/provenance; link sources; add relations/location/indexes; validate; report | Relies on schemas/templates and index structure | Provides ordinary record curation sequence | Does not define large-corpus pass ordering, near-duplicate matching, or adventure completeness | None |
| `docs/guides/DUMP_AND_INGESTION_WORKFLOW.md` | Intake-batch procedure | “Meaning of `dump`”; “Create a batch”; “Processing sequence”; “Git checkpoints”; “Duplicates”; “Unresolved material”; “Completion report” | Date batches; inventory paths/sizes/SHA-256; inspect/classify; search canon/duplicates; move/classify; create/update records/manuscripts/assets/relations/location/indexes; write ingestion record; validate; leave batch empty | Ingestion template encodes inventory/outcomes; Git checks provide evidence | Strong file-level traceability and a complete per-batch workflow | No corpus-survey/reconciliation phase, semantic near-duplicate method, field-level provenance, or entity-match decision state | “Move source to canonical destination” leaves exact distinction between preserved source artifact and maintained rewritten manuscript underexplained |
| `docs/guides/AGENT_CANON_CHECKLIST.md` | Compact completion checklist | Whole file | Requires startup context, duplicate/search checks, correct status, stable IDs/references, source/provenance, location/dependency/conflict/index validation | None | Useful guardrail for each change | Does not supply missing editorial decisions | None |
| `catalog/README.md` | Structured catalog ownership | Whole file | One YAML record per entity plus material relationship and asset records; every record indexed once; use schema for record type | Folder layout and schemas implement types | Primary structured truth/routing layer | Does not explain inner adventure/story/encounter content | None |
| `manuscripts/README.md` | Maintained prose ownership | Whole file | Substantial lore, dossiers, location descriptions, one-shots, campaigns, dialogue, and read-aloud belong here; manuscripts use front matter and records link supplying manuscripts | Manuscript template provides front matter | Explicitly assigns adventure prose and exact expressive material to manuscripts | No manuscript schema, source/evidence fields, or mandatory adventure sections | None |
| `assets/README.md` | Binary asset folder ownership | Whole file | Canonical binary source/delivery assets live here; maintained use gets asset metadata record | Folder plus asset schema/template | Separates binary from descriptive metadata | Does not decide whether a source image is canonical | None |
| `dump/README.md` | Intake queue ownership | Whole file | Use dated batch; queue is temporary/non-canonical; files move out after processing | Folder naming convention | Prevents dump from becoming a shadow archive | No content placement detail beyond guide link | None |
| `exports/README.md` | Derived output ownership | Whole file | Exports are reproducible delivery artifacts and never canonical authoring sources; Foundry reserved for generated/staged data | `.gitignore` keeps generated files out of maintained source | Foundry should be derived from catalog/manuscripts/assets, not a fourth lore authority | Does not define export mapping | None |
| `indexes/README.md` | Index ownership | Whole file | Canon index routes every record; location index is spatial routing; generated indexes do not replace maintained records; update index with record changes | Two YAML index shapes | Indexes deliberately repeat short routing summaries, not lore prose | No automated validation/generation contract for maintained indexes | None |
| `indexes/canon-index.yaml` | Maintained global routing view | `mandatory_context`; `records` | Declares mandatory context and one short entry per record | Repository metadata fixed; `records: []` at audit revision | Will be first bounded-discovery surface | Empty, so architecture cannot yet be tested on real records; entry schema is documented only by comments/guides | None |
| `indexes/location-index.yaml` | Maintained geography routing view | `locations` | Each location entry identifies ancestry and routing relationships | `locations: []` at audit revision | Enables location-aware expansion without reading all records | Empty; exact entry schema/validation is not defined here | None |
| `ingest-records/README.md` | Batch-provenance ownership | Whole file | One record per processed batch; preserve original names, checksums, outcomes, transformations, stable IDs, final paths, conflicts, unresolved items | Ingestion template mirrors fields | Strong source-file lineage and correction trail | Does not link individual record fields to individual source claims | None |
| `docs/logs/README.md` | Governance-evidence ownership | Whole file | Logs record conflicts, decisions, ingestion activity; logs are evidence, not lore | Folder organization | Prevents governance records from being treated as world truth | No schema for logs | None |
| `docs/logs/continuity-conflicts/README.md` | Conflict log ownership | Whole file | Preserve every claim, alert operator, never resolve without ruling | Conflict template supplies sections | Supports non-destructive contradiction handling | No structured conflict status/index | None |
| `docs/logs/canon-decisions/README.md` | Canon-ruling log ownership | Whole file | Use decision template for establish/retcon/deprecate/reconcile rulings | Decision template | Operator decision becomes traceable governance evidence | No machine-readable decision schema | None |
| `docs/logs/ingestion/README.md` | Human ingestion-summary ownership | Whole file | Major human summaries may live here; file-level batch provenance belongs in `ingest-records/` | Separates summary from operational record | Avoids competing provenance sources | Optional and unstructured | None |
| `schemas/README.md` | Schema authority limitation | Whole file | Schemas validate structure, not canon | Applies to all JSON Schemas | Prevents treating validation as editorial approval | No validation command or tool specified | None |
| `schemas/common.schema.json` | Base record contract | `$defs.record`, `$defs.provenance`, `$defs.publication`, `$defs.referenceId` | Provides shared identity, status, visibility, summaries, aliases, collections, locations, keywords/tags, dependencies, related/source manuscript/asset/conflict IDs, provenance, publication, notes | Requires core record metadata and provenance/publication; enums status/visibility; ID/reference patterns; unique arrays | Common routing and authority fields are available to every type | Provenance is record-wide; no source span, per-field citation, inference flag, or ingest-batch ID; broad extra properties are not prohibited; source path length may be restrictive for long Windows paths | `publication.intended_game` only allows `None`, consistent with metadata but not yet ready for assigned consumers |
| `schemas/npc.schema.json` | NPC structural extension | `allOf`; `identity`, `continuity`, `knowledge`, `presentation`, `mechanics` objects | Requires an `npc` object | Accepts broad category objects | Can represent rich NPC material and templates provide examples | Inner categories are not structurally defined/enforced | None |
| `schemas/creature.schema.json` | Creature structural extension | `identity`, `ecology`, `mechanics` objects | Requires a `creature` object | Broad objects accepted | Can hold identity/ecology/mechanics | No defined fields or distinction between species, unique creature, variants, lore mechanics, and game mechanics | None |
| `schemas/location.schema.json` | Location structural extension | `geography` definition; `population`, `story_links`, `maps` | Requires location object; encodes kind, parent/child/contained/connected, biomes, access | Geography kinds reference taxonomy values in practice; arrays hold structured spatial links | Strongest domain schema; supports reusable spatial routing | Population/story/map inner structures remain broad; temporal condition is not modeled | None |
| `schemas/faction.schema.json` | Faction structural extension | `identity`, `organization` objects | Requires faction object | Broad objects accepted | Can hold faction identity and organization | Membership, branches, goals, territory, and chronology not structurally defined | None |
| `schemas/story.schema.json` | Story structural extension | `story` object | Requires story object | Broad object accepted | Potentially capable of history/events/themes | No fields establish whether “story” is narrative, historical event, chronology, concept, or lore article | None |
| `schemas/adventure.schema.json` | Adventure structural extension | `adventure` object | Requires adventure object | Broad object accepted | Can accept any future adventure structure without immediate schema failure | No required identity beyond base, maturity, level, duration, session/act/scene/branch/clue/outcome, lore links, product grouping, or run-readiness | None |
| `schemas/encounter.schema.json` | Encounter structural extension | `encounter` object | Requires encounter object | Broad object accepted | Can accept encounter data | No encounter type, participants, location, objective, difficulty, setup, tactics, rewards, or adventure state contract | None |
| `schemas/item.schema.json` | Item structural extension | `item` object | Requires item object | Broad object accepted | Can accept item lore/mechanics | Identity, ownership, history, mechanics, and adventure-specific function are not structurally separated | None |
| `schemas/asset.schema.json` | Asset metadata extension | Required `file` object (`path`, `media_type`, `sha256`, byte/dimension/duration fields) and broad `usage` object | Requires file path below `assets/`, technical identity/measurements (nullable where applicable), and usage object; common provenance carries creator/source/rights | Pairs binary path/technical data with common provenance/publication metadata | Enables discoverable, reusable media | `usage` is unconstrained; no full transformation graph or rights-review state | No material conflict found |
| `schemas/relationship.schema.json` | First-class relationship contract | `relationship.subject_id`, `object_id`, `relationship_type`, `reciprocal_type`, `start_event_id`, `end_event_id`, `point_of_view_id`, `details` | Requires a relationship object with subject/object/type | Encodes direction, optional reciprocity, time-event bounds, POV, details | Can preserve relationship-specific chronology, secrecy/status via base, and explanation | `relationship_type` is an unconstrained string; event references point to a record type that does not exist | Conflicts with controlled-vocabulary intent and event-type absence |
| `schemas/taxonomy.yaml` | Controlled vocabulary and collections | `record_types`, `editorial_statuses`, `visibility_levels`, `collections`, `geography_kinds`, `relationship_types`, `biome_roles`, `intended_games` | Defines allowed terms and the sole current collection | Lists 10 record types, 4 statuses, 4 visibility levels, geography and relationship terms | Primary classification surface for agents and discovery | No event, concept, culture, cosmology, terminology, product, campaign grouping, adventure stage, or truth-status vocabulary | `member-of` differs from `membership` example; schemas do not uniformly enforce taxonomy |
| `templates/generic-record.yaml` | Base authoring example | All common fields | Demonstrates required identity, status, routing, provenance, publication, and notes | Field names align with common schema | Operational starting point for any record | Cannot guide type-specific extraction | None |
| `templates/npc.yaml` | Detailed NPC authoring example | `npc.identity`, `continuity`, `knowledge`, `presentation`, `mechanics` | Demonstrates aliases, temporal/state knowledge, public/GM/secrets, presentation and mechanics | More detailed than NPC schema | Shows intended NPC richness and separation of public/secret knowledge | Template choices are not schema-enforced and do not model false belief truth status | None |
| `templates/location.yaml` | Detailed location authoring example | `location.geography`, `population`, `story_links`, `maps` | Demonstrates hierarchy, population IDs, story/adventure/encounter/event links, map assets | Provides concrete field shapes absent from broad subobjects | Useful intended placement evidence for location-linked content | `event_ids` expects absent event type; no temporary-condition field | Conflict with taxonomy’s missing event type |
| `templates/relationship.yaml` | Relationship authoring example | Relationship direction/type/time/POV/details | Demonstrates first-class relation plus provenance/status | Aligns with relationship schema | Shows source-specific or temporal relations can be records | No controlled validation of relationship type; exact example terminology may drift | See `membership`/`member-of` conflict |
| `templates/asset.yaml` | Asset metadata authoring example | Asset identity; `file`; common provenance; `usage.subject_ids`, transformations, restrictions, and `foundry_targets`; publication | Demonstrates asset lineage, technical identity, rights, use, and delivery targeting | Aligns broadly with common and asset schema | Enables media reuse and provenance | Places `foundry_targets` under `usage`, while common publication also permits `publication.foundry_targets`; schema does not define usage internals | Minor duplicate-path ambiguity, not a direct incompatibility |
| `templates/manuscript.md` | Maintained prose front matter | Front matter: `id`, `title`, `status`, `visibility`, `collection_ids`, `subject_ids`, `canon_dependencies`, `conflict_ids` | Provides stable manuscript identity and links to governed subjects/context/conflicts | Markdown front matter, not JSON-schema validated | Makes manuscripts referential participants without turning them into catalog records | No `source_paths`, provenance, ingestion batch, aliases, assets, location IDs, or prescribed adventure structure | None |
| `templates/ingestion-record.md` | Batch inventory/outcome record | “Inventory”; “Outcomes”; “Duplicates”; “Canon and continuity review”; “Unresolved items”; “Validation”; “Git evidence” | Requires paths, bytes, SHA-256, classification, duplicate comparison, outcomes, IDs/final paths/transformations, conflict and Git evidence | Table format operationalizes [ING] | Strong file-level audit trail | No per-field/claim evidence map or formal batch ID in catalog provenance | None |
| `templates/continuity-conflict.md` | Contradiction-preservation record | “Conflict”; “Source A”; “Source B”; “Consequences”; “Possible resolutions”; “Operator ruling”; “Reconciliation checklist” | Preserve both claims, analyze consequences/options, wait for ruling, update affected files after ruling | Human-readable structured headings | Prevents destructive reconciliation | No machine-readable links/status enforcement | None |
| `templates/canon-decision.md` | Operator-ruling record | “Decision”; “Reason and intent”; “Superseded material”; “Required updates”; “Completion” | Records decision, rationale, supersession, and required follow-through | Human-readable structured headings | Traceable canon governance | No schema or automatic propagation | None |

### Evidence-inventory conclusion

**Directly established:** The files agree on the high-level authority and representation model. **Strongly implied:** Applying that model to heterogeneous source lore requires reading several files together. **Permitted but not specified:** Broad schemas make room for data that governance does not yet tell an agent how to normalize. **Conflict:** The relationship vocabulary example and missing `event` record type are the clearest structural inconsistencies. No evidence was found that an existing, separate bulk-corpus extraction specification or finished-adventure contract exists.

## 4. Existing distribution architecture

### 4.1 Source material to intake

**Mandatory; directly established.** Unprocessed material enters a dated folder directly under `dump/`. The batch is inventoried with original path/name, byte count, and SHA-256. The dump is a temporary, non-canonical queue, not a permanent archive. [AGENTS] “Intake queue”; [ING] “Create a batch” and “Processing sequence”; `dump/README.md`; `templates/ingestion-record.md`.

Preserved: original file identity, size, checksum, later outcome, transformations, and final path. Not preserved by a defined rule: a permanent untouched source copy separate from any moved/maintained manuscript. Operator authority is not needed to inventory, but promotion or conflict resolution is.

### 4.2 Intake to classification

**Mandatory; directly established.** The agent inventories and inspects each file, classifies it as record/manuscript/asset/supporting material/duplicate/unresolved, searches filenames, titles, IDs, aliases, and checksums, and compares potentially overlapping canon before creating anything. [ING] “Processing sequence” and “Duplicates”; [CUR] “Before editing content”; [DISC] steps 1–4; [ID] “Duplicate names.”

Preserved: source identity and an explicit outcome. Summarized: the intake record’s classification and rationale. Not defined: a corpus-wide source-family grouping pass, semantic near-duplicate threshold, or candidate-entity state.

### 4.3 Classification to manuscripts

**Conditional; directly established at representation level.** Substantial narrative prose—lore articles, dossiers, location descriptions, one-shots, campaigns, dialogue, and read-aloud—belongs in a maintained manuscript with stable front matter. Exact expressive wording and adventure sequence should remain there rather than be copied wholesale into YAML. [CM] “Manuscripts”; `manuscripts/README.md`; `templates/manuscript.md`.

Preserved: prose, ordering, dialogue, read-aloud, and authorial context. Summarized/referenced: catalog records link the manuscript through `source_manuscripts`; manuscript `subject_ids` and `canon_dependencies` link back to entities/context. Deliberate duplication is limited to short identifying summaries/routing data. A prose manuscript is not automatically canon; its status and the linked records’ status still govern authority.

### 4.4 Classification to structured records

**Conditional but required for reusable entities/facts; directly established at high level.** One primary YAML record represents each entity; records carry exact reusable facts, identity, aliases, summary, keywords, relationships/routing IDs, provenance, publication metadata, and type data. Existing entities are revised rather than duplicated. [CM] “Catalog records”; `catalog/README.md`; [CUR] “Adding a new entity”; [COMMON]; [TYPE]; [TPL].

Preserved: reusable structured facts and search terms. Summarized: manuscript content needed for routing/identity. Referenced: substantial prose, assets, dependencies, related records, and conflicts. Prohibited duplication: parallel entity records for the same identity and full prose copied across record/manuscript. Operator authority is required to promote to canon, resolve ambiguity, or perform continuity-changing revisions.

### 4.5 Records to relationships and dependencies

**Conditional; directly established.** Use typed fields for important type-specific meaning. Use `related_ids` for ordinary associations. Use `canon_dependencies` only when another record is mandatory to interpret the current record safely. Create a relationship record when the relation has its own explanation, status, chronology, secrecy, or point of view. [REL] in full; [CM] “Relationships” and “Canon dependencies versus related IDs”; [COMMON]; `schemas/relationship.schema.json`; `templates/relationship.yaml`.

Preserved: direction, participants, relation type, optional reciprocal type, event boundaries, point of view, details, status/visibility/provenance. Deliberate repetition is acceptable when a typed field enables direct use while a relationship record preserves relation-specific context; the record should reference the same stable IDs rather than repeat prose.

### 4.6 Records to location context

**Mandatory when spatially applicable; directly established.** Location records define stable geography, ancestry, containment, connections, access, population, story links, and map links. Other records use location IDs; runtime/current presence must not be confused with permanent residence or geographic containment. Every location also receives a location-index entry. [LOC]; `schemas/location.schema.json`; `templates/location.yaml`; [IDX].

Preserved: permanent identity, spatial hierarchy, access/connectivity, inhabitants/affiliations, story/adventure/encounter references, and map assets. Not fully defined: time-bounded historical condition and adventure-only changes.

### 4.7 Records to indexes

**Mandatory; directly established.** Every catalog record receives exactly one concise entry in `indexes/canon-index.yaml`; every location additionally receives one entry in `indexes/location-index.yaml`. Indexes are routing views, not content authorities. Every record change updates its maintained index entry in the same change. [AGENTS] “Index integrity”; [GOV] “Index integrity”; `indexes/README.md`; [IDX].

Deliberate duplication: stable ID, path, type, status, location and compact discovery terms needed for routing. Prohibited duplication: full record or manuscript content. Validation must detect missing, duplicate, or stale entries.

### 4.8 Conflicts and decisions

**Conditional and operator-gated; directly established.** Contradictory claims are preserved, logged, linked through `conflict_ids`, and reported. An agent may not silently choose or rewrite history. The operator’s ruling is recorded separately and affected records/manuscripts/indexes are reconciled afterward. [AGENTS] “Continuity conflicts”; [STAT]; [ING] “Unresolved material”; `templates/continuity-conflict.md`; `templates/canon-decision.md`; log READMEs.

Preserved: both claims, their sources, consequences, possible resolutions, operator ruling, superseded material, and reconciliation checklist. Conflict and decision logs are governance evidence, not lore by themselves.

### 4.9 Maintained sources to derived output

**Conditional; directly established.** Creative, publishing, game, and Foundry consumers read the maintained catalog/manuscript/asset layer and produce reproducible exports. Exports do not become canonical authoring sources. [CM] “Derived output”; [GOV] “Creative and implementation handoff” and “Publication boundary”; `exports/README.md`; `.gitignore`.

The architecture therefore supports a later Foundry snapshot without requiring a permanent standalone “Foundry implementation specification” for each adventure. Foundry-specific scene/actor/item/journal relationships may be derived from adventure, entity, encounter, location, and asset data once those contracts are approved.

### 4.10 Validation

**Mandatory; directly established.** Required checks include schema validation, stable/reference integrity, one canon-index entry per record, one location-index entry per location, file/path existence, location ancestry, dependency closure, conflict handling, batch outcome completeness, empty processed dump batch, and Git-state reporting. [GOV] “Validation and completion”; [ING] “Processing sequence,” “Completion report”; [CHECK]; [AGENTS] “Final response.”

The repository does not currently contain a validator program, manuscript schema, log schema, or formal index schema. Validation requirements are editorial/manual at this revision.

## 5. Distribution matrix

### 5.1 Matrix notation

The matrix applies these repository-wide rules to every row:

- **CI** — create/update exactly one canon-index entry whenever a catalog record is created or materially updated. Indexes carry only routing data. [AGENTS], [IDX]
- **LI** — create/update the location-index entry whenever a location record is created or its ancestry/routing changes. [LOC], [IDX]
- **P** — preserve record provenance (`source_paths`, source type, transformations/notes as applicable) plus the batch inventory/checksum/outcome. This is current file/record-level provenance, not field-level evidence. [COMMON], [ING], [LOG]
- **RR** — first-class relationship record. “Conditional” means required when the relation has its own explanation, status, chronology, secrecy, or point of view. [REL]
- **RID** — `related_ids`, appropriate only for an ordinary association. [REL], [COMMON]
- **DEP** — `canon_dependencies`, appropriate only when the target is mandatory to interpret the current record safely, never merely because two things are associated. [REL], [COMMON]
- **Do not promote** — source material remains `draft`, `disputed`, or otherwise non-objective until evidence review and operator authorization satisfy [STAT]. A manuscript’s sentence is not made objective canon merely by extraction.

“Structured?” asks whether a reusable fact should be extracted when accepted for maintenance; it does not authorize canon promotion. “Prose?” asks whether substantial or exact prose should remain in a linked manuscript. Each row cites the evidence supporting its placement and labels any gap.

### 5.2 People, creatures, locations, factions, and items

| Source-information type | Primary maintained representation; references | Structured? / prose? | RR, RID, DEP | Routing | Provenance, status, and promotion guard | Classification and unresolved question |
|---|---|---|---|---|---|---|
| NPC identity | One NPC record, with linked supplying manuscript(s); other records reference stable NPC ID | Yes; prose only for substantial dossier/context | RR no; RID only for ordinary associations; DEP only if identity needs context | CI; location routing only through applicable locations | P; record status governs; do not promote an unresolved identity | **Directly established** [CM][ID][COMMON][TYPE][TPL]. Exact bulk match procedure remains unspecified. |
| NPC appearance | `npc.presentation`/identity detail in NPC record; manuscript for full descriptive treatment | Yes when reusable; yes for substantial/exact prose | RR no; RID usually no; DEP only for required cultural/species context | CI on material change; no LI by itself | P; separate objective description from source viewpoint | **Permitted but not specified** [TYPE][TPL][CM]. Template suggests placement; schema does not define fields or POV handling. |
| NPC personality | NPC presentation/identity/continuity object; dossier manuscript for nuanced characterization | Conditionally structured summary; prose normally retained | RR no unless personality is source/POV-dependent relation; RID no; DEP conditional | CI; no LI | P; draft/disputed if interpretive; do not promote narrator inference as fact | **Permitted but not specified** [TYPE][TPL][CM]. No defined trait vocabulary or evidence threshold. |
| NPC motivation | NPC continuity/knowledge or other NPC object; manuscript for motives, changes, and dramatic context | Conditionally structured current motive; prose yes | RR only when motivation is a relation with status/time/secrecy; RID may link object; DEP rarely | CI; no LI unless location-dependent | P; secret motives use visibility but uncertain motives remain non-objective | **Permitted but not specified** [TYPE][TPL][STAT]. Current versus historical motive procedure is absent. |
| NPC public knowledge | `npc.knowledge.public` as demonstrated by template; linked manuscript for delivery/context | Yes if reusable; prose optional/yes for exact presentation | RR no; RID for ordinary referenced subjects; DEP if knowledge is unsafe without context | CI; no LI by itself | P; visibility may be public/player-facing; public belief is not necessarily objective truth | **Strongly implied** [TPL][COMMON][CM]. Statement truth and audience knowledge are not formally separated. |
| NPC secret knowledge | `npc.knowledge.secrets` or GM-only NPC data; linked manuscript for scene/dialogue | Yes when reusable; prose often yes | RR conditional if “knows” has secrecy/POV/history; RID otherwise; DEP when required | CI; no LI | P; `gm-only`/`internal`; never player-facing accidentally; truth still separately unresolved | **Strongly implied** [TPL][TAX][REL]. Visibility exists, but statement-level truth does not. |
| NPC false belief | NPC knowledge/belief prose in GM-only manuscript; possible broad NPC knowledge object | Structured only if a truth-status representation is approved; prose yes | RR conditional (`knows` would be misleading unless details identify belief); RID for subject; DEP to objective context may be appropriate | CI only if structured; no LI | P; must not be promoted as objective world fact even if NPC record is canon | **Unknown:** **I did not find evidence supporting a defined false-belief representation.** [TPL][COMMON][TAX]. |
| NPC alias | NPC record `aliases`; source manuscript may preserve use/context | Yes; prose only if alias history matters | RR no; RID no; DEP no | CI must include useful alias/search terms; no LI | P; alias can be maintained without creating a duplicate; uncertain identity stays unresolved | **Directly established** [ID][COMMON][DISC]. Concealed/candidate identities remain unspecified. |
| NPC current location | NPC `location_ids` and/or continuity/current-state detail; location population links may reference NPC | Yes when current state matters; prose optional | RR conditional for `located-in`/`resides-in` with time/secrecy; RID not a substitute for location field; DEP only if interpretation requires location | CI; update applicable location record and LI only if location routing/population changes | P with temporal context; do not overwrite permanent residence with an adventure-only position | **Strongly implied** [LOC][COMMON][TPL]. Exact current-location field/reciprocal-update rule is not fully defined. |
| NPC historical location | NPC continuity/manuscript plus time-bounded residence/location relationship | Yes when continuity-relevant; prose yes for history | RR normally appropriate because chronology matters; RID insufficient; DEP conditional | CI for NPC/RR/location as changed; LI only if location’s maintained routing changes | P; historical time qualifier required; not current state | **Permitted but not specified** [REL][LOC][TYPE]. Event-bound relationship fields exist, but event records do not. |
| NPC faction membership | First-class `member-of` relationship when material; NPC/faction summaries may reference it | Yes for reusable membership; prose if history/secrecy matters | RR conditional by [REL], practically preferred for secret/dated/disputed membership; RID only for ordinary association; DEP not membership by itself | CI for relation and affected routing; no automatic LI | P; relation gets own status/visibility when needed; never infer membership from appearance | **Strongly implied** [REL][TAX][TYPE]. No enforced membership field or decision procedure. |
| NPC relationship | Relationship record for material family/allegiance/rivalry/knowledge/etc.; NPC records reference relation/other NPC as needed | Yes when reusable/material; prose for nuance | RR required under [REL] triggers; RID sufficient for ordinary association; DEP only for mandatory context | CI for relationship record; LI only if spatial | P; relationship status/POV/time can differ from entity status | **Directly established at rule level** [REL][CM][TYPE]. Vocabulary completeness and field-vs-RR choices remain partly editorial. |
| Creature identity | One creature record; linked creature/lore manuscript | Yes; prose only for substantial description | RR no; RID for ordinary links; DEP for required species/cosmology context | CI; location records may reference creature populations | P; uncertain species equivalence remains draft/disputed | **Directly established** [CM][COMMON][TYPE][TAX]. Unique creature versus species/variant identity is unspecified. |
| Creature ecology | Creature `ecology`; location population/biome references; manuscript for ecosystem explanation | Yes for reusable facts; prose yes when substantial | RR conditional for predator/prey/symbiosis/control with own context; RID ordinary; DEP if ecology requires location/cosmology | CI; update location and LI only if routing/population fields change | P; separate observed ecology from rumor/inference | **Permitted but not specified** [TYPE][LOC][TPL]. Broad ecology object has no prescribed fields. |
| Creature mechanics | Creature `mechanics`; encounter/adventure references creature; manuscript may explain tactics | Yes when intended for play; prose for tactics/design notes as needed | RR no; RID/typed participants for appearances; DEP for required rules baseline if maintained | CI; no LI by itself | P; status plus intended-game currently `None`; do not treat speculative numbers as canon mechanics | **Permitted but not specified** [TYPE][COMMON][TAX]. No 5e stat-block contract or rules-version separation. |
| Location identity | One location record with aliases/summary/geography; linked location manuscript | Yes; prose for substantial description | RR no for identity; RID ordinary; DEP for required parent/world context | CI + LI | P; status governs; unresolved same-name locations remain separate candidates | **Directly established** [LOC][ID][TYPE][TPL][IDX]. |
| Location hierarchy | Location `parent_location_id`, `child_location_ids`, `contained_location_ids`; reciprocal records as applicable | Yes; prose optional | RR usually no because typed geography fields are primary; RR only for relation-specific chronology/secrecy; RID insufficient; DEP to ancestry when mandatory | CI for changed records + LI for all affected locations | P; validate reciprocal/hierarchy integrity; do not infer parentage from proximity | **Directly established** [LOC][TYPE][TPL][IDX]. Specialized kinds beyond core hierarchy are underexplained. |
| Location contents | `contained_location_ids`, population fields, map links, and typed entity relations; manuscript for descriptive inventory | Yes for stable/reusable contents; prose for detail | RR conditional (`contains`, `located-in`, ownership) when relation merits record; RID only ordinary; DEP conditional | CI; LI when spatial routing changes | P; distinguish stable contents from scene dressing/adventure state | **Strongly implied** [LOC][TYPE][TPL][REL]. Exact stable-versus-temporary threshold is not defined. |
| Location connections | `connected_location_ids` and access/route data; relationship when connection has own conditions/history | Yes; prose for route/hazards | RR conditional for `connected-to`/`travels-to` with details/status/time; RID insufficient for primary spatial connection; DEP conditional | CI + LI for affected locations | P; current/disputed routes need status/context | **Directly established at field level** [LOC][TYPE][TPL][REL]. Conditional/one-way route conventions are not fully specified. |
| Location current condition | Location record’s broad descriptive/story fields plus manuscript; related current event/adventure may be linked | Conditionally structured if general world state; prose yes when substantial | RR conditional for causal/time-bounded state; RID to related event/story/adventure; DEP when required | CI + LI only if routing/search state changes | P with effective time; status governs; avoid treating source-specific scene as permanent | **Permitted but not specified** [TYPE][LOC][CM]. No defined condition/history model. |
| Location condition during one adventure | Adventure manuscript/scene or encounter as primary; adventure record references reusable location | Usually no promotion to general location; prose yes | RR only if the consequence becomes reusable/time-bounded world state; RID/typed adventure location link; DEP if scene requires location canon | CI for adventure/encounter; LI normally no | P in adventure; outcome remains conditional until played/selected/canonized | **Strongly implied** [LOC] “Runtime distinction,” [CM][REL]. Exact state-overlay model is absent. |
| Faction identity | One faction record; linked faction manuscript | Yes; prose for dossier/history | RR no; RID ordinary; DEP for required setting context | CI; location links as applicable | P; status governs | **Directly established** [CM][COMMON][TYPE][TAX]. |
| Faction organization | Faction `organization`; manuscript for hierarchy/doctrine | Conditionally structured; prose yes when substantial | RR conditional for branches, leadership, controls/serves relations with own status; RID ordinary; DEP conditional | CI; LI if territorial location routing changes | P; time/version required for changing hierarchy | **Permitted but not specified** [TYPE][REL]. Broad object has no required organization fields. |
| Faction membership | Material `member-of` relationship plus faction/NPC summaries | Yes when reusable; prose for secrecy/history | RR conditional and preferred when membership matters; RID only ordinary; DEP no unless mandatory context | CI for relation; no LI by itself | P; relation can be secret/disputed/dated; do not promote allegation | **Strongly implied** [REL][TAX][COMMON]. Schema does not enforce reciprocal membership handling. |
| Item identity | One item record; manuscript for substantial lore; asset link for depiction | Yes; prose if history/description substantial | RR no; RID ordinary; DEP for required maker/culture/rules context | CI; location links as applicable | P; status governs | **Directly established at entity level** [CM][TYPE][COMMON]. Item inner identity fields are unspecified. |
| Item ownership | Material `owns` relationship; item/NPC/faction summary fields where useful | Yes when reusable; prose for contested/history context | RR conditional by status/time/secrecy/POV; RID ordinary only; DEP generally no | CI; LI only if ownership affects spatial routing | P; disputed/secret ownership must not be objective fact | **Strongly implied** [REL][TAX][TYPE]. No dedicated typed owner field. |
| Item history | Item manuscript/story record plus item summary; chronological relations/events when supported | Conditionally structured summary; prose yes | RR for changing owner/location/creator relations; RID ordinary; DEP to required historical context | CI for affected records; LI only spatial | P with sources/time; status per claim | **Permitted but not specified** [TYPE][CM][REL]. Event/history model is absent. |
| Item adventure function | Adventure/encounter structure and manuscript as primary; reusable item record referenced by stable ID | Structured in adventure when run-critical; prose yes for instructions | RR generally no unless the function establishes a durable relation; RID/typed item link; DEP if adventure cannot be interpreted without item record | CI for adventure/item if changed; no LI by itself | P; function is adventure context, not necessarily permanent item truth | **Strongly implied** [CM][REL][TYPE]. Adventure schema does not define item-role fields. |

### 5.3 Encounters and adventures

| Source-information type | Primary maintained representation; references | Structured? / prose? | RR, RID, DEP | Routing | Provenance, status, and promotion guard | Classification and unresolved question |
|---|---|---|---|---|---|---|
| Encounter structure | Encounter record for reusable structured identity/routing plus adventure manuscript for full runnable setup | Structured extraction should be required for reusable encounter metadata; prose retained for run text | RR for material entity relations only; RID/typed links to participants/location/adventure; DEP to required rules/location | CI for encounter; location reference may affect location record/LI if maintained | P; draft until runnable facts reviewed; game mechanics not assigned while intended game is `None` | **Permitted but not specified** [CM][TYPE][TPL]. No required setup, objective, participants, difficulty, tactics, reward, or outcome contract. |
| Adventure sequence | Adventure manuscript is primary for ordered acts/sessions/scenes; adventure record should route to it | Yes for stable ordered outline if future contract requires; prose must remain | RR not for sequence; RID to reusable entities; DEP for required canon | CI; location record links adventure where relevant, then LI if routing changes | P; development maturity must not be conflated with canon status | **Strongly implied that manuscript carries prose; permitted but unspecified structurally** [CM][manuscripts README][TYPE]. |
| Adventure scene | Adventure manuscript section; optionally encounter/location/entity records for reusable components | Structured metadata advisable but not currently required; prose yes | RR only for durable relations; RID/typed links; DEP to mandatory context | CI for adventure/encounter; location links as applicable | P; scene assertions are not all objective world facts | **Permitted but not specified** [CM][TYPE]. No scene object or identifier contract. |
| Adventure branch | Adventure manuscript is primary; structured branch/state data is currently unconstrained | Prose yes; structured extraction unsupported by a defined contract | RR no; RID to branch entities; DEP as needed | CI only through adventure record; LI only for reusable location changes | P; branches/alternate paths must not all be promoted as simultaneous canon | **Unknown:** **I did not find evidence supporting a branch representation.** Broad adventure object merely permits one. [TYPE][CM]. |
| Adventure revelation | Manuscript clue/revelation sequence; reusable revealed fact also belongs in governed entity/story record with source link | Structured when needed for running/search; prose yes | RR if revelation is a material knowledge relation; RID to subject; DEP to underlying canon | CI for adventure and any world record; LI if location routing involved | P must distinguish underlying truth from when/how PCs may learn it | **Permitted but not specified** [CM][REL][TYPE]. No clue/revelation progression contract. |
| Adventure rumor | Adventure manuscript/table as primary; optional structured knowledge/rumor representation is undefined | Prose yes; do not extract as objective fact | RR could represent attributed belief only if details make status clear; RID to subject; DEP to underlying truth when necessary | CI only if adventure/related record updated; LI normally no | P; label/visibility/context; never promote rumor merely because adventure is canon | **Unknown:** **I did not find evidence supporting a structured rumor model.** [STAT][COMMON][TAX][TPL]. |
| Adventure deception | Adventure manuscript and NPC/faction knowledge/motivation context | Prose yes; structured only with an approved truth/knowledge model | RR conditional for deceiver-target relation with POV/secrecy; RID to subjects; DEP to objective truth | CI for affected records; no LI unless spatial | P; false presented statement must stay distinct from GM truth | **Unknown:** no defined deception/false-statement representation [REL][TPL][COMMON]. |
| Adventure conditional outcome | Adventure manuscript branch/outcome section; durable consequence is proposed separately and becomes world state only by operator/process decision | Prose yes; structured outcome currently undefined | RR only after/if a durable relation/state is established; RID to affected entities; DEP to prerequisites | CI for adventure; later affected records/indexes only after selected outcome | P; conditional/alternate outcome must not be objective canon before occurrence/ruling | **Unknown:** **I did not find evidence supporting a conditional-outcome state model.** [STAT][TYPE][CM]. |

### 5.4 World information, prose, mechanics, evidence, and uncertainty

| Source-information type | Primary maintained representation; references | Structured? / prose? | RR, RID, DEP | Routing | Provenance, status, and promotion guard | Classification and unresolved question |
|---|---|---|---|---|---|---|
| World history | Substantial history manuscript; `story` and entity records summarize reusable facts | Conditionally structured; prose yes | RR for material causal/temporal/entity relations; RID ordinary; DEP to required history | CI for story/entities; LI for affected location routing | P with source/time; conflicting histories stay disputed/logged | **Permitted but not specified** [CM][TYPE][REL]. `story` is broad and “history” destination is not explicitly defined. |
| Chronological event | Manuscript/story content; relationship `start_event_id`/`end_event_id` and location `event_ids` expect an event entity | Structured extraction cannot be completed consistently; prose yes | RR may link participants/causes; RID/DEP as appropriate | No valid event record/CI rule exists; LI references are anticipated | P/status required if later modeled | **Conflict:** event IDs are structurally anticipated, but `event` is absent from taxonomy, schemas, templates, and catalog types [REL schema][location template][TAX]. |
| Cosmological fact | Substantial lore manuscript; possibly broad story record and related entity records | Conditionally structured; prose yes | RR for causes/contains/connected-to with entities; RID ordinary; DEP often appropriate for mandatory cosmology | CI if story/entity record; location impacts if spatial cosmology | P; distinguish common belief/rumor from GM truth | **Permitted but not specified** [CM][TYPE][TAX]. No cosmology/concept record type or placement rule. |
| Cultural practice | Lore/manuscript; faction/location/NPC/creature summaries where directly governed | Conditionally structured reusable summary; prose yes | RR for membership/serves/owns/etc., not for practice by default; RID to culture-bearing entities; DEP if required | CI for affected records; LI if location routing/search terms change | P; avoid universalizing one source or subgroup practice | **Permitted but not specified** [CM][TYPE][TAX]. No culture record type or editorial rule. |
| Terminology | Aliases for renamed entities; keywords/tags for discovery; manuscript/glossary-like story for substantial concepts | Yes for entity aliases/search terms; prose for definitions/history | RR no unless term relates entities; RID to governed concepts; DEP when definition mandatory | CI with aliases/keywords; LI if place alias | P; deprecated name retained as alias and/or deprecated record only under identity rules | **Strongly implied for entity names; unknown for general glossary terms** [ID][COMMON][DISC][TAX]. |
| Dialogue | Manuscript as primary exact text; NPC record may summarize voice/presentation | Usually no exact-text extraction to YAML; prose must remain | RR only for durable knowledge/relation conveyed; RID/DEP to subjects/context | CI only for referenced records; no LI by itself | P at manuscript/batch level; quoted speech is not automatically objective truth | **Directly established** [CM][manuscripts README][TPL]. Exact dialogue provenance in manuscript front matter remains weak. |
| Read-aloud prose | Adventure/location manuscript as primary exact text | No full copy into record; prose must remain | RR no; RID/DEP through manuscript front matter/subject records | CI through linked adventure/location record; LI if location route entry changes | P at manuscript/batch level; visibility must be player-safe | **Directly established** [CM][manuscripts README]. |
| GM instruction | Adventure manuscript as primary; structured run metadata only if future adventure contract defines it | Prose yes; structured conditionally | RR no unless it creates durable relation; RID/DEP to referenced rules/entities | CI for adventure; LI only if location link | P; GM-only visibility; instruction is not world fact | **Strongly implied** [CM][manuscripts README][TAX visibility]. No required DM-run format is defined. |
| Player-facing information | Player-safe manuscript/record fields with `public` or `player-facing` visibility | Structured/prose as content requires | RR may itself be player-facing only if safe; RID/DEP cannot bypass visibility | CI for records; location as applicable | P; ensure secret/GM truth is not exposed; visibility is record-level | **Directly established at record visibility level; permitted but unspecified for mixed manuscripts** [COMMON][TAX][TPL]. |
| Rules or mechanics | Type-specific `mechanics` object for NPC/creature, broad adventure/encounter/item objects, and manuscript for explanation | Structured when reusable; prose for instructions | RR generally no; RID/DEP to referenced systems/entities | CI; no LI by itself | P; current intended game is `None`; rules version/game binding is unassigned | **Permitted but not specified** [COMMON][TAX][TYPE][CATALOG_METADATA]. No general 5e mechanics or stat-block contract. |
| Asset reference | Asset record plus binary in `assets/`; consumer record uses `asset_ids`, location maps use map asset IDs | Yes; prose not required except captions/context | RR usually no; RID/`asset_ids` sufficient; DEP only if asset is mandatory interpretation evidence | CI for asset record; LI if location map routing changes | P includes source/creator/rights/transformations; status/visibility govern use | **Directly established** [ASSET][COMMON][asset schema/template][LOC]. |
| Source provenance | Base record `provenance`, `source_manuscripts`, ingestion batch record, conflicts/decisions, Git evidence | Structured required; manuscript prose is evidence destination but its front matter lacks provenance | RR no; stable links to manuscripts/assets/conflicts; DEP not provenance | CI may expose source/routing summary but not full provenance; no LI by itself | Preserve path, checksum, outcome, transforms, source notes; never erase source trail | **Directly established at file/record level; gap at field/claim level** [COMMON][ING][LOG][TPL manuscript]. |
| Contradictory claim | Both source claims preserved; continuity-conflict record; affected record `disputed` or appropriately non-canon; later canon-decision record | Structured/log handling required; source prose remains | RR may separately preserve source/POV-specific relation; RID/DEP maintained only when safe | CI status/summary updated; LI if location claim affects routing | P for both claims; operator alone rules; no silent merge | **Directly established** [AGENTS][STAT][ING][LOG]. |
| Deprecated terminology | Existing entity keeps stable ID; old name becomes alias; deprecated record/material retained when applicable | Structured alias/status required; prose if terminology history matters | RR no; RID/DEP continue stable IDs | CI updated with alias/status/search terms; LI for location alias | P; `deprecated` means retained but not current; do not create new entity solely for rename | **Directly established for entity renames** [ID][STAT][COMMON]. General non-entity terminology remains unspecified. |
| Uncertain or incomplete claim | Source-oriented manuscript/intake unresolved section; draft/disputed record only if a maintained candidate is useful; conflict log when claims conflict | Structured conditionally; prose/evidence retained | RR may carry disputed/POV relation; RID tentative only with clear status; DEP must not assert unsafe certainty | CI only for actual record; LI only when location record exists | P; `draft`/`disputed`; unresolved item reported; operator decides canon | **Directly established at status/escalation level** [STAT][ING][LOG]; candidate-match and claim-confidence representation remain unspecified. |

### 5.5 Matrix conclusion

**Directly established:** Identity, aliases, stable references, manuscript ownership of substantial prose, asset handling, conflicts, record-level statuses, location hierarchy/connections, index obligations, and the RR/RID/DEP distinction have defensible placements.

**Strongly implied:** A source passage may have non-exclusive placement: exact prose remains once in a manuscript, a concise reusable fact appears in its primary entity record, and material cross-entity meaning appears in a relationship record. The linked representations refer to one another rather than repeat the passage. [CM][REL][ING]

**Permitted but not specified:** Most type-specific editorial shapes, adventure run structure, encounter completeness, history/cosmology/culture/terminology, temporal state, and source-specific field attribution.

**Unknown:** Structured treatment of rumors, lies, beliefs, propaganda, unreliable narration, branches, conditional outcomes, candidate identities, and adventure maturity. In each case, broad objects may accept invented fields, but no repository evidence authorizes one particular design.

## 6. Adventure-preservation findings

### 6.1 What is already preserved

**Directly established:** Adventure identity can be represented by a stable `adventure` record with common ID/title/aliases/summary/status/visibility/locations/keywords/tags/dependencies/related IDs/source manuscripts/assets/conflicts/provenance/publication fields. `adventure.schema.json` requires the adventure object, `taxonomy.yaml` recognizes `adventure`, and the canon index routes every record. [COMMON][TYPE][TAX][IDX]

**Directly established:** Substantial one-shot/campaign prose, dialogue, read-aloud text, and narrative structure belong in manuscripts. Therefore the current architecture does have a valid place that can preserve acts, scene order, branches, revelations, GM instructions, dialogue, optional events, fail states, and exact wording without fragmenting the source into YAML. [CM] “Manuscripts”; `manuscripts/README.md`; `templates/manuscript.md`.

**Strongly implied:** Reusable NPCs, creatures, locations, factions, items, encounters, relationships, and assets referenced by an adventure should not be cloned into adventure prose or parallel records. The adventure record/manuscript should reference stable IDs; world facts go to the entity they govern; adventure-only state stays with the adventure until it becomes durable world state. [CM][REL][LOC][ID].

**Directly established:** Foundry data is derived output. A permanent third prose artifact is not required. Later snapshot/export logic may derive Scenes, Actors, Items, Journals, maps, walls, lights, audio, and automation from the authoritative adventure/entity/encounter/location/asset data. [CM] “Derived output”; `exports/README.md`.

### 6.2 What is not defined

The following results distinguish “can be stored” from “has an authoritative storage contract”:

| Adventure concern | Current result | Evidence and classification |
|---|---|---|
| Identity and common routing | Defined in base record | **Directly established** [COMMON][ID][IDX] |
| Target level, party assumptions, duration, number of sessions, content warnings, tone, modes of play | Broad object can hold them, but no fields or requirements | **Permitted but not specified** [TYPE] |
| Adventure seed versus outline versus runnable/playtested/publication-ready | No field or procedure; record status is about canon authority | **Unknown:** **I did not find evidence supporting an adventure-maturity model.** [STAT][TYPE][TAX] |
| Chapter/act/session structure | Manuscript can preserve headings/order; no required convention | **Strongly implied manuscript responsibility; procedurally undefined** [CM][manuscripts README] |
| Scene identity/order/prerequisites | Manuscript can preserve; broad YAML can accept; no contract | **Permitted but not specified** [TYPE][CM] |
| Encounter order and encounter references | Encounter records exist; no adventure-to-encounter field or order rule | **Permitted but not specified** [adventure/encounter schemas] |
| Branches, alternate paths, fail states, conditional outcomes | Manuscript can preserve; no structured truth/state semantics | **Unknown** [TYPE][STAT] |
| Revelations, clue progression, rumor/deception separation | Manuscript can preserve; no field contract or truth-status model | **Unknown** [TYPE][COMMON][TAX] |
| GM instructions and read-aloud distinction | Both belong in manuscripts, but no required markup/sections | **Strongly implied placement; procedurally undefined** [CM][manuscripts README] |
| Reusable entity/world-lore links | Stable IDs, related IDs, dependencies, locations, source manuscripts support links | **Directly established at reference level** [COMMON][REL][LOC] |
| Adventure-specific entity state | Runtime distinction warns against confusing it with permanent state; no overlay/outcome object | **Strongly implied boundary; structurally/procedurally incomplete** [LOC][TYPE] |
| DM-facing run readiness | No checklist for hook, objectives, prep, key NPCs, locations, encounters, clues, branches, consequences, rewards, stat blocks, rules references, or quick-reference layout | **Unknown:** **I did not find evidence supporting a finished-adventure acceptance contract.** |
| Search and product/campaign grouping | Common fields permit location IDs, keywords, tags, related IDs, dependencies, collections; taxonomy has only one collection and no adventure facets | **Permitted but not specified** [COMMON][TAX] |
| Foundry derivation | Export boundary defined; input mapping not defined | **Directly established boundary; unknown implementation contract** [CM][exports README] |

### 6.3 Consequence for the operator’s intended catalog

**Finding — Recommendation:** The authoritative adventure design should remain a single logical catalog object, not three permanent documents:

```text
catalog/adventures/<slug>.yaml
  -> one linked runnable manuscript under manuscripts/
  -> stable references to reusable NPC/location/faction/creature/item/encounter records
  -> relationship records only where cross-entity facts deserve first-class treatment
  -> asset records for maps/art/audio
  -> later generated publishing and Foundry snapshots
```

This recommendation is consistent with the existing content model, but the exact adventure fields and acceptance rules are unapproved and must be designed after the operator confirms decisions listed in section 20. The source cache’s roughly 500 “adventure ideas” especially needs one persistent identity per adventure concept, source-variant provenance, alias/title search, development maturity separate from canon status, and a merge/extension history so repeated or expanded seeds do not become duplicate adventures.

## 7. Multi-placement and duplication findings

### 7.1 Authoritative answer by case

| Case | Intended behavior | Evidence classification |
|---|---|---|
| One entity appears in many documents/adventures | Maintain one primary entity record; retain aliases; link all supplying manuscripts and appearances by stable ID | **Directly established** [CM][ID][COMMON] |
| One fact needs structured use and prose explanation | Put concise reusable fact in the entity’s typed record and preserve substantial explanation once in a linked manuscript | **Directly established/strongly implied** [CM][catalog/manuscripts READMEs] |
| Repetition aids routing | Repeat only compact index/search/reference data; indexes are derived routing views, not authority | **Directly established** [IDX][AGENTS] |
| Same prose appears in several maintained files | Prefer one maintained prose authority and references; disconnected copies violate the content model and can drift | **Directly established principle** [CM] |
| Same fact appears in several typed fields | Allowed when each field serves a distinct query/runtime responsibility and uses the same stable identity; avoid copied prose | **Strongly implied** [CM][REL][LOC] |
| Adventure references an existing entity | Link stable ID; do not create an adventure-local duplicate entity | **Directly established** [ID][REL][CUR] |
| Adventure adds a temporary condition | Keep it in adventure/scene/encounter unless it is selected/occurs and becomes maintained world state | **Strongly implied** [LOC] “Runtime distinction”; [CM] |
| Adventure establishes durable reusable lore | Update/create the governed entity/story/relationship record with provenance and status, while the adventure manuscript preserves delivery/context | **Strongly implied** [CM][ING][REL] |
| Relation has history, secrecy, status, explanation, or POV | Create a first-class relationship record; typed summary/reference may coexist | **Directly established** [REL] |
| Ordinary association only | `related_ids` is enough; do not create a relation record solely for symmetry | **Directly established** [REL][COMMON] |
| Context is mandatory to interpret safely | Add `canon_dependencies`; ordinary co-appearance is not a dependency | **Directly established** [REL][COMMON] |
| Copies contradict | Preserve both sources, mark/link conflict, alert operator; never silently pick or average | **Directly established** [AGENTS][STAT][LOG] |
| Near-identical source files have different checksums | Compare content and classify duplicate/version relationship; checksum alone is insufficient | **Directly established that comparison is required; procedure unspecified** [ING] |

### 7.2 Authority when representations overlap

**Directly established:** Authority is not “whichever file has more prose.” Catalog records are the primary structured truth/routing records; manuscripts are maintained prose; assets are binary authorities; relationship records are first-class facts; indexes are discovery aids; ingestion/conflict/decision logs are evidence; exports are derived. Status and operator rulings determine canon authority. [GOV] “Authority hierarchy” and “Organizational layers”; [CM]; [STAT].

**Strongly implied:** If a manuscript and a catalog record disagree about the same objective reusable fact, the correct response is not to declare the record automatically right or to overwrite the manuscript. The mismatch is a continuity conflict or incomplete reconciliation requiring source/provenance review and, when material, operator direction. [AGENTS][STAT][LOG].

### 7.3 Genuine duplication gap

**Permitted but not specified:** The per-batch workflow requires duplicate comparison but does not define source-family/version relationships, semantic near-duplicate detection, or how one later source “adds to” the same adventure idea. This matters directly to the operator’s adventure-seed corpus. SHA-256 detects byte identity, not formatting variants, paraphrases, renamed seeds, or expansions. [ING] “Duplicates”; representative Oakhaven pair in section 15.

## 8. Canon and truth-status findings

### 8.1 What the system distinguishes

| Concern | Current mechanism | Result |
|---|---|---|
| Objective accepted record | `status: canon`, operator promotion checklist | **Directly established** [STAT] |
| Unapproved proposition/source extraction | `status: draft`; dump itself non-canonical | **Directly established** [STAT][ING] |
| Contradictory information | `disputed`, `conflict_ids`, conflict record, operator ruling | **Directly established** [STAT][LOG] |
| Superseded material | `deprecated`, retained history/aliases, decision record | **Directly established** [STAT][ID][LOG] |
| Public/player/GM/internal audience | record `visibility` enum; NPC template’s public/GM/secrets | **Directly established at record level** [COMMON][TAX][TPL] |
| Relation-specific secrecy/POV/time | relationship record with base visibility/status, `point_of_view_id`, start/end event IDs, details | **Directly established in structure, limited by missing event type** [REL schema] |
| Source awaiting classification | dump batch + unresolved intake outcome; no canon promotion | **Directly established** [ING] |

### 8.2 What the system does not distinguish

**Unknown:** The repository has no structured rule or field that differentiates an objectively false statement from a true secret, a rumor from propaganda, an NPC’s mistaken belief from an unreliable narrator, or one possible future from established history. **I did not find evidence supporting that rule.** [COMMON] contains status/visibility but no epistemic assertion data; [TAX] contains no truth-status vocabulary; [TPL] demonstrates public/GM/secrets but not belief truth; adventure/story schemas are broad.

**Finding — Directly established limitation:** Record `status` cannot safely solve this problem. A canon adventure can canonically contain a liar; a canon NPC record can canonically state that the NPC holds a false belief. Marking the whole record `disputed` would confuse the authority of the record with the truth of the represented statement. [STAT] defines statuses as record authority, not in-world epistemic status.

**Finding — Directly established limitation:** `visibility` also cannot solve truth status. “GM-only” means audience restriction, not “true”; “player-facing” means safe to reveal, not “false” or “rumor.” [COMMON][TAX].

**Recommendation:** Before bulk extraction, approve a lightweight claim/knowledge convention that can express at least: asserted world fact; attributed belief/rumor; known falsehood/deception; uncertain/inferred claim; temporal validity; conditional/alternate outcome; speaker/source/POV; and link to the underlying truth when known. This need not create paragraph fragments or a claim record for every sentence. It can be limited to high-risk assertions and adventure revelations. This is unapproved.

## 9. Identity and entity-resolution findings

### 9.1 Fully defined identity rules

**Directly established:** A record ID uses a stable three-part form; filenames follow stable naming conventions; display-name changes normally keep the same ID; former names become aliases; searches include IDs, titles, aliases, filenames, and relevant keywords; existing entities are updated instead of duplicated. [ID][DISC][CUR][COMMON].

### 9.2 Missing bulk-resolution rules

The following questions are not fully answered:

| Identity case | Existing support | Finding |
|---|---|---|
| Existing entity with exact stable ID | Direct lookup/update | **Directly established** [ID][DISC] |
| Renamed entity with documented equivalence | Keep ID, add alias | **Directly established** [ID] |
| Byte-identical source duplicate | SHA-256 plus outcome record | **Directly established** [ING][LOG] |
| Similar title/name, same contextual attributes | Search and inspect related canon | **Strongly implied**, but no match threshold [DISC][CUR] |
| Distinct entities with same display name | Stable IDs can disambiguate | **Permitted but not specified**; no disambiguation procedure [ID] |
| Deliberately concealed identity | Manuscript/secret relationship could hold it | **Permitted but not specified** [REL][TPL] |
| Unresolved candidate match | Intake “unresolved” can pause it | **Strongly implied**, but no persistent candidate-link structure [ING] |
| Near-duplicate adventure seed expanded later | One stable adventure identity would be appropriate | **Unknown:** no adventure-resolution/maturity/version rule [TYPE][ID] |
| Semantic duplicate source with different bytes | Human comparison required | **Procedural gap** [ING] |

**Recommendation:** A later bulk-ingestion procedure should require a non-destructive entity-resolution decision tree with outcomes such as exact existing match, alias/rename, source variant/expansion, distinct same-name entity, unresolved candidate, and new entity. It should prohibit automatic merge on name similarity. This is unapproved.

## 10. Relationship and dependency findings

### 10.1 Existing decision rule

**Directly established:**

1. Put important type-specific meaning in typed entity fields.
2. Use `related_ids` for ordinary associations.
3. Use `canon_dependencies` only for context mandatory to safe interpretation.
4. Use a relationship record if the relation has its own explanation, status, chronology, secrecy, or point of view.
5. Use stable IDs and report broken/unresolved references.

Evidence: [REL] in full; [CM] “Relationships” and “Canon dependencies versus related IDs”; [COMMON]; relationship schema/template.

### 10.2 Application to complex lore

| Relation class | Existing placement result | Classification |
|---|---|---|
| Family | RR when material, especially for history/secrecy/dispute; ordinary cross-link otherwise | **Directly established rule; editorial threshold remains contextual** [REL][TAX] |
| Faction membership/allegiance/service | `member-of`/`serves` RR when material; summaries/references may coexist | **Strongly implied** [REL][TAX] |
| Rivalry/opposition | `opposed-to` RR if material; related ID if only association | **Directly established vocabulary/rule** [TAX][REL] |
| Ownership/control | `owns`/`controls` RR when status/time/POV matters | **Directly established vocabulary/rule** [TAX][REL] |
| Residence/location | `resides-in`/`located-in`, plus typed location fields where those govern routing | **Strongly implied** [TAX][LOC][REL] |
| Knowledge | `knows` exists, but factual knowledge versus belief is not modeled | **Permitted but not specified** [TAX][REL] |
| Causation | `causes` RR for material causal claim; disputed claims can have own status/POV | **Directly established** [TAX][REL] |
| Travel connection | Location connection/access fields usually primary; `travels-to` relation for actor movement/history | **Strongly implied** [LOC][TAX][REL] |
| Adventure appearance | `appears-in` or adventure/entity reference; do not clone entity | **Directly established vocabulary; exact reciprocal field procedure unspecified** [TAX][REL][CM] |
| Event participation | RR/IDs are anticipated but event record type is absent | **Conflict** [relationship schema][location template][TAX] |
| Changing relation over time | RR supports start/end event IDs and details | **Structurally permitted, operationally blocked/underspecified** because event model is missing [relationship schema] |
| Secret/disputed relation | RR can carry own status, visibility, POV, details, conflicts | **Directly established** [REL][COMMON] |
| Sources describe relation differently | Preserve source claims and conflict; operator rules | **Directly established** [LOG][STAT] |

### 10.3 Gaps

**Conflict:** `relationship_type` is not constrained to taxonomy. The taxonomy specifies `member-of`, while repository prose/example usage includes `membership`. A validating agent can therefore accept vocabulary drift that breaks reliable querying. [TAX]; `schemas/relationship.schema.json`; [REL].

**Conflict:** `start_event_id` and `end_event_id` structurally anticipate events, but no event record type exists. Temporal relationships can be described in prose/details, but the intended referenced object cannot be created under the current taxonomy.

**Permitted but not specified:** The high-level RR/RID/DEP test is good, but a bulk agent still lacks a compact normalization table for common source phrasing (member, leader, former member, secretly serves, claims to know, lived at, traveled through, caused, appeared in) and reciprocal update requirements. This is a procedural, not foundational, gap.

## 11. Location-distribution findings

### 11.1 Existing model

**Directly established:** Location identity belongs in one stable location record. The geography object carries `kind`, parent, children, contained locations, connected locations, biomes, access, and spatial identifiers; the template additionally demonstrates population, story/adventure/encounter/event, and map links. Location manuscripts hold substantial description. Every location receives both a canon-index entry and a location-index entry showing ancestry/routing. [LOC]; `schemas/location.schema.json`; `templates/location.yaml`; [IDX].

**Directly established:** Parent/child hierarchy, containment, and connection are different meanings. A connected road or route does not make one location the parent of another. Population/residence and runtime current location are also distinct from permanent geographic containment. [LOC] “Geography hierarchy,” “Required location fields,” and “Runtime distinction.”

### 11.2 Placement by location concern

| Concern | Intended placement | Classification |
|---|---|---|
| Permanent identity and aliases | Location record ID/title/aliases/summary | **Directly established** [ID][COMMON][LOC] |
| Parent/child ancestry | Location geography typed fields; reciprocal consistency; location index | **Directly established** [LOC][TYPE][IDX] |
| Contained locations | `contained_location_ids`; not merely `related_ids` | **Directly established** [TYPE][LOC] |
| Connected locations/routes | `connected_location_ids` plus access details; RR when route has own state/history | **Directly established/strongly implied** [TYPE][LOC][REL] |
| Residents, creatures, factions | Population fields and referenced entity IDs; RR for material residence/control | **Directly established in template; relation threshold governed by [REL]** |
| Stories/adventures/encounters | Location `story_links` fields and reciprocal source record references | **Directly established in template; schema permits broad object** [TPL][TYPE] |
| Maps | Location map asset IDs plus asset record/binary | **Directly established** [LOC][ASSET][TPL] |
| General current world condition | Location record summary/details and linked location manuscript | **Permitted but not specified**; no condition/time model [TYPE][CM] |
| Condition only during one adventure | Adventure scene/manuscript or encounter; reference the location, do not overwrite general state | **Strongly implied** [LOC] “Runtime distinction”; [CM] |
| Encounter setup | Encounter/adventure context; stable location facts remain in location record | **Strongly implied** [CM][LOC]; encounter schema lacks details |
| Rumor about location | Attributed adventure/NPC/manuscript material; not objective location fact | **Unknown structured treatment** [STAT][COMMON][TAX] |
| Access information | Location `access` and connection fields; manuscript for hazards/instructions | **Directly established** [TYPE][LOC] |
| Historical location state | Manuscript plus time-bounded relation/event/history representation | **Permitted but not specified**; event model absent [REL schema][TAX] |
| Same location in many adventures | One location record; every adventure references same stable ID; location story links may list appearances | **Directly established** [ID][LOC][CM] |

### 11.3 Propagation and temporary state

**Strongly implied:** When an accepted permanent location fact changes, the agent updates the location record, its manuscript if descriptive prose changes, affected relationship/entity references, and both indexes. When only an adventure setup differs, only the adventure/encounter representation changes. [LOC][GOV][IDX].

**Procedural gap:** The architecture does not define a temporal state/history object or an explicit test for when an adventure outcome becomes general world state. It also does not specify how to represent two campaigns that produce different conditions at the same location. This should not be solved by overwriting the canonical location during source ingestion.

**Conflict:** `templates/location.yaml` contains `event_ids`, but there is no event type/schema. Event-linked location history is therefore anticipated but not implementable under the controlled record types.

## 12. Provenance findings

### 12.1 Traceability the repository already supports

**Directly established:**

- An ingestion record inventories each source file by original path/name, byte count, and SHA-256.
- Each outcome can record duplicate status, classification, stable IDs, final paths, transformations, conflict/unresolved state, validation, and Git evidence.
- Every catalog record has a provenance object with source type, source paths, creator/source/acquisition/rights/source asset/transformations/notes as available.
- Catalog records link supplying manuscripts, assets, and conflicts.
- Conflict and decision records preserve the governance trail.
- Git history is intended to provide change evidence after authorized commits.

Evidence: [COMMON] `$defs.provenance`; [ING]; `ingest-records/README.md`; `templates/ingestion-record.md`; asset schema/template; conflict/decision templates; [GOV] sections 11, 14, 15, 18, 19.

### 12.2 Required questions answered

| Provenance question | Current answer | Classification |
|---|---|---|
| Which source document supplied this record? | Usually answerable from `provenance.source_paths`, `source_manuscripts`, and ingestion outcome | **Directly established at record/file level** [COMMON][ING] |
| Which documents supplied different parts of one record? | The document set can be listed, but fields are not mapped to sources | **Gap:** file set yes; per-field attribution no [COMMON] |
| Was source moved, transformed, summarized, or split? | Ingestion outcome and transformation notes can record this | **Directly established, dependent on curator completeness** [ING][COMMON] |
| Was a fact directly stated or inferred? | Free-form notes could mention it, but no required indicator exists | **Unknown:** **I did not find evidence supporting a stated-versus-inferred field or procedure.** |
| Which batch introduced it? | Ingestion record may list the stable ID, but base provenance has no batch-record link | **Strongly implied/searchable, not directly linked** [COMMON][TPL ingestion] |
| Can an incorrect interpretation be traced/corrected? | At file/record level yes; field-level correction may require rereading all listed sources | **Partially defined** [STAT][ING][LOG] |
| Can original adventure wording still be located? | Yes if the source is preserved/moved as a maintained manuscript and final path is recorded; not guaranteed by manuscript front matter alone | **Strongly implied, procedurally ambiguous** [ING][manuscripts README][TPL manuscript] |
| Can a later agent separate source evidence from editorial interpretation? | Source paths/transformation notes help, but no field/section evidence mapping or inference marker is required | **Gap** [COMMON][TPL manuscript] |

### 12.3 Granularity determination

**Finding:** Paragraph-level fragmentation is not required to fix the established gap. The corpus can remain in intact source-oriented manuscripts/files. A lightweight evidence locator—source document plus heading/page/line range or section label—attached to high-impact extracted fields or claims would usually be sufficient. This is a **Recommendation**, not current architecture.

**Finding — Procedural gap:** `templates/manuscript.md` contains no provenance, source path, source-version, ingestion-batch, or transformation field. A manuscript may be linked as a supplying source, but the manuscript itself does not declare whether it is original source wording, a cleaned transcription, an aggregation, or an editorial rewrite.

**Finding — Structural/procedural gap:** `source_paths` is record-wide. In a record compiled from many documents, a later agent cannot reliably tell which source supports an alias, a motivation, a relationship, a date, or a mechanic without rereading all sources. This is especially risky when one source is direct and another is an AI-generated inference or aggregation.

## 13. Corpus-wide awareness and reconciliation findings

### 13.1 Ordinary canon discovery is well defined

**Directly established:** Ordinary work uses bounded discovery: taxonomy and indexes, task scope signature, search across sources, dependency/relationship expansion, location ancestry, manuscripts/assets/conflicts, and an explicit context declaration. It intentionally avoids reading the entire repository for every change. [DISC]; [AGENTS] “Mandatory context and canon discovery.”

### 13.2 Bulk initial ingestion is a different workload

The per-batch workflow searches existing canon and duplicates before each outcome, so it does provide incremental awareness. It does not, however, explicitly define the corpus-level controls below:

| Bulk-ingestion control | Repository evidence | Finding |
|---|---|---|
| Initial corpus survey/manifest | Per-batch inventory exists | **Permitted but not specified:** no corpus-wide survey [ING] |
| Document grouping/source families | Dated batch folders and classifications exist | **Permitted but not specified:** no version/family graph [ING] |
| Global entity discovery before record creation | Search-before-create applies per task | **Strongly implied need, no global pass** [DISC][CUR] |
| Alias reconciliation across documents | Aliases and broad search supported | **Structure defined; bulk procedure absent** [ID][DISC] |
| Repeated-source/near-duplicate comparison | Workflow requires duplicate comparison | **Direct requirement; method absent** [ING] |
| Chronology reconciliation | Relationships anticipate start/end events; conflicts preserved | **Gap:** no event model or chronology pass [REL][LOG] |
| Retrospective review of earlier records | General revision rule allows revision and conflicts | **Permitted, not required as a corpus phase** [STAT][ING] |
| Facts discovered late | Existing records can be updated and conflicts logged | **Strongly implied handling; no revisit queue** [CUR][LOG] |
| Final corpus-wide validation/coverage | Per-batch validation and index/reference checks exist | **Gap:** no final coverage/reconciliation audit [ING][CHECK] |
| Reopening earlier decisions | Operator can revise canon through decisions | **Directly permitted; not operationalized for extraction hypotheses** [STAT][LOG] |

### 13.3 Determination

**Finding — Procedural gap:** Ordinary bounded discovery is necessary but insufficient by itself for establishing the initial entity/relationship network from hundreds of overlapping source documents. A strictly sequential “finish record, never revisit it” pass would produce duplicate entities and premature interpretations as later documents add context. **I did not find evidence supporting a required corpus-survey, candidate registry, or final reconciliation pass.**

**Recommendation:** A later operator-approved bulk procedure should add four controls without replacing existing ingestion governance:

1. corpus manifest and source-family/near-duplicate grouping;
2. provisional global entity/alias/adventure-concept registry with unresolved candidate states;
3. iterative extraction that permits revisiting earlier draft records when later evidence appears;
4. final corpus-wide reconciliation and coverage validation before any mass canon promotion.

These phases are unapproved recommendations. They should link to, not replace, the dated-batch inventory, conflict logs, operator rulings, schemas, indexes, and normal discovery protocol.

## 14. Schema-versus-editorial-intent findings

### 14.1 Cross-cutting distinction

**Directly established:** Schema validity is not canon approval. A schema can require an object yet leave its editorial contents unconstrained. [schemas README][STAT]. Broad `object` definitions mean “the file may contain data here,” not “an ingestion agent knows which data belongs here.”

### 14.2 Per-schema comparison

| Schema | Structurally requires | Structurally permits | Governance/curator additionally require | Editorially undefined | Gap type |
|---|---|---|---|---|---|
| `common.schema.json` | Core identity/type/title/status/visibility/summary/collection, provenance, publication and referenced common fields according to its required list | Aliases, locations, keywords/tags, deps/relations/manuscripts/assets/conflicts, notes, broad extra fields | Search-before-create, operator status authority, source review, index and reference integrity | Field-level evidence, inference, batch link, claim truth, development maturity | Structural/procedural |
| `npc.schema.json` | Base plus `npc` object | Identity/continuity/knowledge/presentation/mechanics objects | Stable identity, aliases, location/relationship/dependency/status handling | Exact inner fields, temporal state, beliefs versus truths | Procedural; some structural |
| `creature.schema.json` | Base plus `creature` object | Identity/ecology/mechanics | Stable identity, source/provenance, location relations | Species/individual/variant distinction; ecology/mechanics fields; game version | Procedural |
| `location.schema.json` | Base plus location/geography structure | Parent/child/contained/connected, biome/access and broad population/story/maps | Ancestry expansion, location index, runtime distinction, reciprocal integrity | Temporal conditions, rumor, history; broad inner objects | Procedural; event conflict |
| `faction.schema.json` | Base plus faction object | Identity/organization | Relations, stable IDs, status/provenance/indexes | Membership/branches/goals/territory/chronology | Procedural |
| `story.schema.json` | Base plus story object | Any story keys | Manuscript vs record distinction, references/status/provenance | Meaning of story; events/history/cosmology/culture; sequence | Structural/procedural |
| `adventure.schema.json` | Base plus adventure object | Any adventure keys | Manuscript stores substantial adventure prose; reusable entities are referenced | Finished-adventure model, maturity, structure, search facets, outcomes, product grouping | Major procedural/structural contract gap |
| `encounter.schema.json` | Base plus encounter object | Any encounter keys | Stable references/location/status/provenance | Runnable encounter structure and 5e mechanics | Major procedural gap |
| `item.schema.json` | Base plus item object | Any item keys | Stable identity/relations/status/provenance | Identity/ownership/history/mechanics/function fields | Procedural |
| `asset.schema.json` | Base plus asset metadata | Paths, type/format/rights/source/derivatives according to schema | LFS, preservation, non-destructive transforms | Rights review/approval and full transform graph | Minor procedural |
| `relationship.schema.json` | Base plus subject/object/type | Reciprocal type, start/end event, POV, details; any relationship-type string | Use RR only under defined triggers; stable IDs; conflicts/status | Enforced vocabulary, event entity, normalization/reciprocal procedure | Structural conflict + procedural |

### 14.3 Template-versus-schema consequence

**Finding — Directly established:** The NPC and location templates communicate more editorial intent than their schemas enforce. For example, the NPC template separates continuity, knowledge, presentation, and mechanics in detail; the location template demonstrates population and story-link arrays. An agent that validates against schemas alone could invent incompatible field names and still pass. [TYPE][TPL][schemas README].

**Finding — Procedural gap:** There is no manuscript schema, front-matter validator, index schema, ingestion-record schema, conflict schema, or decision schema. Their required behavior is editorially documented and therefore real, but automated structural validation cannot currently guarantee it.

**Finding — Structural gap:** The missing event type is more than an editorial omission because existing fields explicitly reference event IDs. By contrast, the missing adventure scene contract is currently a procedural/normalization gap: a broad object/manuscript can preserve scenes, but no approved shape makes them interoperable or queryable.

## 15. Representative-source stress test

All source documents in this section were read only to stress-test architecture. No stable IDs were assigned, no facts were promoted, no contradiction was resolved, and no catalog/manuscript/asset record was created.

### 15.1 `MASTER DESIGN DOCUMENT_ 5 NIGHTS OF HORROR (A Gothic Mini-Campaign).md`

Path: `C:\Users\david\Agro_Repos_General\Lore Dump Analysis\MASTER DESIGN DOCUMENT_ 5 NIGHTS OF HORROR (A Gothic Mini-Campaign).md`

Information present: campaign/adventure identity; Night/session sequence; narrative beats; locations and map requirements; NPCs; creature/monster dossiers; items and mechanics; ordered spine; optional scenes; revelations; dialogue/voiceover; conditional boss weakening; alternate approaches; Foundry modules/VFX; consequences and rewards.

Likely representations under existing architecture: one adventure record; one substantial runnable/source-oriented adventure manuscript; references to reusable NPC/location/creature/item/encounter records where those entities are accepted; material relations; asset records for maps/audio/VFX; later derived Foundry export. **Directly established/strongly implied** [CM][REL][LOC][ASSET].

Stress result: the manuscript layer can preserve the document without loss, and common fields can route it. The adventure/encounter schemas cannot enforce or query its Night structure, ordered spine, optional objectives, clue/revelation dependencies, conditional mechanics, run-readiness, or Foundry derivation. **Permitted but not specified.**

Source issue requiring later operator handling: the filename/title says “5 NIGHTS,” later internal headings say “3 NIGHTS,” and the inspected file contains Night 1, Night 2, and Night 3. The operator has separately identified a protected finished/two-session Blackwood Basin adventure called “5 Nights of Horror.” This audit does not decide whether the inspected file is that authoritative version or a variant, and it must not be normalized without operator confirmation. **Conflict in source/context, not a canon ruling.**

### 15.2 `WORLD-BUILDING WHITE PAPER_ THE SEVERED VALLEYS.md`

Path: `C:\Users\david\Agro_Repos_General\Lore Dump Analysis\WORLD-BUILDING WHITE PAPER_ THE SEVERED VALLEYS.md`

Information present: cosmology; world structure; regions; factions; named NPC; theme/publishing guidance; common rumor explicitly contrasted with claimed reality; travel mechanic; adventure hooks; IP-comparison language.

Likely representations: substantial world-lore manuscript; location/faction/NPC records for accepted reusable entities; relationships; perhaps story record(s); adventure seeds remain draft adventure concepts; terms/aliases/keywords; source provenance. [CM][LOC][REL][COMMON].

Stress result: entities and geography distribute naturally. “Common rumor versus reality,” cosmology, thematic development guidance, and general terminology lack explicit typed destinations/truth semantics. The text also mixes lore claims with developer instruction, proving classification must occur at section/claim level even when the source file remains intact. **Permitted but not specified/unknown.**

### 15.3 `Severed Valley_ XENOBIOLOGY & OPERATOR SPECS.md`

Path: `C:\Users\david\Agro_Repos_General\Lore Dump Analysis\Severed Valley_ XENOBIOLOGY & OPERATOR SPECS.md`

Information present: two named biological subjects; species identity; anatomy; senses; habitat; behavior and pack structure; relations to settlements; metaphysical corruption; tactics; rules-like capabilities; commerce/material harvesting; operator guidance.

Likely representations: creature record(s), a substantial creature/species manuscript, location and culture/faction references, material relations, mechanics, keywords, and provenance. [TYPE creature][CM][LOC][REL].

Stress result: the creature schema’s broad identity/ecology/mechanics buckets can hold summaries, and manuscripts can preserve the full dossier. It does not define species versus hybrid/variant identity, biological-lineage relations, field conventions for measurements/senses, or separation of setting fact from tactical/game guidance. **Permitted but not specified.**

### 15.4 `Raveloft Redefined.md`

Path: `C:\Users\david\Agro_Repos_General\Lore Dump Analysis\Raveloft Redefined.md`

Information present: alternate/derivative setting terminology, direct mappings to external WotC properties, explanatory summaries of external settings, legal/publishing assertions, and proposed Severed Valleys analogues.

Likely representations: primarily source/supporting or editorial material pending rights and canon review, not automatic lore; possible terminology/alias evidence only after operator decision; provenance/ownership/licensing must remain explicit. [ASSET/COMMON provenance][STAT][ING].

Stress result: the intake workflow can classify it without promotion, but the catalog does not define a dedicated editorial/reference-source class or a general terminology/concept model. Its assertions must not silently become objective Severed Valleys canon. **Directly established non-promotion rule; placement permitted but not specified.** No legal conclusion is made by this audit.

### 15.5 `100 Seeds Adventures #1.txt`

Path: `C:\Users\david\Agro_Repos_General\Lore Dump Analysis\100 Seeds Adventures #1.txt`

Information present: 100 titled adventure seeds grouped by theme/faction/region; recurring NPCs, factions, creatures, locations, artifacts, cosmology, rules ideas, future/alternate outcomes, questions, and repeated setting propositions.

Likely representations: persistent draft adventure concepts with stable identities and source-variant links; accepted reusable world entities/facts distributed to their primary records only after review; grouping/search metadata; provenance back to the seed list; unresolved/conditional statements retained as such. [CM][ID][ING][COMMON].

Stress result: common titles/aliases/locations/keywords/tags/relations could support discovery, but the adventure schema does not distinguish seed from finished adventure, does not record source expansions/merges, and does not define grouping or query facets. The current model would allow either 100 adventure records or one manuscript, but gives no decision rule for which seeds deserve persistent records or how later expansions attach to the same concept. **Permitted but not specified.**

### 15.6 Near-duplicate Oakhaven source pair

Paths:

- `C:\Users\david\Agro_Repos_General\Lore Dump Analysis\OakHaven Jobs & Adventures (Severed Valleys).md`
- `C:\Users\david\Agro_Repos_General\Lore Dump Analysis\OakHaven Jobs & Adventures (Severed Valleys) (1).md`

The files contain the same major sections and thirty numbered Foundry arcade encounters, followed by Oakhaven/Blackwood Basin groupings and playtime-fit analysis. They differ in formatting/anchor content and line offsets and have different SHA-256 values:

```text
2D8D1F09BB4BB2B3F4CFA4AE468487E562C45AE5B954D1F09233D9339C4DFCA0
5D173ECDD29C0A40094320F1B2ACAFA17EED2B96169BB501DEA5D382FF78DBCE
```

Stress result: the workflow correctly requires content comparison, but byte checksums cannot identify semantic duplicates or formatting variants. The architecture has no source-family/version relation or rule for choosing a preferred source while retaining provenance. **Direct requirement to compare; procedural gap in how.** [ING]

### 15.7 `COMPLETED\1. The Spore-Scarred Logging Camp.md`

Path: `C:\Users\david\Agro_Repos_General\Lore Dump Analysis\COMPLETED\1. The Spore-Scarred Logging Camp.md`

Information present: a derivative aggregation of an adventure seed, related Oakhaven text, Foundry-style encounter material, dungeon/one-shot expansion, NPC roster, setting links, unresolved questions, and candidate/non-canon annotations.

Likely representations if it were later authorized for intake: source/supporting aggregation retained with provenance; one persistent adventure concept rather than a new record for each repeated version; reusable NPC/location/faction/creature facts extracted only after comparing original sources; unresolved questions and conflicts preserved; runnable adventure manuscript only if designated as the maintained version. [ING][CM][STAT][ID].

Stress result: the high-level architecture can distribute its information, but cannot currently express source variant/extension lineage, field-level source support, adventure maturity, or the distinction between aggregator inference and primary source statement. **Procedural/provenance gap.** This audit does not treat the aggregation as authority or ingest it.

### 15.8 Stress-test conclusion

**Finding — Strongly implied:** No representative document has only one destination. The intact prose can remain in one manuscript/source-oriented artifact while reusable facts, relationships, geography, and assets are referenced in structured records. This is exactly the non-exclusive but non-duplicative pattern already implied by [CM], [REL], [LOC], and [ING].

**Finding — Procedural gap:** The more a source mixes world truth, in-world belief, adventure possibility, GM instruction, developer guidance, and repeated prior material, the less safe it is to rely on record status and broad objects alone. The source set confirms the gaps identified from repository evidence; it was not used to invent them.

## 16. Fully defined rules

The following rules are complete enough to apply now without inventing new architecture:

1. **Authority and canon promotion — Directly established.** The operator is the final canon authority. Agents do not promote, reconcile, retcon, or deprecate material without the documented status/decision process. [AGENTS][GOV][STAT]
2. **Record-level status — Directly established.** `draft`, `canon`, `disputed`, and `deprecated` have defined meanings and a promotion/revision process. [STAT][TAX][COMMON]
3. **Representation roles — Directly established.** Catalog records hold structured reusable facts and routing; manuscripts hold substantial prose; binaries live in assets with asset records; exports are derived. [CM][folder READMEs]
4. **Stable entity identity — Directly established.** Use three-part IDs, retain IDs through display-name changes, and preserve prior names as aliases. [ID][COMMON]
5. **Search before creation — Directly established.** Search IDs, titles, aliases, filenames, indexes, and related sources before adding an entity. [DISC][CUR][ING]
6. **One primary record per entity — Directly established.** Update the existing entity instead of creating a parallel duplicate. [CM][catalog README][ID]
7. **Substantial prose preservation — Directly established.** Lore articles, dossiers, one-shots, campaigns, dialogue, and read-aloud belong in manuscripts rather than being copied into YAML. [CM][manuscripts README]
8. **Relationship versus association versus dependency — Directly established.** Use RR for relations with explanation/status/history/secrecy/POV; RID for ordinary associations; DEP only for mandatory interpretive context. [REL][COMMON]
9. **Location hierarchy and routing — Directly established.** Parent/child, contained, connected, population, access, story/map links, ancestry expansion, runtime distinction, and location-index obligations are defined at high level. [LOC][TYPE][TPL][IDX]
10. **Index integrity — Directly established.** One canon-index entry per record and one location-index entry per location; indexes stay lightweight and change with records. [AGENTS][IDX]
11. **Conflict preservation — Directly established.** Preserve all claims, create/link a conflict record, report to operator, and do not silently resolve. [AGENTS][LOG][STAT]
12. **Batch intake evidence — Directly established.** Dated batch, path/size/SHA-256 inventory, classification/outcomes, final paths/transforms, unresolved items, validation, empty completed batch, and Git evidence. [ING][TPL ingestion]
13. **Asset governance — Directly established.** Asset metadata, provenance/rights, source preservation, LFS, non-destructive transformation, and stable references. [ASSET][asset schema/template][.gitattributes]
14. **Publication boundary — Directly established.** Catalog content remains authority; generated publication/Foundry exports are reproducible consumers, not authoring sources. [CM][GOV][exports README]
15. **Completion reporting and Git restraint — Directly established.** Validate affected structures, identify unresolved issues, and report worktree/Git actions; do not stage/commit/push without authority. [AGENTS][GOV][ING][CHECK]

## 17. Indirectly defined rules

These rules are dependable architectural implications, but no single document states the complete decision:

1. **Non-exclusive extraction without prose duplication — Strongly implied.** A passage may remain in a manuscript, contribute a concise fact to one entity record, and create/update a material relationship. Links connect these representations; the prose is not copied among all of them. [CM][REL][ING]
2. **Adventure-plus-world coexistence — Strongly implied.** Adventure structure and run text stay in the adventure manuscript; reusable lore goes to the world entity/relationship it governs; the adventure references those IDs. [CM][LOC][REL]
3. **Temporary adventure state — Strongly implied.** A scene’s temporary location/entity condition should not overwrite general world state unless an outcome becomes accepted continuity. [LOC] “Runtime distinction”; [STAT]
4. **One logical adventure, not three prose dossiers — Strongly implied.** The architecture calls for complementary representations and derived Foundry output, not a mandatory lore dossier + DM guide + Foundry-spec document trio. [CM][exports README]
5. **Relationship summaries may coexist with an RR — Strongly implied.** Typed fields or compact related IDs can aid direct use while an RR carries chronology/secrecy/POV; both reference the same identities. [REL][CM]
6. **Manuscript as exact-wording preservation surface — Strongly implied.** The manuscript role and ingestion final-path record together can retain original adventure ordering/wording, although provenance fields are incomplete. [CM][ING][TPL manuscript]
7. **Late evidence may revise drafts — Strongly implied.** General revision/conflict procedures allow earlier records to be reopened, but the bulk workflow does not require a reconciliation pass. [STAT][CUR][LOG]
8. **Searchable adventure selection is possible in principle — Strongly implied.** Location IDs, keywords, tags, related IDs, dependencies, and indexes can find region/faction/theme links, but current schemas do not require the facets. [COMMON][IDX]

## 18. Genuine ambiguities or omissions

The following are established gaps after repository-wide search. Items labeled “Unknown” use the assignment’s required standard: **I did not find evidence supporting that rule.**

1. **Finished-adventure contract — Unknown/structural-normalization gap.** No approved fields or manuscript sections define run readiness, 5e preparation content, encounter integration, clue progression, branches, outcomes, or DM quick-reference usability. [adventure/encounter schemas][CM]
2. **Adventure development maturity — Unknown.** Record status governs authority, not whether an adventure is a seed, expansion, draft, runnable, playtested, or publication-ready. [STAT][TYPE][TAX]
3. **Adventure concept identity/version merge — Unknown.** No procedure defines how repeated seeds, renamed ideas, later expansions, or combined concepts attach to one persistent adventure identity. [ID][ING][TYPE]
4. **Product/campaign grouping and search facets — Permitted but not specified.** `collection_ids`, tags, locations, and relations can route content, but taxonomy defines only the world collection and no campaign/product/adventure facet contract. [COMMON][TAX]
5. **Statement-level truth — Unknown.** No representation for rumor, lie, false belief, propaganda, unreliable narration, conditional outcome, alternate outcome, or truth valid only in a time interval. [COMMON][TAX][STAT]
6. **Event entity and chronology — Structural omission.** Event IDs are referenced, but no event type/schema/template exists. [relationship schema][location template][TAX]
7. **World-history/cosmology/culture/terminology placement — Permitted but not specified.** Manuscripts and broad story records can hold them, but no explicit editorial destination/identity rules exist. [CM][story schema][TAX]
8. **Bulk entity resolution — Procedural omission.** No decision tree for exact match, alias, rename, same-name distinct entity, concealed identity, semantic duplicate, source variant, or unresolved candidate. [ID][DISC][ING]
9. **Corpus-wide reconciliation — Procedural omission.** No required corpus survey, source-family grouping, global candidate registry, retrospective pass, or final coverage review. [ING][DISC]
10. **Field/claim-level provenance — Structural/procedural omission.** Record-wide source lists do not map individual facts to sources or distinguish direct statement from inference; manuscripts lack provenance front matter. [COMMON][TPL manuscript]
11. **Source preservation mode — Ambiguous.** The workflow records movement/transformation and manuscripts hold prose, but does not explicitly require an untouched source artifact or label a manuscript as original versus editorial aggregation. [ING][CM][TPL manuscript]
12. **Relationship normalization — Procedural omission.** High-level RR/RID/DEP rules exist; common source phrasings, reciprocity, temporal updates, and controlled-type enforcement do not. [REL][relationship schema][TAX]
13. **Temporary versus durable state transition — Procedural omission.** Runtime distinction exists, but no test governs when played/selected adventure consequences update world records. [LOC][STAT]
14. **Game mechanics contract — Permitted but not specified.** Broad mechanics objects exist while intended game remains `None`; no 5e stat-block/versioning/rules-reference contract exists. [TYPE][COMMON][CATALOG_METADATA]
15. **Automated validation surfaces — Structural tooling omission.** No schemas for manuscripts/indexes/logs or validator code are present. Editorial rules remain binding but cannot all be machine-checked. [schemas README][GOV]

## 19. Existing conflicts

### 19.1 Repository conflicts

1. **Relationship term mismatch — Conflict.** `schemas/taxonomy.yaml` defines `member-of`; repository relationship prose/example usage includes `membership`; `relationship_type` accepts any string. This permits semantically identical relations to index under different values. [TAX][REL][relationship schema]
2. **Event references without event type — Conflict.** `schemas/relationship.schema.json` has `start_event_id` and `end_event_id`; `templates/location.yaml` has `event_ids`; taxonomy, schemas, templates, and catalog folders do not define event records. [relationship schema][location template][TAX]
3. **Controlled vocabulary not structurally enforced — Conflict between intent and implementation.** Taxonomy is named the controlled vocabulary, but several schemas accept unconstrained strings/broad objects. A schema-valid record can violate vocabulary conventions. [schemas README][TAX][relationship schema]

### 19.2 Source/context conflict discovered during stress test

The inspected `MASTER DESIGN DOCUMENT_ 5 NIGHTS OF HORROR...` uses “5 NIGHTS” in its initial title, “3 NIGHTS” in later master headings, and contains three Night sections. The operator separately described a respected finished/two-session Blackwood Basin adventure called “5 Nights of Horror.” This is not resolved here. It is a later source-identification/operator question, not evidence that the catalog architecture is wrong.

### 19.3 Ambiguities not elevated to conflicts

- The location architecture’s narrative core hierarchy (`world -> continent -> region -> area -> location -> point-of-interest`) and taxonomy’s additional `dungeon`, `settlement`, and `room` kinds can coexist, but their placement in the ancestry model is underexplained.
- The ingestion instruction to move a source to a canonical destination and the manuscript role of maintained prose can coexist, but original-versus-edited source preservation is underexplained.
- Templates being more specific than schemas is not inherently incompatible; it becomes a reliability gap because the intended shapes are not enforced.

## 20. Recommendations, clearly separated from findings

Nothing in this section is current architecture, approved governance, canon, or an instruction already carried out.

### Priority 0 — decisions needed before production ingestion

1. **Approve the adventure information model.** Keep one logical adventure object consisting of one adventure YAML record, one linked runnable manuscript when prose is substantial, references to reusable world records/relationships/assets, and derived publishing/Foundry snapshots. Define:
   - persistent adventure-concept identity and source variants/expansions;
   - maturity separate from canon status (for example seed, outline, developed draft, runnable, playtested, publication-ready—exact values require operator approval);
   - target level/tier, party assumptions, estimated duration/session count, region/location/faction/theme facets;
   - hook, objectives, prerequisites, session/act/scene order, encounter links, clues/revelations, branches, optional content, fail states, outcomes, consequences, rewards, and canon-impact flags;
   - distinction between GM instruction, read-aloud, dialogue, player-facing handouts, and background lore;
   - minimum DM-facing run-readiness/quick-reference criteria;
   - source provenance and merge/extension history;
   - publishing/product/campaign grouping and later snapshot/Foundry derivation inputs.
2. **Decide statement-level truth handling.** Approve a lightweight way to mark attributed rumor/belief, known falsehood/deception, uncertainty/inference, temporal validity, and conditional/alternate outcomes without turning every paragraph into a record.
3. **Resolve the event model.** Either add a first-class event record contract later or revise the currently dangling event-ID expectations to an approved alternative. Do not invent event records during ingestion.
4. **Approve bulk entity/adventure resolution outcomes.** Define exact existing match, alias/rename, source variant/expansion, distinct same-name entity, unresolved candidate, and new entity; prohibit automatic merges by title similarity.
5. **Approve corpus-wide pass structure.** Decide whether ingestion will begin with a manifest/source-family/candidate survey and end with reconciliation/coverage review, while retaining dated-batch provenance.
6. **Approve provenance granularity.** Decide whether high-impact fields/claims require source locators and direct-versus-inferred flags, how records link their ingestion batch, and whether original source files must remain unchanged alongside maintained manuscripts.

### Priority 1 — consistency and searchability

7. **Normalize relationship vocabulary.** Select `member-of` or another operator-approved term, align prose/templates/taxonomy, and later enforce controlled values in schemas/validation.
8. **Define lore-class placement.** Decide whether events, cultures, cosmology, history, and general terms become dedicated record types, constrained story subtypes, or manuscript-first concepts with a routing record. Avoid creating types merely for symmetry.
9. **Define adventure grouping/query facets.** Choose whether products/campaigns use collection IDs, dedicated campaign/product records, typed relationships, or constrained fields. Required operator use cases include finding related adventures by Blackwood Basin, scouts/Silver Stags, nearby locations, level, duration, development maturity, and product grouping.
10. **Define temporal state promotion.** Specify when an adventure’s played/selected consequence updates permanent NPC/location/faction/item/relationship records and how alternate campaign states remain non-canonical or separately scoped.
11. **Define game-mechanics binding.** Decide when `intended_game` stops being `None`, how 5e version/SRD/reference data is represented, and what is lore versus rules implementation.

### Priority 2 — implementation and assurance after approval

12. **Harden schemas/templates together.** Encode only approved fields, controlled terms, and cross-reference rules; do not let templates and schemas drift.
13. **Add validation tooling.** Validate catalog records, taxonomy values, references, index uniqueness/coverage, location reciprocity/ancestry, manuscript front matter, ingestion outcomes, and unresolved conflicts.
14. **Pilot before bulk ingestion.** Use a small representative set: the operator-confirmed authoritative “5 Nights of Horror,” one adventure-seed family with repeated expansions, one world white paper, one creature dossier, and one near-duplicate source pair. Review output before scaling.
15. **Protect finished adventures.** Identify authoritative source versions explicitly and require a preservation comparison before any normalization. The operator-confirmed “5 Nights of Horror” should be a protected pilot, not silently treated as equivalent to every similarly named file.

### Operator decisions required before an Antigravity production prompt

Even though current direction is for Codex-supervised ingestion, any production prompt for Antigravity/Gemini or another agent would be premature until the operator decides:

1. the authoritative adventure record/manuscript contract and maturity vocabulary;
2. the finished-adventure acceptance checklist and DM-facing information density;
3. the source-of-truth file/version for “5 Nights of Horror” and which finished adventures are protected;
4. how repeated/expanded adventure seeds merge under one identity;
5. the truth/knowledge/conditional-outcome convention;
6. event/chronology representation;
7. source retention and field/claim provenance granularity;
8. entity-resolution and unresolved-candidate procedure;
9. corpus survey/reconciliation phases and batch size;
10. campaign/product grouping and searchable adventure facets;
11. relationship vocabulary normalization;
12. 5e and Foundry/publishing binding boundaries.

No Antigravity production prompt was written.

## 21. Determination of whether focused new documents are needed

**Determination:** No focused synthesis document should be created during this audit.

The existing high-level architecture is already documented in [GOV], [CM], [ING], [REL], [LOC], [DISC], schemas, templates, and indexes. A new document that merely restated those sources would be redundant. A new operational guide that filled the gaps would necessarily make unapproved choices about adventures, truth status, events, provenance, entity resolution, and corpus phases. That would violate the assignment’s requirement not to redesign or present recommendations as established architecture.

The audit report itself is the only new document warranted now. After the operator makes the decisions in section 20, separate authorization should be used to implement the authoritative adventure schema/protocol and, after that, a bulk extraction/reconciliation guide.

### Existing reading order for an ingestion agent after future gaps are resolved

1. `AGENTS.md`
2. `CATALOG_METADATA.md`
3. `docs/GOVERNANCE_AND_ORGANIZATIONAL_PROCESS.md`
4. `docs/architecture/CANON_DISCOVERY_PROTOCOL.md`
5. `schemas/taxonomy.yaml`
6. `docs/architecture/CONTENT_MODEL.md`
7. `docs/architecture/EDITORIAL_STATUS.md`
8. `docs/architecture/IDS_AND_FILENAMES.md`
9. `docs/architecture/RELATIONSHIPS_AND_REFERENCES.md`
10. `docs/architecture/LOCATION_AWARENESS.md`
11. `docs/architecture/ASSET_POLICY.md`
12. `docs/guides/DUMP_AND_INGESTION_WORKFLOW.md`
13. applicable type schema/template and `schemas/common.schema.json`
14. maintained indexes and relevant canon discovered through [DISC]
15. future operator-approved adventure and bulk-extraction specifications, subordinate to all higher authority above

## 22. Exact proposed scope of each new document, if needed

No additional focused document was created, so there is no current new-document scope.

For later separate authorization, the audit supports two distinct implementation deliverables rather than a premature synthesis:

1. **Authoritative Adventure Information Model and Curation Protocol** — schema fields, manuscript responsibility, adventure identity/variants/maturity, DM run-readiness, world-lore distribution, search/grouping, provenance, outcomes, assets, publication and Foundry derivation boundaries. This must become canon for how adventures are saved only after operator approval.
2. **Bulk Lore Extraction and Reconciliation Procedure** — corpus manifest, source families, entity/adventure candidate resolution, non-exclusive placement, provenance, iterative revisits, conflicts, batch processing, final reconciliation, coverage, and validation. It must apply existing governance rather than replace it.

These are **Recommendations**, not files created or approved names/paths. The adventure model logically comes first because the bulk procedure must know the authoritative destination contract.

## 23. Files inspected

### 23.1 Repository files

Every non-empty governing file in the revision was read completely. The evidence inventory in section 3 records each file separately. The inspected set was:

```text
AGENTS.md
CATALOG_METADATA.md
README.md
.gitattributes
.gitignore
assets/README.md
catalog/README.md
docs/README.md
docs/GOVERNANCE_AND_ORGANIZATIONAL_PROCESS.md
docs/architecture/ASSET_POLICY.md
docs/architecture/CANON_DISCOVERY_PROTOCOL.md
docs/architecture/CONTENT_MODEL.md
docs/architecture/EDITORIAL_STATUS.md
docs/architecture/IDS_AND_FILENAMES.md
docs/architecture/LOCATION_AWARENESS.md
docs/architecture/RELATIONSHIPS_AND_REFERENCES.md
docs/guides/AGENT_CANON_CHECKLIST.md
docs/guides/CONTENT_CURATOR_GUIDE.md
docs/guides/DUMP_AND_INGESTION_WORKFLOW.md
docs/logs/README.md
docs/logs/canon-decisions/README.md
docs/logs/continuity-conflicts/README.md
docs/logs/ingestion/README.md
dump/README.md
exports/README.md
indexes/README.md
indexes/canon-index.yaml
indexes/location-index.yaml
ingest-records/README.md
manuscripts/README.md
schemas/README.md
schemas/common.schema.json
schemas/npc.schema.json
schemas/creature.schema.json
schemas/location.schema.json
schemas/faction.schema.json
schemas/story.schema.json
schemas/adventure.schema.json
schemas/encounter.schema.json
schemas/item.schema.json
schemas/asset.schema.json
schemas/relationship.schema.json
schemas/taxonomy.yaml
templates/generic-record.yaml
templates/npc.yaml
templates/location.yaml
templates/relationship.yaml
templates/asset.yaml
templates/manuscript.md
templates/ingestion-record.md
templates/continuity-conflict.md
templates/canon-decision.md
```

Empty `.gitkeep` markers were inventoried as folder placeholders but contain no evidence. The operator-deleted narrative-development paper was not read or used, as explicitly instructed. The two pre-existing untracked repository files were not treated as governing sources and were not modified.

### 23.2 Supporting context

- The chat-only “Codex Context Brief — Severed Valleys Lore Catalog: Source-Lore Extraction and Distribution Initiative” was considered non-authoritative supporting context under the operator’s instruction. It does not override repository governance.
- The attached “Codex Assignment — Severed Valleys Lore Extraction and Distribution Architecture Audit” defined this audit’s authorized scope and report requirements.

### 23.3 Representative read-only source documents

```text
C:\Users\david\Agro_Repos_General\Lore Dump Analysis\MASTER DESIGN DOCUMENT_ 5 NIGHTS OF HORROR (A Gothic Mini-Campaign).md
C:\Users\david\Agro_Repos_General\Lore Dump Analysis\WORLD-BUILDING WHITE PAPER_ THE SEVERED VALLEYS.md
C:\Users\david\Agro_Repos_General\Lore Dump Analysis\Severed Valley_ XENOBIOLOGY & OPERATOR SPECS.md
C:\Users\david\Agro_Repos_General\Lore Dump Analysis\Raveloft Redefined.md
C:\Users\david\Agro_Repos_General\Lore Dump Analysis\100 Seeds Adventures #1.txt
C:\Users\david\Agro_Repos_General\Lore Dump Analysis\OakHaven Jobs & Adventures (Severed Valleys).md
C:\Users\david\Agro_Repos_General\Lore Dump Analysis\OakHaven Jobs & Adventures (Severed Valleys) (1).md
C:\Users\david\Agro_Repos_General\Lore Dump Analysis\COMPLETED\1. The Spore-Scarred Logging Camp.md
```

The sample covers a substantial multi-session adventure, world-building white paper, creature/operator specification, alternate/derivative setting document, large adventure-seed list, near-duplicate pair, and overlapping derivative aggregation.

## 24. Files created

Created by this audit:

```text
docs/reports/LORE_EXTRACTION_AND_DISTRIBUTION_ARCHITECTURE_AUDIT.md
```

No focused synthesis, schema, template, index, record, manuscript, asset, conflict, decision, ingestion, export, code, or prompt file was created.

## 25. Confirmation of preserved state

- Every applicable `AGENTS.md` was read.
- Every repository governance, architecture, guide, schema, taxonomy, template, maintained index, and ownership README was inspected completely.
- Representative source documents were inspected only in read-only stress-test mode.
- Findings, inferences, unknowns, conflicts, and recommendations are explicitly separated.
- No gap was declared before the repository-wide search and full governing-file inventory.
- Adventure preservation, multi-placement, manuscript versus record responsibility, truth status, identity, relationships/dependencies, location distribution, provenance, corpus-wide reconciliation, and schema/editorial intent were explicitly audited.
- No lore was ingested.
- No stable lore IDs or catalog records were created.
- No canon decision was made and no conflict was resolved.
- No existing governance, architecture, guide, schema, taxonomy, template, index, catalog record, manuscript, asset, log, export, source document, or code file was modified by this audit.
- The pre-existing tracked deletion and pre-existing untracked files were preserved untouched.
- Only this authorized report was added.
- No file was staged or committed; no push, pull, fetch, branch, tag, remote, hook, LFS configuration, or Git configuration operation occurred.
- HEAD, branch, upstream, index/staging area, remotes, and Git configuration remained unchanged. The working tree differs from the baseline only by this new untracked report.
- No Antigravity production prompt was written.
