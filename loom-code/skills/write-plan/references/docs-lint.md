# `docs-lint: <command> | none — <why>`

`docs/loom/KICKOFF-DEFAULTS.md` may carry this line — a repo declaring
its own prose linter, so the closing-review station's reviewer contract can
trust it instead of raising style findings itself (declared → no style findings;
`none` → style findings capped at `nit`).

This station never installs a docs linter and never asks about one on first
contact with a repo. When the line is absent, treat it as `none` — there is
no detection step for it the way there is for `package-tests:`.
