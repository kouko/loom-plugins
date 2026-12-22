## Record the selection

Before reviewing, record an accepted `ask` answer or direct request as
`- user-decided — second-vendor selection-confirmed: <vendor>` in the plan's
`## Risks` or, when plan is skipped, in the confirmed intent's
`## Constraints`. If a plan is created
later, copy the selection into its Risks before review. The checker reads
plan Risks first, then intent Constraints when the plan is absent or has no
selection, so `reviewer-count`, finalization and attestation validation can
recompute it. A refused or superseded agent cannot fill the outside slot. A
direct request is not an asked question in `## Questions asked`.

Antigravity CLI has no verified second-vendor runner yet, so an agy host
probes no vendor: `suggest` and a declined `ask` continue without a second
vendor. A fixed CLI or an accepted `ask` answer cannot run on Antigravity CLI,
so Closing Review follows the existing review failure behavior: it reports the
blocker and never silently drops the second vendor.

Compare the selected model's provider family with the current host model's
family when that family is known; if they match, the selection is not
independent and must not run as the outside reviewer. With a valid selection,
retain at least one incumbent reviewer and dispatch an additional outside reviewer.
A floor of one rises to two; at a higher floor, the outside reviewer may
occupy one slot, but cannot replace the incumbent. Finalization requires
both vendor families in distinct passing verdicts under one shared lens.

## Prepare the packet

For the selected outside reviewer, invoke the named
[`loom-code:external-review`](../../external-review/SKILL.md) skill. Give it the
complete reviewer packet, including the same lens from `lenses.md`
and the same `../../../agents/reviewer.md` YAML contract used by incumbent reviewers.
For `code`, `docs`, `skill`, `spec` or `spec+adversarial` lenses, include the
public entry and full applicable
standards supplied by `loom-code:engineering-quality` from the active plugin
as a named provider bundle in the consented packet. The outside reviewer
consults that bundle independently; do not grant access outside the authorized
review root or substitute a summary for a required standard. If unavailable,
report the outside leg incomplete without a verdict.
Supply an explicit executor, model, effort and model-provider family. A
resolver result of `overrides: null` does not select an outside profile;
choose and verify a complete pair or report `EXECUTION_FAILED`. Never use
the external CLI's default model or effort and never substitute another pair
after rejection.

## Disclose and authorize

Before any network-backed discovery, probe or review, give the user the
cost, vendor-egress, `review_root` working directory, local-execution,
`filesystem_access_outside_root`, and `filesystem_write_not_guaranteed`
disclosures and retain `authorization_source` in the external skill's complete
JSON consent record. A direct user request naming the outside coding agent
and an unambiguous active branch authorizes one review without a second yes/no
checkpoint; interpret the full request, including any refusal or correction,
then quote it verbatim with its target, bind `selected_executor` and `executor` to the final choice,
show the disclosures, and record their flags as shown rather than separately
acknowledged. Immediately before each owner call for outside discovery or
execution, re-evaluate the latest user choice across all conversation turns
available then. Refresh the final-choice record, or invalidate a stale approved
record after cancellation, replacement, or ambiguity. One execution call runs discovery, preflight,
and review consecutively. Handle a new user turn received during that call
before the next outside call; material already sent cannot be recalled. The
working directory does not confine
the CLI's file reads or guarantee it cannot write files. An earlier fixed
setting without these disclosures is insufficient; resolve its confirmation
at the existing intent decision point. If the provider or target is ambiguous,
or material scope expands beyond the active task, obtain the missing choice
before dispatch. A changed executor or `review_root` requires renewed
authorization. Pass the consent record and exact root to the shared
runner. A missing or stale record prevents execution. Once the user has
authorized the review, check the record with `external_review.py --check-consent`
as that skill describes, before the first outside call. It names the first
failing field and launches nothing; correct that field only to what the user
actually said. It never replaces authorization. On Codex, run the installed runner outside the sandbox with narrowly scoped host approval when
the selected CLI requires the existing host login; denial is an authorization
blocker, never a login diagnosis.

## Continue in the same turn

Continue in the same active turn after disclosure for a clear direct request,
through discovery, preflight, execution and the owning review's result validation.
Reuse the existing authorization instead of waiting for another user answer.
Keep the consent record distinct from host execution approval; it does not
grant that approval. Carry the original user request, exact review target,
destination vendor and minimized packet scope into any required narrowly scoped
host execution request through the host's existing request mechanism. Respect
the host's decision.
Report a required second user answer as failed uninterrupted-execution acceptance,
even when the host requires that answer before execution.
Do not end the turn at disclosure, ask whether to send the scoped material, or
make a second answer a condition of starting. Report an actual host refusal as
an incomplete review and preserve the refusal instead of attempting a bypass.
Cancellation, ambiguity and material scope expansion still follow the choice
rules above; this continuation rule grants no additional access or retry.
The fresh-authorization retry rule below applies outside this initial execution.

## Validate the result

The shared runner returns execution status, evidence and raw review output;
it does not judge the review. A failed probe or review is a distinct outside
failure and supplies no verdict. On completion, this station validates the
raw YAML against `../../../agents/reviewer.md`, attributes it to the selected model
family, and accepts only a conforming verdict. One whole-output `yaml` or
`YAML` fence and nonempty finding text without a Conventional Comments label
are accepted without changing their content. Every finding still needs a
nonblank path with a positive line number or nonblank quote; dimension scores
must meet their findings' severity, and the overall verdict must agree with
the scores and findings. For outside results, a dimension may use an exact
canonical score followed by ` — ` and nonblank rationale. Copy the full
dimension score strings and `notes` into the attributed verdict, besides its
ordinary fields, for comparison with the raw YAML, and preserve
`review_target_sha` in both; use only the canonical score token for finding severity and
overall-verdict consistency. The overall verdict remains a bare canonical
token. Blank or ambiguous scores are rejected. Duplicate YAML mapping keys
at any depth are rejected.

Malformed output, an unavailable executor or another transient failure before
a conforming verdict may be retried once
for the same digest and reviewer identity, but every repeat outside execution
is a newly authorized review with a fresh preflight, asked of the user. That
retry is not a review round; a second failure ends the episode as
`EXECUTION_FAILED`. For `probe-rapid-refill-breaker` or `review-rapid-refill-breaker`, report
an incomplete review and inspect private diagnostics before requesting that
new authorization.

The accepted outside verdict carries the completed runner result to
`finalize-review`; it checks the raw YAML against the attributed lens,
verdict, dimension scores, findings and notes, then stores a receipt bound to
the unmodified raw-output digest with executor, model, effort, family and
reviewer identity in the attestation. A vendor label without this receipt is
not a completed outside review.
