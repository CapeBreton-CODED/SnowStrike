# Snowstrike management migration • 31 December 2026

**Local management is operational.** Use [the new chat prompt](../NEW_CHAT.md) from the Snowstrike project root. The management version is 1.0.0. The scope of acceptance is local development. Production-wide data equality, real hardware and remote play remain unverified.

## Preservation

No original game source files, artwork, audio, assets, release packages, database schemas or existing release folders were changed during the migration. The migration made no writes to the production player database or its Windows recovery copy. The existing scheduled task continued independently. No game version was created, no service was deployed, and no DNS, VPS, authentication or schedule settings were changed.

The numbered game release remains 3.4. Development files identified as 3.5.0, including the War Page, were already present when the management directive arrived. They were preserved. The existing cloud Git checkout is on main at `30732cc35d35d842414cca2206a03d2f30d0ad7b` with six pending modifications and one untracked file. Its original [inventory](../manifests/SOURCE_MANIFEST.json) and after-check agree. The management repository is independent, on branch `snowstrike-management`, with no publication or remote push.

## Results and evidence

| Verification | Observed result |
|---|---|
| [Original manifests](../manifests) | 194 source and deployment files, 43 assets and 97 release or build files. All 334 SHA-256 values matched. All five duplicate asset groups were retained. |
| [Release history](RELEASE_HISTORY.md) | Eleven groups, covering five numbered release directories, four earlier mirror directories and two loose package sets. Historical archives passed CRC verification. Cloud worker matches are recorded where verified. |
| [Baseline](../reports/baseline.json) | 95,011,737,600 bytes free before snapshot. Verified archive of 631,127,825 bytes. Read back and restored 1,514 entries, including the committed Cloud Git history bundle. The 1,513 original files in scope had zero differences afterward. |
| [Before](../reports/regression-20261231T165032132307Z.json) and [after](../reports/regression-20261231T165437320998Z.json) | 147 of 147 Node tests passed on each run. Both PC build outputs matched their originals byte for byte. Application source, build dependencies and test profiles were isolated from the live game. |
| Visual comparison | Static solo War Page interior pixels matched at 1280 × 720, 390 × 844 and 844 × 390. Each entered a solo battle. This checks a specific screen and transition, not every animation or renderer. |
| [Management acceptance](../reports/acceptance.json) | Nineteen tests passed. The tool checked the local FTS5 index, prompt size, retrieval of three known decisions, Windows task, backup receipt, integration copies and skill discovery. No game writes. |
| [Connection registry](../config/database_connections.example.json) | Five environments documented. Hosted site public, latest saved version 7. Read-only health reported Snowstrike protocol 3 and account support. The local immutable SQLite check passed integrity, foreign keys, progression revision consistency, transient table exclusions and receipt comparison. |
| Startup backup | The Windows task was enabled with a boot trigger, unattended identity and five-minute repetition. A successful background check was observed. No reboot or signed export was initiated. |
| Knowledge | Local SQLite with FTS5, incremental source digests, duplicate detection, version history, curated attribution, release and dependency records, task and handover coverage. Retrieval was checked against War Page, snowman repair and startup backup. |

## Installed and tested

The three specialist roles have [ownership records](../TASKS.json), [role files](../agents) and reports [01](../reports/01.json), [02](../reports/02.json) and [03](../reports/03.json). Ten reusable skills were created and validated with skill-creator. A new Codex app-server process listed all ten enabled in the project. The installed project entry files include AGENTS.md, need_info.md, three TOML roles and twenty skill files. Copies are tracked under integration and skills. The local registry and direct-file instructions remain usable if a client does not offer native role selection.

The original thread remains intact, with 28 turn references captured at audit time. A browser verified the shared history. The private reference list, original directive and six user-supplied screenshots were preserved outside Git and search. No raw transcript, credentials, owner key, signing store or player records were included in the development knowledge base.

The first browser harness attempt could not complete in system Chrome. Its [report](../reports/regression-20261231T164825015961Z.json) is retained. The reviewed runner used cached Playwright Chromium and reproduced the same checks before and after installation. A temporary file link created by drive synchronization caused an initial safe refusal. Reads now recognize only the observed temporary pairing, and writes wait for a single file. Arbitrary hardlinks are still rejected. The project drive may sync management files. Keep private material off that drive and outside the index.

## Remaining boundaries

The live service may receive normal user changes. Its read-only health check cannot determine complete production parity. No live multiplayer session, physical phone, physical controller, native signing flow, VPS storage, pre-sign-in reboot or new chat's native custom-role invocation was tested. Local loopback tests and emulated touch are recorded separately. [Access notes](../../need_info.md) explain what would close each gap without sharing secrets. The deferred gameplay item is SS-005.

## Audit again

From this folder's parent run `python -B tools/acceptance.py` to compare the latest recorded local regression to the baseline and recheck integrity and skill discovery. Run `python -B tools/manage.py test` first for a fresh isolated run. Keep original reports immutable. Use [recovery instructions](RECOVERY.md) for the archive and Git history. A successful local check does not grant permission to deploy.
