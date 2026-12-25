# Determine reviewer count and prepare packets

After Build commits completed functional content, run
`"<loom-code>/scripts/loom-python" --ready --script checked_readonly.py reviewer-count <change-id>`.

Unless it exits 0 with `status: passed`, dispatch no reviewer, assume no
default floor, report the diagnostic and its suggested step
without acting on it, and stop: no automatic retry or text fallback.
`finalize-review` recomputes the floor; never declare or override it.

Reviewer independence is a quality requirement, not a ledger field. Give each
reviewer the branch base, changed paths, intent, spec when present, plan, and
the applicable lens: `code`, `docs`, `spec`, `spec+adversarial`, `design`,
`principles` or `skill`. Reviewers read the lens definitions themselves and return the
structured YAML required by `<loom-code>/agents/reviewer.md`; the orchestrator converts
the accepted fields to the temporary JSON consumed by finalization.
A conforming verdict scores its lens's dimensions, gives every finding an
anchor and a concrete fix, and is no milder than its findings: any fatal or two
important ones mean `NEEDS_REVISION`, one important at least `PASS_WITH_NOTES`.
For branch-end review, send both `reviewed_sha` (the diff base) and
`review_target_sha` (the committed HEAD being judged). Finalization requires
the target to equal HEAD; later attestation validation allows publication-only
commits after that target while requiring the target to be an ancestor with the
same functional content digest.

Before dispatching the round's reviewers, write the planned review input (§5): each
reviewer's `reviewer`, `vendor` and `lens` without a verdict, and every
adversarial command. Then run
`"<loom-code>/scripts/loom-python" --repair finalize-review <change-id> --check --input <planned-json>`.
Dispatch nobody until it exits 0: correct the input, or return the change to
Build when the committed content is at fault. It runs no suite, adversarial
program or reviewer, though pytest may list tests, which imports them; it is
not review evidence.

Once `finalize-review --check` exits 0, dispatch all `data.reviewer_floor`
distinct reviewers concurrently in the same turn, unless the host lacks
concurrent execution support. With that check skipped, dispatch the
`reviewer-count` floor. Every reviewer is fresh-context with a distinct agent
identity.
