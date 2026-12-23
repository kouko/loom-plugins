## 4. Converge within one bounded episode

<!-- gate: review.bounded-episode -->
A closing Review episode starts when fresh reviewers first evaluate completed
functional content for the confirmed requirements. Only a substantive requirements
change with renewed intent confirmation starts another episode. The main agent
must record the changed requirements and affected obligations in retained spec,
plan and evidence (or intent Constraints when those artifacts are omitted),
distinguishing retained evidence from evidence replaced for the new
requirements. The episode admits at most three distinct functional-content
digests; changing the task, app, branch, reviewer, vendor, model, or technical
design does not reset that limit.
Wording-only reconfirmation must preserve existing review rounds.
The main agent must retain the retry count for the same failed task, even in
another episode. Before treating work as a new task, it must record a concrete
changed obligation and the task-continuity rationale, with checkable evidence,
in those existing artifacts.
A digest is distinct whenever a functional-content file changed since the
content the reviewers last read; publication-only edits do not change it.

- **Round 1 — full review.** Review the cumulative functional content.
- **Round 2 — fix verification.** Batch fatal and important findings, return to
  Build, which repeats its end-of-Build mechanical checks, and resume the same
  reviewers over the functional fix delta.
- **Round 3 — terminal verification.** Review the final digest once.
  `NEEDS_REVISION` ends the episode as `NON_CONVERGENT`; never dispatch Round 4.

Treat the episode as stuck when Round 2 still has blockers, the same blocker
survives two consecutive rounds, the blocker count does not decrease after a
functional fix, or the fix repeats the same mechanism shape. Then use the next
available round only after the technical design re-look: find the cause and the
level of the fix by the `fixing` standard. The agent owns that re-plan when it
preserves requirements, visible behavior, and guarantees.

Ask the user about a fix only when the `fixing` standard requires it, or the
fix would change requirements, visible behavior, or guarantees; that change
requires a newly confirmed intent.

A malformed response, unavailable executor, or other transient failure before
a conforming verdict exists may retry once against the same functional-content
digest. For an outside reviewer, follow the external-dispatch procedure instead.
That retry is not a review round.
A second failed attempt before a conforming verdict ends the episode as
`EXECUTION_FAILED`.
Treat a conforming `NEEDS_REVISION` as a successful review assignment that
consumes the current review round. Feed it back under the shared dispatch
profile. An execution-boundary result remains excluded and does not
automatically become `malformed-response`; classify it from its actual failure
evidence under the shared dispatch contract and stop when that contract permits
no retry. Report every completed host-native execution before any permitted
retry, retaining its actual count and effective profile.

Content fixed because `finalize-review` refused must pass the next review round
before `finalize-review` runs again.
Earlier verdicts are never reused for the fixed content. When no round remains,
the fix would need a fourth distinct digest, so the episode ends as
`NON_CONVERGENT`.

Keep this episode in the active task context. Do not create a review-round
ledger or committed state schema.
<!-- /gate -->

When this repository has a `docs/loom/memory/` directory, a durable lesson this
branch taught belongs there. It is functional content, so it must ride a fix round
already in flight. A lesson surfacing once this episode's digests are spent
rides the next change's branch as a batched passenger. Zero to one per change is
normal: a one-off slip belongs in its commit message, a verification result in
evidence, an unfinished item in an intent.
This invokes nothing, requires no plugin and asks for no decision from the user.
