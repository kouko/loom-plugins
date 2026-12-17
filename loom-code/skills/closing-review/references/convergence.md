## 4. Converge within one bounded episode

<!-- gate: review.bounded-episode -->
A closing Review episode starts when fresh reviewers first evaluate completed
functional content for the confirmed requirements. Only a substantive requirements
change with renewed intent confirmation starts another episode. The main agent
must record the changed requirements and affected obligations in retained spec,
plan and evidence (or intent Constraints when those artifacts are omitted),
distinguishing evidence retained as applicable from evidence replaced for the
new requirements. Confirmation's byte pin proves the confirmed content, not
semantic change. The episode admits at most three distinct
functional-content digests; changing the task, app, branch, reviewer, vendor,
model, or technical design does not reset that limit.
Wording-only reconfirmation must preserve existing review rounds.
The main agent must retain the retry count for the same failed task, even after
a substantive requirements change and renewed confirmation. Before treating work
as a new task, the main agent must record a concrete changed obligation and the
task-continuity rationale in those existing artifacts, with checkable evidence
for that distinction; a new task name alone changes neither count nor limit.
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
functional fix, or the fix repeats the same mechanism shape; stop local
patching then, and use the next available round only after the technical
design re-look. The agent owns that re-plan when it preserves requirements,
visible behavior, and guarantees.

Do not ask the user whether to continue a technical fix or which technical
repair to choose. Authorization for a repeat outside execution is separate.
Ask only when resolving the blocker would change requirements, visible
behavior, or guarantees; that change requires a newly confirmed intent rather
than another round in this episode.

A malformed response, unavailable executor, or other transient failure before
a conforming verdict exists may retry once against the same functional-content
digest. For an outside reviewer, that repeat execution requires a newly
authorized review with a fresh preflight; never retry silently. After
`probe-rapid-refill-breaker` or `review-rapid-refill-breaker`, inspect private
diagnostics before requesting authorization. That retry is not a review round.
A second failed attempt before a conforming verdict ends the episode as
`EXECUTION_FAILED`.
Treat a conforming `NEEDS_REVISION` as a successful review assignment that
consumes the current review round. Feed back that completed assignment as
successful conforming work under the shared dispatch profile, then return the
artifact defects to Build for the next permitted fix round; it consumes no
failed-reviewer retry. An execution-boundary result remains excluded and does
not automatically become `malformed-response`; classify it from its actual
failure evidence under the shared dispatch contract and stop when that contract
permits no retry. Report every completed host-native execution before any
permitted retry, retaining its actual count and effective profile.

Keep this episode in the active task context. Do not create a review-round
ledger or committed state schema. Wording-only publication edits do not reopen
`closing-review`.
<!-- /gate -->

Convergence is where a lesson this branch taught is still cheap to keep.
Whatever it taught has surfaced by now — through a finding, a probe, or
acceptance testing — and writing it down after the merge costs a branch and a pull
request for something already known. When this repository has a
`docs/loom/memory/` directory, that is where such a lesson belongs.

A recorded lesson is functional content like anything else committed: it
changes the digest, so it must land in a digest the reviewers read, riding
the fix round already in flight rather than arriving after the last one. It
never justifies exceeding this episode's digests. A lesson that surfaces
once they are spent rides the next change's branch as a batched passenger —
which is still not a branch opened only to record something.

Almost nothing qualifies. Most of what a review surfaces is not a durable
lesson: a one-off implementation slip belongs in its commit message, a
verification result in this change's evidence, an unfinished item in an
intent. Zero to one durable lesson per change is the
normal outcome. This passage states the moment and the bar; it invokes
nothing, requires no plugin to be installed, and asks for no decision from
the user.
