---
name: snowstrike-project-recovery
description: "Verify a Snowstrike development checkpoint or rehearse recovery in isolation when investigating drift or preparing rollback."
---

# Snowstrike Project Recovery

## Purpose and activation

Verify a Snowstrike development checkpoint or rehearse recovery in isolation when investigating drift or preparing rollback.

Work from `H:\cbcoded\GAMING\Snowstrike\Snowstrike-management` or the verified local management checkout containing `config/project.json`. Use the active task scope in `AGENTS.md`.

## Required inputs

Use the checkpoint identifier or verified local checkpoint path, the affected scope and an explicit recovery objective. Read `docs/RECOVERY.md` before proceeding.

## Permitted actions

Check `python tools/manage.py backup-check "PATH"` against the chosen checkpoint and validate the manifest. For verified archives, run `python tools/manage.py recovery-test "PATH"` to rehearse isolated extraction. Capture the current drift via `python tools/manage.py verify`. Keep the comparison evidence for review.

## Prohibited actions

Do not restore over original paths, overwrite a release, reset Git, restore a production database or manipulate player data. A successful rehearsal does not authorize an in-place rollback.

## Output

Return the checkpoint identifier, integrity status, isolated recovery result, affected paths and any additional authorization required.

## Validation

Confirm all expected content passed checksum validation. Stop on a missing baseline, archive mismatch or unsafe destination. Preserve evidence and escalate only the affected step.
