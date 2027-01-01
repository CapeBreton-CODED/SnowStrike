# Source map

## Environment • development, release and cloud trees

The Windows working root is `H:\cbcoded\GAMING\Snowstrike`. Existing numbered releases live here. The editable local package is `H:\cbcoded\Slopware - Projects\Software_prompt-AI_Dev\Snowstrike` with build.mjs, package.json, src, tests, mobile and account-service. All short paths on this page refer to that package unless marked otherwise. `H:\cbcoded\software\Software_prompt-AI_Dev\Snowstrike` holds mirrors, older builds and the separate Snowstrike-Cloud Git working tree. Inspect each tree independently before development.

## Dependencies • game and build

package.json declares Three.js, ws, qrcode and bundled Barlow, Barlow Condensed and Changa One fonts. Build tooling uses esbuild and browser checks use Playwright. Consult package-lock.json for installed resolution. npm test selects tests/*.test.js. npm run build runs build.mjs and writes Snowstrike.html and SnowstrikeHost.cjs. npm start runs start.mjs. Build in an isolated copy during validation because these outputs can replace existing files.

## Scene, simulation and controls

src/main.js switches home, battle, pause and result states. src/world.js renders the arena. Check src/alpine.js, src/heroes.js and assets/effects.wav for scenery, characters and audio. src/battle.js owns impacts, terrain, walls and repair. src/config.js validates parameters. See src/ai-defaults.js, src/bots.js and src/cup.js for difficulty and tournament logic. Touch controls use src/touch.js and src/pad.js. Controller bindings use src/gamepad.js and src/padmenu.js. Verify native wrappers in mobile/android and mobile/ios before making platform claims.

## Controller and touch controls

src/gamepad.js reads sticks and button edges. src/padmenu.js handles controller focus and menu navigation. src/touch.js and src/pad.js provide the on-screen pad, with styling in src/pad.css and src/mobile.css. See tests/gamepad.mjs and tests/mobile.mjs for automation coverage. Browser-emulated inputs do not establish physical controller or device behavior.

## War Page preparation and inventory

The 3.5.0 development source adds src/warPage.js for team rosters and readiness, src/warGear.js for equipment comparisons, and src/warItems.js for item bonuses. The CSS entry point is src/style.css. Trace src/main.js through prepareSolo and rejoinLobby. Compare server.mjs with account-service/engine.js and account-service/room.js. Inspect tests/warProtocol.test.js, tests/warItems.test.js and tests/warFlow.mjs in an isolated environment. Run the source tree’s preview.mjs for the loopback account server on port 8817. It serves the current Snowstrike.html, uses SQLite in memory and marks responses for tests/warFlow.mjs and tests/warAccounts.mjs. tests/warControls.mjs starts a separate WebSocket room and an offline file page. Check src/padmenu.js for controller focus and src/main.js for the rendering pause during preparation.

## Multiplayer transport and state

src/network.js transforms the authoritative match state to the local player's viewpoint and smooths updates. src/rejoin.js handles recovery. PC hosts use server.mjs and WebSockets. src/cloud.js sends cloud commands over HTTPS to the play endpoint and supports native bridges. Compare account-service code with the Snowstrike-Cloud worker and drizzle migrations. The cloud scripts include compile.mjs, build.sh, preview.mjs and validate-artifact.mjs. Treat generated worker/index.js as a build artifact and preserve pending Git changes.

## Accounts, progression and data separation

src/sync.js handles account updates, src/rewards.js owns inventory and rewards, and src/gear.js defines gear and validates rolls. Inspect account-service/accounts.js and 0000_matches.sql, 0001_players.sql and 0002_limits.sql for application schema. They define matches, players, player_sessions, player_moves, online_results and request_limits. The recovery path uses account-service/copy.mjs and related automation. Check docs/DATABASE_LINKS.md for verification status. The knowledge database is a separate SQLite file and never joins to player tables.

## Startup backup and signed requests

account-service/copy.mjs signs the export request. account-service/snapshot.js verifies that request. This does not establish a digital signature over the resulting SQLite file. The client compares recovered counts with the summary. The Windows task, its installed scripts and the development copies may differ. Review the scheduled task and recovery-copy metadata without opening account records or invoking a transfer.

## Management search

tools/knowledge.py reads reviewed management records and selected metadata. database/schema.sql defines versioned records, current_records, assignments, decision_history, tracked_files and duplicates. FTS5 indexes only current entries when available. A literal substring fallback supports SQLite builds without FTS5. Changed sources are reconciled transactionally by record key. Search deduplicates repeated content and bounds excerpts. Asset duplicates are grouped by SHA-256 without modifying originals.
