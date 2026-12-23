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

Invoke the named [`loom-code:external-review`](../../external-review/SKILL.md)
skill and read it in full before disclosing anything to the user. Give it the
complete reviewer packet, including the same lens from `lenses.md`
and the same `../../../agents/reviewer.md` YAML contract used by incumbent reviewers.
For `code`, `docs`, `skill`, `spec` or `spec+adversarial` lenses, include the
public entry and full applicable
standards supplied by `loom-code:engineering-quality` from the active plugin
as a named provider bundle in the consented packet. The outside reviewer
consults that bundle independently; do not grant access outside the authorized
review root or substitute a summary for a required standard. If unavailable,
report the outside leg incomplete without a verdict.
A resolver result of `overrides: null` does not select an outside profile;
choose and verify a complete pair or report `EXECUTION_FAILED`. Never
substitute another pair after rejection.

## Authorize

When following that skill, the active review target is the active branch, and the
disclosure includes the `review_root` working directory. An earlier fixed setting
without these disclosures is insufficient; resolve its confirmation at the
existing intent decision point.

Once the user has authorized the review, check the record with
`external_review.py --check-consent` before the first outside call. Correct a
failing field only to what the user actually said. The check
never replaces authorization.

On Codex, run the installed runner outside the sandbox with narrowly scoped host
approval when the selected CLI requires the existing host login; denial is an
authorization blocker, never a login diagnosis.

## Validate the result

On completion, this station validates the raw YAML against
`../../../agents/reviewer.md`, attributes it to the selected model family, and accepts only a conforming verdict. One whole-output `yaml` or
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
