---
name: snowstrike-regression-testing
description: "Run the isolated Snowstrike PC build, gameplay test suite and offline browser checks for a baseline or regression comparison."
---

# Snowstrike Regression Testing

## Purpose and activation

Run the isolated Snowstrike PC build, gameplay test suite and offline browser checks for a baseline or regression comparison.

Work from `H:\cbcoded\GAMING\Snowstrike\Snowstrike-management` or the verified local management checkout containing `config/project.json`. Use the active task scope in `AGENTS.md`.

## Required inputs

Use a reviewed local source checkout with the expected package scripts, installed dependencies, Node 24, npm and the matching Playwright Chromium runtime. Identify the baseline report if comparing runs.

## Permitted actions

Run `python tools/manage.py verify` and review unexpected source drift before executing. Run `python tools/manage.py test` in the management directory. The runner uses a disposable copy, test-only profiles and local multiplayer fixtures. Compare both build hashes and test totals, then compare `visual.screens` hashes at equal viewports and browser versions against the earlier report.

## Prohibited actions

Do not build over the original game, execute live test scripts, download dependencies automatically, change a baseline on failure or infer native performance from emulated input.

## Output

Give the unique regression report path, test totals, build match flags, browser coverage, visual comparisons and limitations.

## Validation

Review `ok` as well as every comparison. A standalone pass does not establish pixel equivalence. Separate missing prerequisites from failed assertions. If unexpected changes appear, preserve evidence and record a separate issue.
