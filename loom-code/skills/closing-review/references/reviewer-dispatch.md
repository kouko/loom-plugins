# Determine reviewer count and prepare packets

After Build commits completed functional content, run the `--ready`
`checked_readonly.py reviewer-count <change-id>` command under
[Checked read-only calls](cli-results.md#checked-read-only-calls).

Use only accepted JSON with exit 0 and `status: passed`: its positive integer
`data.reviewer_floor`, tied to the unchanged `data.change_id`, determines how
many fresh-context reviewers with distinct agent identities to dispatch. The
consumer validates these fields before emitting them and adds `--json` itself;
do not parse success prose. Valid usage/internal errors, invalid observations
or startup failures dispatch no reviewers and supply no default floor. Report
the diagnostic and stop this prerequisite; no automatic retry or text fallback.
This ready-mode call reuses the runtime prepared by `sync-trunk`. A readiness
failure retains the launcher's repair guidance.
After accepting the core result, present applicable `suggested_next` only when
it is a nonblank string, as advisory content; otherwise retain the original
diagnostic. Advice does not set a reviewer floor, authorize dispatch or permit
automatic execution, retry or text fallback.
The checker derives the
floor from the cumulative branch delta and fails closed to two when it cannot
classify the whole change. `finalize-review` recomputes the same policy, and
the PR's verification status reports a mismatch as `stale`; the orchestrator
never declares or overrides it. When `reviewers` is skipped by the user's plain-words
instruction, dispatch no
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
