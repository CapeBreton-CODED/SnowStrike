# Database and backup map

The environment registry is [database_connections.example.json](../config/database_connections.example.json). Entries describe connection methods and verification boundaries. No entry contains authentication material. Recheck deployment status and the latest backup receipt before relying on a previous result.

## Environment · Hosted multiplayer

The game client in src/cloud.js pins the public Snowstrike Sites origin. The Sites deployment binding and account-service/app.js route the game through the worker's env.DB SQLite-compatible connection. The coordinating operator verified deployment 7 and the public health response during migration on 31 December 2026. Health reports game protocol 3 and account support 1. It checks access to the players and matches tables. It cannot establish a complete backup or prove what individual records contain.

The SQL sources under account-service and the Cloud checkout's drizzle directory describe six tables. This is schema evidence from files. Do not treat it as direct inspection of production rows.

| Table | Purpose | Scheduled copy |
|---|---|---|
| players | Account and progress documents including gear, XP and chest spending | Included |
| player_moves | Receipts for individual progress actions and retries | Included |
| online_results | Per-player online performance, XP and standings inputs | Included |
| matches | Active multiplayer room state | Excluded |
| player_sessions | Expiring device sign-ins | Excluded |
| request_limits | Account throttling and replay protection for exports | Excluded |

The snapshot downloader signs short-lived requests in the existing owner environment. The service checks those signatures and limits export pages to the three included tables. The download also updates replay receipts in request_limits. A manual export is therefore outside a read-only audit. The local receipt stores a checksum of the downloaded database. It does not certify a separate digital signature on that file.

## Environment · Windows recovery

The owner PC stores its replica in `%LOCALAPPDATA%\Snowstrike\PlayerData\Snowstrike.sqlite`. The adjacent BackupTools folder runs independently from the development tree. Keep the entire player data directory private and outside the management index, Git, game packages and management checkpoints. Never display user records, read sign-in secrets or copy the export key as part of a development session.

Inspection of the installed Snowstrike Player Backup task found enabled boot and repeating five-minute triggers. The last completed run returned success and the background status recorded a successful check on 31 December 2026. The coordinating operator separately verified local replica health. This audit did not reboot Windows or witness execution before sign-in. Do not infer a new full download from each successful check.

The existing backup program compares totals and verifies checksums, SQLite integrity, references, revisions and transient-table exclusions. Changed copies may be retained in its private history. Inspect only an idle file with the management replica check. A recovery rehearsal must use a private disposable copy. Keep the existing job, retention and owner identity intact.

## Environment · Future VPS

The released 3.4 Snowstrike-VPS kit and current account-service source contain migrations and a Node server. The Dockerfile expects a persistent /data directory, PLAYER_DB pointing to /data/Snowstrike.sqlite, an internal port of 8818 and a final HTTPS PUBLIC_ORIGIN. The server checks that an existing database file is available. No VPS connection, write, domain change, container setup, volume validation or data transfer occurred in this audit. A future move requires explicit authorization and verified independent recovery. Use the released VPS-MIGRATION.md as historical guidance and recheck the current service source before any cutover.

## Environment · Development only

The Cloud preview script binds loopback and initializes an in-memory SQLite database using drizzle migrations. Use synthetic data in disposable copies. The management knowledge database lives separately in database/knowledge.sqlite and indexes only curated management sources. The inventory and indexing tools have no need to contact production.
