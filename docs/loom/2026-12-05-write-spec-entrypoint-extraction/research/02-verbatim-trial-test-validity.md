---
title: "Repairing the validity of the write-spec extraction trial"
type: loom-research
status: complete
created: 2026-12-08
updated: 2026-12-08
tags:
  - loom/research
change: 2026-12-05-write-spec-entrypoint-extraction
---

# Repairing the validity of the write-spec extraction trial

## Question and scope

Can a smaller, valid behavioral test resolve the held extraction decision?
Evidence conditions: identify why the positive control did not finish; identify
an existing capture mechanism and its limits; preserve the candidate's observed
defect and the exhausted execution bounds. This investigation changes neither
the skill nor the previous trial verdict.

## Method and rationale

Reuse the recorded dialogue and judgments, inspect the existing dogfood runner,
and inspect local Codex CLI help. These answer test-design and available-tool
questions without another model execution. No web research or additional actor
was needed. Stop at a concrete test-method recommendation; implementation and
runtime validation remain separate work.

## Findings

The baseline lacked a usable answer to a genuinely unspecified error-message
question. Three fixed generic replies therefore cannot establish a successful
positive workflow. Waiting for that answer is not itself a skill failure.

The candidate reopened replacement authorization already settled by the domain
source. All three independent readers identified this defect. Better capture
or a more capable simulated user would not erase that observation. The pair
does not establish that extraction caused it.

The existing controlled-role runner tests decisions about synthetic role
results. It permits two fixture tools and rejects native actions. It cannot be
used unchanged to execute an interactive spec-writing task or export its full
native tool transcript.

Local codex-cli 0.174.0 advertises `exec --json` for JSONL events and
`--output-last-message` for the final response. This is a candidate capture
mechanism, not evidence that every necessary tool output and intermediate
artifact is preserved. No model invocation or capture smoke test was run.

## Evidence

- [Recorded trial and limits](../evidence/verbatim-retry-20261208.md), committed
  at ddccc1463e4742af551c5ed0bd04ece2134ee46c; runtime observations and independent
  artifact assessments. Its linked data retains the available raw artifacts.
- Existing runner: `/private/tmp/loom-goal-create-pending-recovery/scripts/controlled_role_dogfood.py`
  at 5758200f3b0cf3c67d4c779e80d3b0d0b4e57680. Inspected tool definitions,
  Turn.call, Turn.item, Turn.observe and run_case; source inspection only.
- Local commands `codex --version` and `codex exec --help`: version 0.174.0,
  advertised JSONL and last-message options. Help succeeded despite a PATH
  setup warning. No runtime transcript-completeness claim follows.

## Decision impact

Recommend repairing the test definition before further behavioral execution:

- Define a positive scenario whose simulated user can answer every required
  product question. Predeclare the answer policy from source facts and clearly
  labeled synthetic preferences; apply the same policy to both conditions.
  Keep intentionally unspecified scenarios separate, with a correct pending
  state as their expected outcome.
- Score reopening a settled decision at its first occurrence. A corrective
  answer and later recovery must not turn that run into a clean pass.
- Have the controller persist the initial packet, frozen sources, each turn,
  command output and artifact snapshots. Do not make the evaluated actor solely
  responsible for producing its own evidence. Validate capture coverage with
  a bounded smoke test before relying on it for a workflow trial.
- Retain all previous failures. The existing same-case redispatch budget stays
  exhausted; this investigation establishes no exemption or reset. Any future
  execution needs a justified, explicitly bounded changed test obligation.

Merely adding another generic assent cannot answer free-form questions.
Repeating the old pair cannot repair missing historical capture. Changing the
skill to avoid the baseline's legitimate question would conceal a test defect.
A general new testing framework is unnecessary until a small existing capture
path has been checked. If a valid future test still demonstrates the candidate
defect, treat behavioral repair as a separately scoped change rather than mix
it silently into a verbatim extraction.

## Limitations and open questions

This resolves how to improve the experiment, not whether the extracted skill
is acceptable. Capture completeness and a full successful workflow remain
unverified. Mechanical preservation passes, but the observed target-file read
population grows by nine words; no context or token saving is demonstrated.
No runtime source, test source, installed cache, release or previous verdict
was changed. The original refactor remains held.
