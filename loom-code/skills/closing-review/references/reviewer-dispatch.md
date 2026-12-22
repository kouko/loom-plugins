# Determine reviewer count and prepare packets

After Build commits completed functional content, run
`"<loom-code>/scripts/loom-python" --ready --script checked_readonly.py reviewer-count <change-id>`.

Only when it exits 0 with `status: passed`, dispatch `data.reviewer_floor`
fresh-context reviewers with distinct agent identities. On any other result
dispatch no reviewer, assume no default floor, report the diagnostic and its
suggested step without acting on it, and stop: no automatic retry or text
fallback. `finalize-review` recomputes the floor; never declare or override it.
When `reviewers` is skipped by the user's plain-words instruction, dispatch no
reviewer and pass no `verdicts`.
- Unless reviewers are skipped, resolve a selected second vendor from the
  standing fixed CLI, the per-change `ask` answer, or a committed
  `user-decided — second-vendor selection-confirmed: <vendor>` plan line, or a
  direct user request naming an outside coding agent for the active code branch.
  Record an accepted `ask` answer or direct request with that exact line in
  the plan's `## Risks`; when plan is skipped, record
  `- user-decided — second-vendor selection-confirmed: <vendor>` in the
  confirmed intent's `## Constraints` before reviewing. If a plan is created
  later, copy the selection into its Risks before review. The checker reads
  plan Risks first, then intent Constraints when the plan is absent or has no
  selection. Keep a direct request's verbatim quote and target in the JSON
  `authorization_source` at dispatch, with `selected_executor` set to the final
  user choice; a refused or superseded agent cannot fill the outside slot. The
  request is not an asked question in `## Questions asked`. Thus
  `reviewer-count`, finalization and attestation validation can recompute it.

Antigravity CLI has no verified second-vendor runner yet, so an agy host
probes no vendor: `suggest` and a declined `ask` continue without a second
vendor. A fixed CLI or an accepted `ask` answer cannot run on Antigravity CLI,
so Closing Review follows the existing review failure behavior: it reports the
blocker and never silently drops the second vendor.

- With no selection, do not start external execution. Compare the selected
  model's provider family with the current host model's family when that
  family is known; if they match, the selection is not independent and must
  not run as the outside reviewer. With a valid selection, retain
  at least one incumbent reviewer and dispatch an additional outside reviewer.
  A floor of one rises to two; at a higher floor, the outside reviewer may
  occupy one slot, but cannot replace the incumbent. Finalization requires
  both vendor families in distinct passing verdicts.

Reviewer independence is a quality requirement, not a ledger field. Give each
reviewer the branch base, changed paths, intent, spec when present, plan, and
the applicable lens from [the review lenses](lenses.md). Reviewers return the
structured YAML required by `<loom-code>/agents/reviewer.md`; the orchestrator converts
the accepted fields to the temporary JSON consumed by finalization.
For branch-end review, send both `reviewed_sha` (the diff base) and
`review_target_sha` (the committed HEAD being judged). Preserve the target in
the outside review's raw YAML and attributed verdict. Finalization requires it
to equal HEAD; later attestation validation allows publication-only commits
after that target while requiring the target to be an ancestor with the same
functional content digest.

Before dispatching the round's reviewers, run once at HEAD each adversarial
program whose command is not pytest, shell or direct execution, writing its
combined output to a temporary directory outside the repository. Hand the
reviewers those output paths together with the commit they ran at, HEAD (the
packet's `review_target_sha`); a returned confirmation's `reviewed_sha` names
that commit, never the packet's diff base.
