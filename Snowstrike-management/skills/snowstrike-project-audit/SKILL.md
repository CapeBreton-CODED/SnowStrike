---
name: snowstrike-project-audit
description: "Audit Snowstrike inventory drift, source provenance, release integrity or the health of the management workspace."
---

# Snowstrike Project Audit

## Purpose and activation

Audit Snowstrike inventory drift, source provenance, release integrity or the health of the management workspace.

Work from `H:\cbcoded\GAMING\Snowstrike\Snowstrike-management` or the verified local management checkout containing `config/project.json`. Use the active task scope in `AGENTS.md`.

## Required inputs

Use the requested audit scope and the trusted checkpoint or baseline manifests, with local access to the corresponding paths.

## Permitted actions

Run `python tools/manage.py health` and `python tools/manage.py verify`. Inspect `python tools/manage.py inventory` for present-day inventory without changing the baseline. Check repository identity, branch and pending files against the stored metadata. Review discrepancies with the prior handover and active owners.

## Prohibited actions

Do not rewrite manifests to eliminate drift, reset or clean Git, discard uncommitted work, install packages or modify production systems.

## Output

Report verified scopes separately from added, changed, missing, inaccessible and excluded files. Give the affected owners and evidence paths.

## Validation

Match each reported mismatch by path and digest. Preserve the original evidence, pause the affected operation and route unexpected changes to recovery review.
