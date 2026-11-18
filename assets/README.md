# Content Assets

This folder contains canonical binary source and delivery assets. Each asset
used by maintained content should have a YAML metadata record under
`catalog/assets/`.

Read `docs/architecture/ASSET_POLICY.md` before moving, renaming,
transforming, or deleting media.

## Current state

The repository currently holds 86 verified graphic-token images under
`tokens/`, organized into semantic faction and lore-group folders. Each image
has one matching record under `catalog/assets/` with its current path,
dimensions, byte size, SHA-256 checksum, provenance, and subject IDs.

Token filenames describe their subjects and do not provide entity identity;
stable catalog IDs do. One NPC may legitimately have more than one token, as
with setting- or costume-specific variants. Small web-ready tokens remain
ordinary Git objects unless the operator assigns them to Git LFS.
