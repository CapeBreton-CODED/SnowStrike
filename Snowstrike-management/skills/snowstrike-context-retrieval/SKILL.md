---
name: snowstrike-context-retrieval
description: "Recover relevant Snowstrike decisions, requirements, architecture or test evidence from local project knowledge for a specific question."
---

# Snowstrike Context Retrieval

## Purpose and activation

Recover relevant Snowstrike decisions, requirements, architecture or test evidence from local project knowledge for a specific question.

Work from `H:\cbcoded\GAMING\Snowstrike\Snowstrike-management` or the verified local management checkout containing `config/project.json`. Use the active task scope in `AGENTS.md`.

## Required inputs

Use the exact development question, a short search phrase or a task identifier and an accessible management database.

## Permitted actions

Run `python tools/manage.py search "term"` with a concrete term from the request. Read the cited current file or narrowly scoped document section. Use `docs/DECISIONS.md` to resolve competing decisions, and verify the implementation separately. If indexing is authorized and content is stale, run `python tools/manage.py index` and repeat the query.

## Prohibited actions

Never send raw chat history, credentials, account records or recovery data to an index or external service. Do not infer that an old answer describes the current code.

## Output

Return a compact set of relevant source paths, dates or versions, decisions, implementation evidence and unresolved questions.

## Validation

Check that at least one reference supports each material claim. Flag a zero-result query, then try a more specific feature name or inspect the known source directly.
