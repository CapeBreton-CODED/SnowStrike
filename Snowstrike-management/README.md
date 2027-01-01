# Snowstrike management · 1.0.0

Start a new chat with [NEW_CHAT.md](NEW_CHAT.md). Read [the current handover](handover/CURRENT_SESSION.md) and [the migration report](docs/MIGRATION_REPORT.md) for scope and evidence. The project root is `H:\cbcoded\GAMING\Snowstrike`. Open that folder in Codex or VS Code. The active game source, public service checkout and numbered releases are separate. [Project state](docs/PROJECT_STATE.md) explains where each lives.

## First minute

Double-click **Manage Snowstrike.cmd** for a read-only briefing. In the VS Code terminal the same launcher accepts a command, such as `& '.\Manage Snowstrike.cmd' verify`. From the management folder run the following for a topic-specific briefing.

```powershell
Set-Location -LiteralPath 'H:\cbcoded\GAMING\Snowstrike\Snowstrike-management'
python -B tools/manage.py bootstrap "snowman repair"
python -B tools/manage.py search "Glacier Cup" --limit 3
python -B tools/manage.py health
```

The tool runs locally with Python 3.12 or later, the standard library and Git. The offline game checks also need Node, npm, the existing locked dependencies and a cached Playwright Chromium runtime. The owner machine was tested with Python 3.15.1 and Node 24.22.0. There are no embedding fees or background management services.

## A normal development session

1. Start with the briefing. Check the role and task. Locate [current requirements](docs/REQUIREMENTS.md), [decisions](docs/DECISIONS.md), [architecture](docs/ARCHITECTURE.md) and relevant source through the returned attribution. Read original chat excerpts only to resolve an ambiguity.
2. Inspect uncommitted work. Run `verify` and save a `checkpoint` before authorized changes. Existing game releases are immutable. Record unrelated findings in [known issues](docs/KNOWN_ISSUES.md).
3. Use `tasks` to list assignments. For a newly authorized example use `task SS-006 --owner 03-validation --status active --title "Check offline build"`. Complete it with the same ID, owner and `--status done`. Other statuses are pending, blocked and deferred. Each transition preserves prior values. The lead coordinates shared files.
4. Run the applicable verification commands below. Reconcile only the changes your task authorized. Explain every unexpected difference and save evidence before considering recovery.
5. Add dated evidence, preserving prior decisions. Run `handover --summary "What was verified" --next "One specific next step"`. Previous handovers are archived. Run `index` after direct edits. End with `health`, a new `checkpoint` and `backup-check`. Record remaining access needs in [need_info.md](../need_info.md).

## Command reference

Use `python -B tools/manage.py` followed by the command. No arguments returns the briefing. Use `--help` for syntax. A nonzero exit means a failed check, missing input or refusal.

| Command | Outcome |
|---|---|
| `bootstrap "topic"` | Compact project state, handover, assignments, open tasks, latest local checkpoint record and up to four search hits. Flags unindexed edits. |
| `search "terms" --limit 5` | Retrieve attributed records. Search runs against local SQLite. |
| `index` | Initialize or incrementally refresh curated inputs. Changed sections get a new version. The live search excludes retired versions. |
| `tasks` and `task` | Read or update assignment records. Only use redacted titles. |
| `handover` | Read the current handover. Both summary and next arguments are required to save. |
| `inventory` | Recount mapped trees and historical packages as a preview. The initialization flag `--write` refuses to replace frozen manifests. |
| `verify` and `duplicates` | Rehash tracked source, assets and releases, compare Git and report duplicate asset groups. No file deletion. |
| `audit` | Compare the broader preserved originals and the hosting worktree with the first external archive. Intended future game edits will cause drift. |
| `db-check` | Inspect the owner PC's recovery copy, receipt and Task Scheduler settings. No network, player row output, refresh or schedule changes. |
| `test` | Build in a disposable profile, run existing tests and capture three offline browser comparisons. Unique evidence goes to reports. Review changes to scripts and tests before executing another version. |
| `register 3.6` | Preview a separately authorized, existing game release. Add `--write` to record only its metadata after review. Optionally pass `--commit SHA` when the archived worker matches. |
| `checkpoint` | Write a new verified local archive outside the game. No pruning or overwrite. |
| `backup-check` and `recovery-test` | Verify hashes or restore into a disposable directory. An optional checkpoint ID or direct checkpoint directory selects an older archive. |
| `health` | Check the local registry, roots, agent roles, skill copies, index and checkpoint record. Use dedicated verification commands for content integrity. |

Task, test, handover and release writes refresh the index. If a write succeeds but indexing is interrupted, retry `index` alone. A stale lock under logs should be reviewed against its recorded process ID before clearing it. A persistent link warning requires review of the file's identity. Never remove an unfamiliar link to force a run.

## Audit and integration

```powershell
python -B -m unittest discover -s tests
python -B tools/integrations.py --discover
python -B tools/manage.py verify
python -B tools/manage.py db-check
```

The three [role descriptions](agents) map to project-scoped TOML definitions in `..\.codex\agents`. The ten [skills](skills) have project-scoped copies in `..\.agents\skills`. Installation follows the [Codex skills reference](https://developers.openai.com/codex/skills/) and [custom agent reference](https://developers.openai.com/codex/subagents/). Local discovery uses a fresh Codex process and the skills/list request, without starting a chat. The bootstrap prompt also works by reading the local skill file. Some clients require reopening the project. No global configuration changes were made.

`tools/integrations.py` compares the 25 project entry files with their managed copies. `--write` installs missing entries and refuses differing files. When updating the project instructions or access note, review the two copies together. This avoids silently replacing a user's changes. Keep the management repository on its own branch. Review staged paths before committing. The knowledge database stays out of Git. A checkpoint preserves its revision history.

## Game release boundary

Always build from explicit game source allowlists. Never archive the entire project, the management tree, private recovery folders, credentials, transcript exports or a database. New releases must be fresh direct children named `Snowstrike X.Y` or `Snowstrike X.Y.Z` in the project root. Keep all historical packages untouched. Registration checks the version, known private filenames, archive paths, links, CRCs and embedded package metadata. It cannot recognize every secret embedded in an otherwise legitimate file. Inspect contents before distribution. This CLI does not package, publish or deploy a game.

See [release history](docs/RELEASE_HISTORY.md), [database connections](docs/DATABASE_LINKS.md), [knowledge sources](docs/CONTEXT.md) and [recovery instructions](docs/RECOVERY.md).
