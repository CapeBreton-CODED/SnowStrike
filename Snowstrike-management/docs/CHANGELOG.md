# Development milestones

## Historical sequence • source and user requests

The original thread progressed from a third-person snowball battle to online team modes, AI substitution and cross-device play. Later requests added controller support, snow indicators, PC tuning, Glacier Cup, gear stats, repair, accounts and automatic recovery. This is a request sequence, not a set of independently verified deployment dates.

## Numbered releases • baseline observation

The release root contains Snowstrike 3.1, 3.1.1, 3.2, 3.3 and 3.4. See docs/RELEASE_HISTORY.md and manifests/RELEASE_MANIFEST.json for paths and checksums. Original creation timestamps do not prove a public release date.

## Working build • 3.5.0

The local package includes War Page source and test files. The prior checks/war35-node.log reports 147 passing Node tests. Treat this as a historical local result only. Use the migration's isolated regression reports for independent validation.

## Management migration • 2026-12-31

Added curated project history, requirements, decisions, a source map, local SQLite retrieval and versioned attribution. The management work has its own checkpoint and does not create a new gameplay version.

## War Page • 2027-01-01

The 3.5.0 development build now waits for the server to save gear and items before allowing confirmation. Both server implementations reject outdated starts from updated clients. Changes to teams and AI settings prompt the players to confirm again. The equipment picker compares the full five-stat totals. Keyboard, controller and compact touch layouts received focus and spacing fixes. The arena stops drawing while players prepare and redraws on resize and battle entry.

Use War Page Preview.cmd for an in-memory local session. All 150 automated tests passed in a disposable copy. The browser checks covered two temporary accounts, AI fill, synchronized inputs, recovery and Glacier Cup progression. See reports/war-page-20270101.json. No public deployment or native package was produced.
