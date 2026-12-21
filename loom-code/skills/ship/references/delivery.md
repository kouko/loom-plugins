## Handoff

Before reporting that the PR is open and awaiting merge while the change remains identifiable,
run the shared read-only observation on every supported host:

```text
"<loom-code>/scripts/loom-python" --repair delivery --goal published --intent <absolute-intent-path> --json
```

Use `--goal merged` while the merged change remains identifiable on its retained
feature branch. After land confirms merge and completes cleanup for the same
change being reported, use that execution's full result, including exit status,
verification and cleanup outcomes, without rerunning a branch-dependent delivery
check. A return to the trunk is confirmed only by your own switch to it and a
check that it contains the merge. Preserve verification failures, partial cleanup and pending work; a
`Merged PR` line or `next: cd` hint alone is insufficient to establish completion.
If the original branch/worktree is gone after partial cleanup, follow the
applicable recovery procedure from a surviving repository.
Earlier success for another change supplies no evidence for current work.
Use `--goal local` only for an explicit local-only target.
Report the observed state, reason, next action and evidence; PR existence,
an agent's claim and stale remote-tracking refs cannot prove exact-head delivery.
Incomplete or unavailable evidence remains incomplete or unconfirmed, never
success.
Claude Code and Codex Stop hooks request at most one continuation for authorized
unfinished changes whose selected committed HEAD has matching verification and
no attributable pending work. Absent or stale verification, including explicit
skips without matching evidence, permits a silent pause before remote lookup;
explicitly opening the PR remains available with verification disclosure. Changed
HEAD or unavailable local evidence produces an unconfirmed diagnostic without
continuation. Matching review cannot establish whether a human answer is pending;
the reminder retains conditional guidance to stop and explain that boundary.
For eligible reminders, Claude uses normal additional context, while
Codex uses its supported blocking response. Repeated Stop is silent without
another delivery lookup; valid Claude background-task or scheduled-wakeup
metadata also permits a pause. Human decision boundaries and external blockers
may stop without claiming completion. Unavailable evidence produces a
non-continuing unconfirmed diagnostic.
OpenCode and Antigravity do not have verified termination enforcement;
use this same command and disclose that limitation rather than claiming a hook
blocked termination.

Report the attestation digest when one exists, else the verification status
`open-pr` printed, PR-opening checks, PR URL, CI state, and land's output.

After verified merge into main, follow land's printed `next:` destination
before further filesystem work when cleanup ran and printed one. If the
completed change has relevant research records, invoke `loom-code:engineering-research` by name
for its optional long-term preservation guidance. It checks enduring or
cross-repository value, merged revision and release-dependent evidence, and
prepares concrete candidate content, provenance, destination and scope before
asking for that instance's Vault-write consent. Prior task or merge permission
does not authorize a Vault copy. Declined consent, unavailable
Vault, pending release or failed cleanup never blocks original task completion;
defer preservation when its conditions are unmet. Ship remains usable without
loom-workflow or Obsidian.
