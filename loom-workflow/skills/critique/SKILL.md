---
name: critique
description: |
  Judge proposals (mode: proposal) or simplify a change (mode: complexity). Use for 'critique this', 'should we build this?', or 'over-engineered?'.
---

# Critique

A user-invoked gate that turns a proposal into a decision. Two lenses, one
skill; pick the mode before anything else and say which one you picked.

## Choosing the mode

| The thing in front of you | Mode |
|---|---|
| A list, plan, or P0/P1/P2 backlog | `proposal` |
| Prose advocating one recommendation through two or more supporting claims | `proposal` |
| One specific proposed change — refactor, feature on existing code, debt cleanup, named greenfield feature | `complexity` |

Three or more distinct proposals: run `proposal` first, then run `complexity`
separately on each survivor. The single-change boundary is semantic, not
document-shaped: several edits that jointly create one outcome are one change;
independent outcomes that could each ship alone are a multi-item collection.
Never average a strong item and a weak item into one verdict.

Neither mode fires on: simple Q&A or a single factual answer; explanatory
bullets with no advocated action; a trivial rename, comment, or one-line fix;
an already-written change whose diff you want smaller (use the host's
code-simplification workflow); pre-completion verification (use
[whats-next](../whats-next/SKILL.md) outside a Loom change, else the
station's own verification). This skill judges the proposal text — it does no
primary-source research, writes no implementation, and verifies no completed
execution. Hand a survivor to those capabilities after the verdict, never
instead of it.

## Shared discipline

Both modes obey these:

- **Assertion is not evidence.** "Industry standard," "best practice," or
  "clean architecture," with no source, measurement, or documented failure
  mode behind it, carries no weight in either lens.
- **Uncertainty is stated, never invented.** Prefer real counts and real
  citations from the affected paths; otherwise give labeled estimates, name
  the assumption, and say which verdict flips if it proves false. Ask for a
  missing artifact only when it could change the choice.
- **No silent softening.** Do not convert DROP into DEFER, or a code increase
  into a bare approval, to make the answer more comfortable. The cost stays
  visible in the output.
- **The gate is yours to run.** Do not hand the triage or the three questions
  back to the user; that judgement is what this skill exists to provide.

## Mode procedures

Before evaluating, read the full procedure for the selected mode below. Read
only the selected procedure for a single-mode task. For three or more distinct
proposals, read and run proposal first, then read and run complexity separately
on each survivor, following the selection rule above.

| Mode | Full procedure |
|---|---|
| `proposal` | [Proposal](references/proposal.md) |
| `complexity` | [Complexity](references/complexity.md) |
