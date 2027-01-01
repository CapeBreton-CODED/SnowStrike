---
name: snowstrike-session-handover
description: "Close or pause a Snowstrike development session with a concise handover, task updates and a verified checkpoint."
---

# Snowstrike Session Handover

## Purpose and activation

Close or pause a Snowstrike development session with a concise handover, task updates and a verified checkpoint.

Work from `H:\cbcoded\GAMING\Snowstrike\Snowstrike-management` or the verified local management checkout containing `config/project.json`. Use the active task scope in `AGENTS.md`.

## Required inputs

Use the current task IDs, actual changes and owners, test report references, unresolved blockers and next authorized action.

## Permitted actions

Review `python tools/manage.py tasks` and record authorized task updates. Checkpoint important evidence with `python tools/manage.py checkpoint` and verify it using `python tools/manage.py backup-check`. Run `python tools/manage.py handover --summary "verified result" --next "next action"` with specific facts, then `python tools/manage.py index` to refresh the local knowledge base.

## Prohibited actions

Do not replace decision history, mark untested work complete, copy private transcripts or secrets into notes, or use a handover to authorize a release.

## Output

Provide `handover/CURRENT_SESSION.md`, the checkpoint identifier, verification outcome, affected files or reports, remaining risks and next action.

## Validation

Read back the handover and run `python tools/manage.py bootstrap` to confirm the next chat can identify the active work and evidence. Flag any failed checkpoint separately.
