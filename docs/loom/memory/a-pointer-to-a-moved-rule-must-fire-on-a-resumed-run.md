---
name: a-pointer-to-a-moved-rule-must-fire-on-a-resumed-run
description: When station rule text moves from SKILL.md into a references/ file, the pointer that sends a run there must be gated on state a resumed run can still see on disk (the spec or intent file exists), not only on facts the original session held in memory (a rationale outgrew its Risk line, a carried-details list was non-empty) — otherwise a run that resumes after writing the artifact never reaches the moved rule; PR #120 shipped this defect twice and the adversary and the skill reviewer each caught one instance
type: gotcha
sources:
  - resource: PR #120 (refactor/2026-10-29-write-plan-conditional-references, squash dc1c3f3e) — adversary probe on the `yes`, spec-exists branch (fixed 3d8a6978); skill-lens closing review on the `no` branch (fixed 7ffa7e4f)
---

**Trigger:** moving a block of station rules out of a SKILL.md body into a
`references/` file, and replacing it with a pointer sentence that says when
to read that file.

**Correct path:** for every pointer, ask what a run sees if it starts again
after the step that produced the artifact. Write the pointer's condition in
terms that survive that restart — "this station already wrote
`docs/loom/<change-id>/spec.md`", "the intent file is absent" — alongside
any in-session condition. Search every pointer the move added for the same
gap, and pin each condition with a test, because a later wording edit can
drop it silently.

**Why:** before the move, the rules sat inline, so any run that reached the
step read them whatever had happened earlier. After the move, the rules are
read only when the pointer's condition holds. A condition made of facts the
first session decided ("the rationale outgrew its Risk line") is false on a
resumed run that finds the spec already written, so that run skips the moved
rules — here, the product-spec gate that must pass before planning. Two of
the three spec pointers in PR #120 had this gap, and the first fix covered
only the branch the adversary had probed; the second turned up only in
closing review.
