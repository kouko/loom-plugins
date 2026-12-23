---
name: critique
description: |
  Judge proposals (mode: proposal) or simplify a change (mode: complexity). Use for 'critique this', 'should we build this?', or 'over-engineered?'.
---

# Critique

First pick the mode and say which.

## Choosing the mode

Run only the mode the caller names. Otherwise take the first match:

1. `proposal`, then `complexity`: three or more distinct proposals, a request for both views, or a request asking whether to do one change at all and giving an unproven reason that would flip the answer if false. A missing measurement alone does not qualify; weigh it in the verdict.
2. `complexity`: any other single change, whatever reasons come with it (refactor, feature on existing code, debt cleanup, named greenfield feature).
3. `proposal`: any other list, plan, or P0/P1/P2 backlog.

When both run, `complexity` runs separately on each survivor of a list, and on
a single change even if its reasons fail. Each gets one combined conclusion in
the four `complexity` verdict words; failed reasons may make a single change
REJECT, naming the smaller alternative. Other list items keep their `proposal`
result (DROP, or DEFER with its re-trigger) and get no `complexity` verdict.

Judge by outcome, not document shape: edits that jointly create one outcome are
one change; independent outcomes that could each ship alone are a list. Never
average strong and weak items into one verdict.

Neither mode fires on: simple Q&A or a single factual answer; explanatory
bullets with no advocated action; a trivial rename, comment, or one-line fix;
an already-written change whose diff you want smaller (use the host's
code-simplification workflow); pre-completion verification (outside a Loom
change use `whats-next`; inside one, the station's own verification). This
skill judges the proposal text: it does no primary-source research, writes no
implementation, and verifies no completed execution. Hand a survivor to those
capabilities after the verdict, never instead of it.

## Shared discipline

- **Assertion is not evidence.** "Industry standard," "best practice," or
  "clean architecture," with no source, measurement, or documented failure
  mode behind it, carries no weight.
- **Uncertainty is stated, never invented.** Prefer real counts and citations
  from the affected paths; otherwise give labeled estimates, name the
  assumption, and say which verdict flips if it proves false. Ask for a missing
  artifact only when it could change the choice.
- **No silent softening.** Do not convert DROP into DEFER, or an increase into
  a bare approval hiding its cost.
- **The gate is yours to run.** Never hand its steps back to the user.

## Mode procedures

Before evaluating, read in full only the running mode's procedure.

| Mode | Procedure |
|---|---|
| `proposal` | [Proposal](references/proposal.md) |
| `complexity` | [Complexity](references/complexity.md) |
