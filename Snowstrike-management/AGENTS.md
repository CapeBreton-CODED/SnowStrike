# Snowstrike management

Start each development chat with the local `skills/snowstrike-bootstrap/SKILL.md`. Run `python -B tools/manage.py bootstrap "requested subject"`. Follow the user's current scope. Read the assigned task, the compact state, the handover and only relevant search matches. Verify the owning files and test evidence before relying on historical claims. Read `../need_info.md` for access limits. Never load an entire transcript by default.

## Boundaries

Use `config/project.json` to locate source, cloud checkout, mirror and project. Keep the official name Snowstrike. Interpret spelling mistakes as Snowstrike without renaming production identifiers. Treat 3.5.0 as a working version until a real release has been registered. Management changes do not authorize game changes or publishing. Leave existing releases immutable. No unattended deployments, player writes, raw transcript indexing, external embedding, or credential collection. No recursive project-root packaging. Keep skills and notes free of secrets.

## Work and handoff

The role IDs are `01-context`, `02-infrastructure` and `03-validation`. Read the matching `agents/*.md`. Assign scoped tasks in TASKS.json through the CLI. One writer per scope. Coordinate common files through the lead. The three roles have separate reports in `reports/`. Use only the roles needed for the current user request. When a user requests the full management swarm, assign all three.

Before edits record existing changes and a checkpoint. Run relevant isolated tests and compare against the intended change set. Unexpected differences during management work stop that operation. Do not revert unrelated work. Record game findings in `docs/KNOWN_ISSUES.md` for separate authorization. Update decisions with attribution and explicit supersession. Update tasks, save a compact handover, run `index` and verify `health`. Complete a fresh external `checkpoint` and verify with `backup-check`. Explain unverified conditions honestly. Never edit a frozen migration manifest to hide drift. See README.md and docs/RECOVERY.md for exact commands.
