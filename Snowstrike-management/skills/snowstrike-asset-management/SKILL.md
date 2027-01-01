---
name: snowstrike-asset-management
description: "Identify Snowstrike asset changes or byte-identical duplicates by hash when reviewing art, audio, models or other game assets."
---

# Snowstrike Asset Management

## Purpose and activation

Identify Snowstrike asset changes or byte-identical duplicates by hash when reviewing art, audio, models or other game assets.

Work from `H:\cbcoded\GAMING\Snowstrike\Snowstrike-management` or the verified local management checkout containing `config/project.json`. Use the active task scope in `AGENTS.md`.

## Required inputs

Use the candidate asset paths or asset class, current source location and `manifests/ASSET_MANIFEST.json`.

## Permitted actions

Run `python tools/manage.py verify` followed by `python tools/manage.py duplicates`. Compare SHA-256 and byte lengths for each candidate. Check active references in source and release records before drawing conclusions about identical content.

## Prohibited actions

Do not delete, replace, rename or re-encode any asset, remove duplicate files, bundle management data or refresh an accepted baseline to conceal differences.

## Output

List changed or missing assets, exact duplicate groups and known consumers. Separate archival copies and build outputs from active source assets.

## Validation

Cross-check a candidate with `Get-FileHash -Algorithm SHA256 -LiteralPath $asset` after resolving its path. Record unavailable paths as unverified and leave ambiguous references intact.
