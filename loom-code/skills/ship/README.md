# ship

[Loom](https://github.com/kouko/loom-plugins/blob/main/README.md) / [loom-code](../../README.md) / ship

Open or reuse a pull request awaiting merge for a change branch and observe the required CI checks.

## When to use

Use this after closing review, normally with a matching committed attestation. Opening the PR must be explicitly authorized, either by the intent’s recorded authorization or by one decision to open it for a legacy intent.

## What you get

A pushed branch, an opened or reused PR, a disclosure of locally computed verification status, and the observed CI result. At acceptance, the user sees the result and the acceptance test report when one exists.

## How to use

Install the plugin as described in its [README](../../README.md), then ask
your coding agent to use the skill. For example:

```text
Use loom-code:ship to open a PR for the reviewed change and watch its required checks.
Use loom-code:ship to correct this PR body without changing committed content.
Finish this branch and merge it.
```

## Boundaries

- Ship does not rerun functional tests or adversarial programs. Absent or stale verification is disclosed rather than invented.
- Opening the PR never authorizes merge; merge stays a separate user decision. Only after explicit maintainer acceptance may the flow use the separate land command; it never substitutes a direct gh pr merge. When the maintainer asks, in any words, to finish the change through its merge, that request counts as acceptance in advance. So does answering "yes, and merge once it passes" when confirming the requirements: the intent records it, so a new conversation merges without asking again, until the user withdraws it or the requirements change. Either way, Ship runs every remaining step, and land refuses the merge unless verification is valid, every recorded Acceptance status passed, the acceptance test report exists or was allowed to be omitted, and every UI flow in the spec, if it has any, is numbered and recorded as passed. A question in the report stops the merge only when it bears on an Acceptance line, reports that something that worked before the change has stopped working, or names a harm the change introduces, or when that is unclear; Ship lists the others in its final report.
- Functional or test fixes return to Build and the same bounded review episode. PR-text-only fixes can reuse matching evidence.
- GitHub protection changes and destructive cleanup need their own applicable authorization.

## Related skills

- [loom-code:closing-review](../closing-review/README.md)
- [loom-workflow:git-memory](https://github.com/kouko/loom-plugins/blob/main/loom-workflow/skills/git-memory/README.md)
- [loom-code:maintain](../maintain/README.md)

Runtime instructions: [SKILL.md](SKILL.md).
