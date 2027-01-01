# Development recovery

## Verified starting point

The pre-migration checkpoint is `20261231-124534` under `%LOCALAPPDATA%\Snowstrike-Management\checkpoints`. It contains 1,514 entries, including the cloud Git bundle. SHA-256 of snapshot.zip is `1cf8f3a0b0120eb11b526363b3a52e98f844b56e14b7f37a28e0c8673da88ddd`. The archive was read back and extracted to scratch. Every entry matched the recorded checksum. The private history folder next to it keeps the directive, six supplied images and turn references with a separate checksum list. Keep these confined to the owner profile. The original [conversation](codex://threads/01a2a922-d160-7ed1-ba98-7e1759cc966d) remains in Codex.

## Check a checkpoint

Run from the management folder. Omitting the ID selects the newest completed snapshot. The creation command checks free space, archives the worktrees and Git history, verifies the result, then records a completion marker. Interrupted directories without that marker are never selected automatically.

```powershell
python -B tools/manage.py backup-check 20261231-124534
python -B tools/manage.py recovery-test 20261231-124534
python -B tools/manage.py verify
python -B tools/manage.py audit
```

The recovery test checks the manifest and archive hashes, rejects unsafe names, extracts only to a new temporary directory, rehashes each file and verifies bundled Git history. For a post-install checkpoint it also checks the restored knowledge database. Scratch output is temporary. There is no automatic restore into an active project.

## Recover a lost management session

1. Stop only the affected management operation. Save current changes in a fresh checkpoint if readable. Keep both the chosen checkpoint and your current evidence. Do not reset the cloud repository or overwrite a release.
2. For missing search data, first run `index` from the existing management tree. The curated notes regenerate current search records. If prior revisions matter, use a verified post-install snapshot. The initial archive predates this management directory.
3. For a damaged tree, verify a post-install archive, then open its ZIP from the private checkpoint directory. Extract into a new empty owner-only folder. Compare the affected file hashes with manifest.json. For management Git history, clone `history/management.bundle` into a new empty review directory and compare it to the recovered management folder. The management database is separately stored at `management/database/knowledge.sqlite`.
4. Test the recovered copy before directing future chats to it. Keep damaged files for diagnosis. Restore only a specifically approved file to its reviewed destination. Never run two writers on the same database. Rebuild from curated inputs if the SQLite integrity check fails. Verify `health` and `backup-check` afterward.
5. For a management rollback, first compare `tools/integrations.py` with the installed files. Review the local management Git history and create an isolated checkout of the desired revision. Revert only confirmed management changes. If completely disabling the integration, preserve a checkpoint and move aside only matching management-created entries listed in that script. Do not move the release tree or unrelated agent configurations.

## Original source and data boundaries

The archive keeps original relative paths under project, source and mirror. The cloud working files are under mirror/Snowstrike-Cloud. The verified Git bundle supplies committed history. Working edits, including untracked files, come from the archive. Restore into a separate checkout and compare before restoring specific work. Dependencies can be recreated from the lockfile. The development snapshot excludes installed dependencies, emulator state, selected generated caches, personal logs, signing material and private player databases. It retains game sources, assets, releases and historical test artifacts. It is a local recovery point, with no off-machine disaster recovery guarantee.

The existing player backup runs separately. See [database links](DATABASE_LINKS.md) and the released VPS instructions. Run `db-check` to review the recovery copy without signing requests or reading player records into management. Never point development knowledge tools at a player database. Live restoration, replacement of a player copy and any server migration require separate approval and a validated private recovery procedure.
