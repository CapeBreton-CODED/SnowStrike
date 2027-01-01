# Snowstrike release history

The release destination is `H:\cbcoded\GAMING\Snowstrike`. Windows resolves the existing folder with capital S in Strike. Keep all existing names. New game releases follow `Snowstrike X.Y` or `Snowstrike X.Y.Z` as direct children. The working package currently reports 3.5.0. There was no 3.5 release directory when the baseline was captured on 31 December 2026. The independent management version has no bearing on game versioning.

## Evidence from the migration baseline

The table lists source package versions, latest member modification dates in UTC and SHA-256 prefixes for each group. Dates indicate filesystem metadata, which may reflect a later copy. The commit column applies only to the bundled Cloud worker. Full hashes, member paths, timestamps and verification scope are in `manifests/RELEASE_MANIFEST.json`. Source archives are identified by their internal package.json. ZIP and APK members passed CRC checks.

| Root | Location | Package version | Latest UTC | Files | Tree SHA-256 prefix | Cloud commit |
|---|---|---|---|---:|---|---|
| mirror | v1-offline | 1.0.0 | 2026-12-28 | 5 | 3aac9065d0ea | Unknown |
| mirror | v2-online | 2.0.0 | 2026-12-29 | 7 | 0c3cf715aa05 | Unknown |
| mirror | v2.1-coop | 2.1.0 | 2026-12-29 | 7 | cbac9fce591b | Unknown |
| project | Loose packages | 2.1.0 | 2026-12-29 | 2 | a8d2dd993647 | Unknown |
| mirror | v3.0-before-cloud-apps | 3.0.0 | 2026-12-30 | 6 | ea2638ee56cb | 3f3b64a6 |
| project | Snowstrike 3.1 | 3.1.0 | 2026-12-30 | 8 | 907d86e5d1a7 | 130b448c |
| project | Snowstrike 3.1.1 | 3.1.1 | 2026-12-30 | 10 | 3ec0451a0feb | 16316071 |
| project | Snowstrike 3.2 | 3.2.0 | 2026-12-30 | 15 | a3072fca58cf | 001ff999 |
| project | Snowstrike 3.3 | 3.3.0 | 2026-12-30 | 16 | 7fbee8baca35 | 6b62daa4 |
| project | Snowstrike 3.4 | 3.4.0 | 2026-12-31 | 36 | 3951ae37060f | 30732cc3 |
| mirror | Loose packages and compiled game | 3.4.0 | 2026-12-31 | 7 | fe066aef96d5 | 30732cc3 |

A group digest hashes lines sorted by relative path. Each UTF-8 line contains the member SHA-256 hex value, two spaces, the root-relative path using forward slashes and a line feed. A release folder includes artwork. Loose groups include root game archives and compiled game files only. Duplicate asset hashes are expected across releases. Keep all copies until an authorized project change establishes that a file is redundant.

## How to verify provenance

- Read the four paths from `config/project.json`. The active developer tree contains src, build scripts, account-service, tests and package metadata. The mirror contains outputs, earlier releases and a separate Snowstrike-Cloud checkout. Neither game source nor the release destination had an enclosing Git repository.
- The Cloud checkout was on main at 30732cc35d35d842414cca2206a03d2f30d0ad7b with six modified files and one untracked worker file. Its worktree, including that file, is included in the baseline. The source manifest records refs, changes and commit IDs without remote URLs. Leave this checkout and its deployment state untouched.
- Commit matching compares the complete archived Snowstrike/Snowstrike-Cloud/worker/index.js byte stream with each Git revision of worker/index.js. A unique matching commit proves that file's identity only. Release checksums do not prove successful runtime operation or publication.
- The three manifests use disjoint file categories. Generated dependency, verification and mobile build directories have supplemental counts in the source manifest. The generated Android APK itself is hashed. Host logs, private state, Git internals, management files and linked paths are excluded. See the checkpoint report for coverage outside the primary inventory.

## Future registration

First verify the baseline and preserve any separate authorized source work. Review an already-built game package in a fresh direct child directory. Prepare distribution from an explicit list of game assets and sources only. Never recursively zip the project root. Check package contents for private data and secrets, since path filtering alone cannot detect private material embedded in otherwise innocuous files.

The registration utility defaults to a dry run. Supply the numeric directory suffix, for example 3.6. It checks archive names, traversal, symlinks, private paths, duplicate versions, CRCs and the packaged version where available. Pass a Cloud commit only if the archived worker uniquely verifies it. The explicit apply operation changes only `manifests/RELEASE_REGISTRY.json` and leaves the original manifests intact. Reverify and index the registry. Publishing and copying binaries are separate operations that require release authorization.
