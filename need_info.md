# Snowstrike access and evidence gaps

Local development can start with [the new chat prompt](Snowstrike-management/NEW_CHAT.md). None of the following grants permission to publish, switch hosts, change accounts or run tests against real players. Keep passwords, keys and codes out of chat and Git.

## Historical access confirmed

The [original thread](codex://threads/01a2a922-d160-7ed1-ba98-7e1759cc966d) and [historical share](https://chatgpt.com/s/cx_6b36483fbe248191823c10e03cc53e63) were available during the migration. The shared conversation requires a browser to render. The source may contain private information. Use targeted lookups and record only redacted decisions.

## Future VPS and live data

**Missing evidence** — the deployment destination, active hostname, persistent volume and production-wide database comparison are unverified. The local transfer kit, scheduled recovery copy and public health endpoint are available. Server-side comparison and any later cutover require separate authorization.

1. In the hosting panel, identify the intended VPS, final hostname and the volume holding the restored database. Obtain the provider's host key fingerprint for that machine from a trusted console.
2. Keep any private SSH key in the local SSH agent. If a read-only deployment audit is wanted, authorize a scoped read-only server identity and provide the local SSH alias and approved paths. No root credentials are required.
3. For a comparison of live data, obtain a provider-side read-only integrity report or a redacted set of aggregate checksums through an authorized administrator. Supply the report through a private read-only local file. Do not attach a player database to chat. A live service may change independently during testing.

## Hardware and hosted match tests

**Missing evidence** — emulation and loopback checks cannot confirm a physical phone, controller, remote crossplay or a real pre-sign-in boot. These checks are optional for local management and required before making claims about those environments.

1. For hardware coverage, connect the test phones and controller and identify the authorized test build. Use an isolated multiplayer environment with disposable profiles for cross-network checks. Keep device pairing codes and signing keys local.
2. At the next ordinary restart, leave the machine at the login screen for one backup interval. Then sign in and compare the last background success time with the boot and sign-in times using the existing backup status tool or Task Scheduler history. No change to scheduling is necessary.
3. Record pass/fail observations, build version and timestamps only. For a future chat without filesystem access, open the local Snowstrike folder in Codex and grant scoped access to the relevant development paths. Do not upload the project root as an archive.

## New chat role selection

**Missing evidence** — a fresh local Codex process found all ten skills, and the three project roles are defined. Launching a custom role from a different future chat depends on that client's project support. No credentials are needed.

1. Open the Snowstrike project root in the local client. Use the prompt in Snowstrike-management/NEW_CHAT.md.
2. If a role is unavailable, use the corresponding Snowstrike-management/agents Markdown file and shared task ID. A local skills audit is available through python -B tools/integrations.py --discover from the management directory.
3. Report only the client version, role name and a redacted error if native selection remains unavailable. This affects automatic role selection only.
