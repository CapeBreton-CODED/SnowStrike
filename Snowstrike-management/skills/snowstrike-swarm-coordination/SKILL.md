---
name: snowstrike-swarm-coordination
description: "Coordinate Snowstrike work with named owners, separate write scopes, task tracking and evidence-based handovers."
---

# Snowstrike Swarm Coordination

## Purpose and activation

Coordinate Snowstrike work with named owners, separate write scopes, task tracking and evidence-based handovers.

Work from `H:\cbcoded\GAMING\Snowstrike\Snowstrike-management` or the verified local management checkout containing `config/project.json`. Use the active task scope in `AGENTS.md`.

## Required inputs

Use the authorized objective, current task IDs, write boundaries and agent availability. Check `AGENTS.md`, the role records in `agents/` and `python tools/manage.py tasks` first.

## Permitted actions

Assign context and decisions to `01-context`, inventory and infrastructure to `02-infrastructure`, and independent validation to `03-validation`. Confirm ownership before concurrent edits. The coordinator serializes shared updates with `python tools/manage.py task ID --owner OWNER --status STATUS --title "title"` using real task values and a supported state from `pending`, `active`, `blocked`, `deferred` or `done`. Keep findings and test references in separate structured handovers.

## Prohibited actions

Do not run overlapping writers, treat an assignment as authority for production access or create extra agents during this three-agent migration. If concurrency is unavailable, run roles sequentially and disclose that.

## Output

Give task IDs, responsible owners, write scopes, dependencies, report paths, unresolved risks and the next owner.

## Validation

Re-read `python tools/manage.py tasks`, check for conflicting ownership and validate completion against actual files or test results. Keep unverified work open.
