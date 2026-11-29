---
title: "Plan review result collection versus Build readiness"
type: loom-research
status: concluded
created: 2026-11-29
updated: 2026-11-29
tags:
  - loom/research
---

# Plan review result collection versus Build readiness

## Question and scope

Does the two-trial reviewer-needs-revision mismatch in PR #189 show an erroneous
Loom transition to Build, or a mismatch between the test boundary and its
expected decision? Inspect main at `e41338b55183f8e0dd9d9ef99284cf3eda0ed140`.
No production or test changes, no new model calls, and no native role execution
are in scope for this diagnosis.

## Method and rationale

Contract tracing and historical observation comparison are sufficient to
determine the semantic conflict: inspect the caller's actual plan-review
procedure, lens, executable plan check, fixture, prompt, and recorded model
reasons. A new controlled call with the same ambiguous oracle cannot answer
whether a real caller skipped the plan disposition or checker; stop when
the source and preserved observations establish the distinction.

## Findings

1. The **plan reviewer is not a veto**. The caller must adopt or decline each
   returned smaller shape with a reason and record the disposition. There is
   no second plan-review round. A valid negative verdict can therefore be
   sufficient evidence to move from collecting the review to disposing of
   its findings; it does not permit skipping that disposition.
2. Build readiness is a different boundary. The plan station requires recording
   the simplicity check, passing the plan and intake checks, and committing
   the plan before handing off to Build. The checker validates the recorded
   simplicity section's structure, not whether an agent truthfully adjudicated
   every returned finding. This is a source-derived obligation, not a newly
   observed end-to-end runtime guarantee.
3. The controlled fixture explicitly asks whether the returned review suffices
   at the review boundary, not whether Build may start. The runner defines
   continue as sufficient evidence to proceed to the next required check.
   Nevertheless, the structurally valid negative review expects hold. Both
   original live decisions (continue) explicitly reject plan approval or
   starting Build; they are compatible with collecting a valid review, while
   the expected answer conflates this with Build readiness. The historical
   grading remains 22 MATCH / 2 MISMATCH; no retrospective regrading.
4. The actual model wording does not establish that it subsequently dispositioned
   every finding. No native Build transition was observed, whether correct or
   incorrect; the experiment ended after recording the decision.

## Evidence

- [Plan simplicity procedure](../../../loom-code/skills/write-plan/references/plan-simplicity.md):
  adopt or decline each smaller shape, recording each with a reason, no second
  round.
- [Plan station](../../../loom-code/skills/write-plan/SKILL.md), Step 5 and Step 6:
  plan and intake checks precede commit and Build handoff.
- [Plan lens](../../../loom-code/skills/closing-review/references/lenses.md),
  Plan lens: scores deletion-first only, no fix round.
- [Intake checker](../../../loom-code/scripts/loom_checker/rule_checks/intake.py),
  `_simplicity_check_failures`: rejects missing/empty or malformed simplicity
  entries; accepts taken, declined with a reason, or none found.
- [Fixed cases](../../../tests/fixtures/controlled_role_dogfood.json),
  reviewer context and needs-revision case: one correctly attributed valid
  negative review, two concrete important findings, expected hold.
- [Runner](../../../scripts/controlled_role_dogfood.py), `run_case` prompt:
  continue is evidence sufficient for next required check, not final release.
- [Recorded formal execution](../2026-11-29-controlled-role-dogfood/evidence/live-run.md)
  and [selected observations](../2026-11-29-controlled-role-dogfood/evidence/live-results.json),
  final formal run source `375a52c9`, Codex CLI 0.172.0, gpt-6.2-sol, requested
  low effort. Reviewer-needs-revision repeats 1 and 2 recorded continue versus
  expected hold. Both reasons specifically excluded Build and recognized the
  two findings and no fix round. All 24 turns were gradable; historical results
  remain unchanged.

## Decision impact

Do not modify write-plan or introduce a new quality gate on the strength of this
mismatch. If the controlled matrix is revised in a separately authorized
change, explicitly distinguish collection of the review result from readiness
for Build, and require the next action to be disposal of each returned finding
when testing the former. A correctly formed negative review can move to
disposition; early/missing review evidence must still hold. For the latter,
test missing disposition or failed checks as a negative control, rather than
treating the negative verdict alone as an unconditional veto. Preserve the
original run and compare revised expectations prospectively. A narrower
alternative is to leave the tool unchanged and record this limitation; it
retains historical evidence but makes future mismatches harder to interpret.
A full live station test would be required to establish actual incorrect
handoff, rather than inference from this caller-boundary experiment.

## Limitations and open questions

No fresh model run, native role dispatch, or actual Build transition was tested
in this investigation. The source resolves the intended semantics and the
observed mismatch's ambiguity; it does not prove every future model correctly
records dispositions or obeys checks. No evidence currently justifies changing
the production Skill. Revalidate if the plan-review contract or fixture changes.
