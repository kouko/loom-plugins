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
structured YAML required by `<loom-code>/agents/reviewer.md`, which defines a
conforming verdict; the orchestrator copies every returned field to the
temporary JSON consumed by finalization.
For branch-end review, send both `reviewed_sha` (the diff base) and
`review_target_sha` (the committed HEAD being judged). Finalization requires
the target to be HEAD or an ancestor of it with the same functional content
digest, so publication-only commits after the review need no new one.
When the repository declares a locked test environment prefix (for example,
`uv run --isolated --with-requirements ...`), include that prefix in each
reviewer's packet for running changed test files only (never the full suite);
read-only or sandboxed reviewers unable to execute score `PASS_WITH_NOTES`
naming the limit without downgrading independently established blockers.

Before dispatching the round's reviewers, write the planned review input (§5): each
reviewer's `reviewer`, `vendor` and `lens` without a verdict, and every
adversarial command. Then run
`"<loom-code>/scripts/loom-python" --repair finalize-review <change-id> --check --input <planned-json>`.
Dispatch nobody until it exits 0: correct the input, run §3 when it lists
`finalize.acceptance`, or return the change to Build when the committed content
is at fault. It runs no suite, adversarial
program or reviewer, though pytest may list tests, which imports them; it is
not review evidence.

Once `finalize-review --check` exits 0, dispatch all `data.reviewer_floor`
distinct reviewers concurrently in the same turn, unless the host lacks
concurrent execution support. With that check skipped, dispatch the
`reviewer-count` floor. Every reviewer is fresh-context with a distinct agent
identity.
