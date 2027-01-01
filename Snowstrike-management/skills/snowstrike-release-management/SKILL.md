---
name: snowstrike-release-management
description: "Verify or register a Snowstrike release already under the project root while preserving historical packages and provenance."
---

# Snowstrike Release Management

## Purpose and activation

Verify or register a Snowstrike release already under the project root while preserving historical packages and provenance.

Work from `H:\cbcoded\GAMING\Snowstrike\Snowstrike-management` or the verified local management checkout containing `config/project.json`. Use the active task scope in `AGENTS.md`.

## Required inputs

Use an existing game release folder directly under `H:\cbcoded\GAMING\Snowstrike`, the expected version, build evidence and any known source commit. Leave unknown provenance explicit.

## Permitted actions

Run `python tools/manage.py register 3.6` replacing the example number with the actual version to preview registration. Inspect package entries, timestamps, hashes and versions. When registration is requested and the preview is safe, repeat with `--write` and, when verified, `--commit SHA` to update the registry. Run `python tools/manage.py verify` and inspect `docs/RELEASE_HISTORY.md` and the release records.

## Prohibited actions

Do not create or overwrite a release, modify production identifiers, deploy, bump a gameplay version for management work, package the project root recursively or include private transcripts, management databases, secrets or player backups.

## Output

Report version, location, package digests, provenance, verification status and whether the registry changed.

## Validation

Check the version and direct-child path against existing releases. Stop on collisions, unsafe archive entries or incompatible evidence. Record missing commit provenance as unknown.
