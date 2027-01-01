# Open questions and validation gaps

## War Page release remains pending

On 1 January 2027 the 3.5.0 War Page passed local game, browser, account and simulated input tests. See reports/war-page-20270101.json. Public deployment, native repackaging, physical controller tests and real phone-to-PC tests remain outstanding. The latest numbered release is 3.4. Before publishing, compare the local account-service modules with the cloud worker and build the browser and server from compatible sources. Older clients can omit readiness versions and legacy hosts can be implicitly ready.

## Source and cloud working copies

The local development tree and the cloud Git checkout are distinct. The cloud checkout held pending changes at migration start. Compare the checkpoint, manifest and Git status before any rebuild. Do not discard generated worker changes or assume the Git commit identifies all working files.

## Comparison with the migration baseline

The 1 January check reported 14 changed and four new development files. The unrelated loose file project/0.26.0 was already present at the start of this continuation. It was left untouched. The original management manifests remain frozen. No file was missing and the cloud Git comparison passed.

## Service verification scope

A local schema and a healthy local recovery copy do not establish the current hosted state, a functioning VPS, or a pre-sign-in run after an actual reboot. Use docs/DATABASE_LINKS.md, the migration report and the root need_info.md for verified status. Record new defects with reproduction evidence and wait for separate authorization to fix game code.
