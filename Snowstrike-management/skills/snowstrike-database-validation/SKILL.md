---
name: snowstrike-database-validation
description: "Validate the Snowstrike database registry, scheduled backup status and local recovery copy integrity without exposing player data."
---

# Snowstrike Database Validation

## Purpose and activation

Validate the Snowstrike database registry, scheduled backup status and local recovery copy integrity without exposing player data.

Work from `H:\cbcoded\GAMING\Snowstrike\Snowstrike-management` or the verified local management checkout containing `config/project.json`. Use the active task scope in `AGENTS.md`.

## Required inputs

Use the environment name, local connection registry and the user’s authorized read scope. Use the local Windows recovery copy when available.

## Permitted actions

Read `docs/DATABASE_LINKS.md` and `config/database_connections.example.json`. Run `python tools/manage.py db-check`. Check which copy, task registration, timestamp, integrity and schema evidence was observed. For a development checkpoint use `python tools/manage.py backup-check` separately.

## Prohibited actions

Do not write to a player database, download accounts, expose rows, request secrets, edit schedules, change schemas or infer live health from a local backup. Keep the development database separate.

## Output

Summarize verification time, environment, integrity, freshness, access gaps and the next safe check. Include no player identifiers or connection secrets.

## Validation

Distinguish read-only observations from prior reports. A registered startup task alone does not establish an unattended boot. Record live checks that were unavailable as unverified.
