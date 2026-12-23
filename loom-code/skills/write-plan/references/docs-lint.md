# `docs-lint: <command> | none — <why>`

`docs/loom/KICKOFF-DEFAULTS.md` may carry this line — a repo declaring
its own prose linter, which closing-review's reviewers trust (declared → no
style findings; `none` → style findings capped at `nit`).

This station never installs a docs linter and never asks about one on first
contact with a repo. When the line is absent, treat it as `none`;
there is no detection step.
