---
name: snowstrike-bootstrap
description: "Start or resume a Snowstrike development chat with verified local state and a compact task-specific handover."
---

# Snowstrike Bootstrap

## Purpose and activation

Start or resume a Snowstrike development chat with verified local state and a compact task-specific handover.

Work from `H:\cbcoded\GAMING\Snowstrike\Snowstrike-management` or the verified local management checkout containing `config/project.json`. Use the active task scope in `AGENTS.md`.

## Required inputs

Use the active request or task ID, local project path and a readable management checkout. A topic is optional.

## Permitted actions

Read `AGENTS.md` and run `python tools/manage.py bootstrap "topic"` using the concrete task or omit the topic for general initialization. Check `docs/PROJECT_STATE.md`, `handover/CURRENT_SESSION.md`, relevant `TASKS.json` owners and the latest verified checkpoint. If context is sparse, search one specific term via `python tools/manage.py search "term"` and inspect the referenced current source or manifest. Open `..\need_info.md` for unresolved access dependencies.

## Prohibited actions

Do not load the entire transcript, assume another chat has drive access or act on stale completion claims. Starting a session grants no authority to edit gameplay or deploy.

## Output

Give the task, owner, current source and release distinction, checkpoint evidence, applicable decisions, next authorized step and any blockers.

## Validation

Check the referenced paths and dates. Report missing or stale evidence explicitly. If the project is unavailable, request a scoped local project connection without requesting private keys.
