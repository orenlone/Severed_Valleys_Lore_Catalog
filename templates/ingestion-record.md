---
schema_version: 2
batch_id: ingest-20000101-batch-slug
status: open
source_root: path/to/source/batch
scope: Concise description of the authorized ingestion scope.
protected_source_paths: []
started_on: "2000-01-01"
completed_on: null
---

# Ingestion Record: Batch Name

## Authority and constraints

- Operator instructions:
- Files may be moved: yes/no
- Allowed transformations:
- Canon promotion authorized: yes/no
- Git operations authorized:
- Required stopping point:

## Inventory

| Original path | Bytes | SHA-256 | Document class | Source family | Protected | Notes |
| --- | ---: | --- | --- | --- | --- | --- |
| `example.ext` | 0 | `...` | unknown | `family-id` | no | |

## Source families and duplicate analysis

| Source family | Files | Relationship | Preferred source | Evidence | Outcome |
| --- | --- | --- | --- | --- | --- |
| `family-id` | | exact / formatting / revision / aggregation / rewrite / overlap / unresolved | | | |

## Adventure candidate registry

| Candidate | Titles and aliases | Premise/objective | Locations and entities | Source files | Existing candidate IDs | Resolution |
| --- | --- | --- | --- | --- | --- | --- |
| `candidate-id` | | | | | | exact / alias / expansion / rewrite / alternate / distinct / unresolved |

## Identity decisions and protected-source review

Document why each adventure or entity was matched, merged, kept distinct, or
left unresolved. For protected adventures, record the authoritative checksum,
structure comparison, and every substantive deviation.

## Outcomes

| Source path | Classification | Contribution type | Stable IDs | Final paths | Transformation | Source locators | Outcome |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `example.ext` | | origin / duplicate / expansion / rewrite / alternate / conflicting | | | | | |

## Claims and continuity review

- Objective facts extracted:
- Attributed beliefs or rumors:
- Known falsehoods or deceptions:
- Uncertain or inferred claims:
- Conditional or alternate outcomes:
- Events created or updated:
- Concepts created or updated:
- Temporary adventure state kept out of general world records:

## Duplicates

Record checksum duplicates, semantic near duplicates, retained files, and the
provenance link that makes each disposition recoverable.

## Canon and continuity review

- Canon records considered:
- Draft or disputed material considered:
- Conflict records created or updated:
- Operator decisions required:
- Canon impact:

## Retrospective reconciliation

- Source families rechecked:
- Candidate identities rechecked:
- Earlier draft records revisited:
- Chronology and relationships rechecked:
- Adventure stage gates rechecked:
- Corpus coverage result:

## Unresolved items

List every file, candidate identity, ownership question, contradiction, broken
reference, or placement decision that remains open. An unresolved item keeps
the batch open unless the operator records a different outcome.

## Validation

- [ ] Every payload file has path, size, SHA-256, and outcome.
- [ ] Exact and near duplicates were reviewed.
- [ ] Every adventure candidate has an identity outcome.
- [ ] Protected-source comparison is complete.
- [ ] Record schemas and taxonomy pass.
- [ ] Manuscript front matter passes.
- [ ] Stable IDs and references resolve.
- [ ] Canon index contains each record exactly once.
- [ ] Location index contains every location exactly once.
- [ ] Source references and contribution types are recorded.
- [ ] Status and adventure development stage are accurate.
- [ ] Truth, belief, rumor, uncertainty, and conditions remain distinct.
- [ ] Retrospective reconciliation is complete for the scope.
- [ ] No processed file remains in `dump/`.
- [ ] Applicable assets use Git LFS.

## Operator review gate

- Pilot or bulk phase:
- Review requested:
- Approval required before next phase:
- Operator response:

## Git evidence

- Starting branch and commit:
- Ending branch and commit:
- Worktree status before:
- Worktree status after:
- Commits created:
- Remote operations:
