---
title: "Separate host recovery rules from generated specification ambiguity"
type: loom-research
status: concluded
created: 2026-12-07
updated: 2026-12-07
change: 2026-12-05-write-spec-entrypoint-extraction
tags:
  - loom/research
---

# Separate host recovery rules from generated specification ambiguity

## Question and scope

Before repairing anything or resuming extraction, determine whether the repeated
product-spec failures expose missing/conflicting goal-create rules, generated
specification drift, or an unresolved evaluation expectation. Sufficient evidence:

1. Locate the authoritative per-host recovery boundaries and check applicability
   to the pinned fixture, current checkout and installed skill.
2. Compare the disputed generated instructions with those boundaries; distinguish
   an absent source rule from an omitted or widened specification clause.
3. Determine whether awaiting approval can be classified as terminal failure from
   the existing wording and the published, version-matched type contract.

No real goal activation, cache update, runtime edit or new authoring rule is
authorized by this investigation. The extraction remains held. Do not infer a
cause for model omissions or a regression from these four samples.

## Method and rationale

Use bounded source/history inspection and direct contract-to-artifact comparison.
This settles rule location and textual consistency without another stochastic
spec replay. Inspect the exact published Claude package version already cited by
the source to distinguish approval acknowledgement from direct setting; do not
substitute a different installed version or treat type declarations as runtime
execution evidence. Existing assessor disagreement is retained, not voted away.

Checkout inspected: `eb88d22b97d3f2c4faa2579cc281e42318a790b8`. The goal-create
entry is unchanged from fixture revision `88cbeed239e4737b0e18db6287652fde5106a115`
and byte-identical to the installed loom-workflow 5.32.0 entry on inspection.

## Findings

### Host recovery is already separated in the source

The [Codex activation section](../../../../loom-workflow/skills/goal-create/SKILL.md#codex-activation)
preserves an unfinished Goal after replacement refusal and directs the user to
clear it before invoking SESSION again. Its missing-tool branch retains the
complete prompt and reports inactivity. The
[Claude activation section](../../../../loom-workflow/skills/goal-create/SKILL.md#claude-code-activation)
owns the manual command fallback. These are distinct sections, not a common
host-neutral fallback rule.

Both second-run specs introduce unqualified unsuccessful-native recovery. The
extracted-2 final paragraph makes manual submission the recovery path without a
host qualifier; original-2 has an unqualified unsuccessful-activation table row.
This widens a Claude-specific remedy when read as applying across hosts. The
source does not direct that widening. Existing evidence supports a generated-spec
scope problem, not a missing per-host source distinction. The reason an agent
generalized it remains unproven.

### Overflow recovery is explicit; its required spec granularity remains disputed

Source lines 80–86 explicitly constrain the native Claude proposal and require
skipping it for complete manual recovery when a faithful proposal cannot fit.
The [original accepted spec](../../2026-09-27-goal-create-prompt-boundary/spec.md)
also includes faithful-fit eligibility in REQ-3 and its unsuccessful-proposal
flow. The rule is not absent from the original implementation guidance.

The four replay specs did not explicitly enumerate this branch. One independent
reader accepts source-preserving wording in the first runs; the other requires
an actionable explicit boundary. Source inspection establishes the underlying
rule, but does not by itself settle whether every retained unchanged branch
must be repeated in a bounded spec. Do not convert that evaluation disagreement
into proof of a new runtime defect or extraction-caused regression.

### Pending and terminal unsuccessful wording overlap

Claude source lines 93–97 require a proposal awaiting content confirmation to
remain pending until kickoff. Lines 99–104 separately prescribe manual fallback
for a non-success result without explicitly excluding that pending state. The
earlier accepted spec also distinguishes pending from activation while retaining
broad non-success wording. This is a source-level wording ambiguity, not a newly
observed host malfunction.

The published
[Claude Code 2.1.227 tool types](https://unpkg.com/@anthropic-ai/claude-code@2.1.227/sdk-tools.d.ts)
define an optional approval-request input and an output identifying whether
approval was requested or the Goal was set directly. The output interface has
no success boolean. Therefore a normally returned approval request is not, from
that type declaration alone, evidence of a terminal activation failure. This
supports explicitly separating awaiting confirmation from failed activation;
it does not prove a live host's current callbacks, cancellation behavior or
failure rendering.

### Passing local tests do not resolve the prose ambiguity

The existing activation test checks registered gate presence and explicitly
leaves wording to review. Goal lint tests cover prompt structure rather than
executing native tools. The current focused suite passed 21 cases; that result
does not establish correct pending/failure classification by an executing agent.

## Evidence

- [goal-create source](../../../../loom-workflow/skills/goal-create/SKILL.md),
  lines 58–108: per-host sections, overflow, pending and non-success wording.
- [gate-presence test](../../../../loom-workflow/tests/goal-create/test_skill_md.py),
  lines 123–130: scope of mechanical activation checking.
- [earlier accepted spec](../../2026-09-27-goal-create-prompt-boundary/spec.md),
  REQ-2/REQ-3 and UI flows: prior host separation and pending distinction.
- [earlier acceptance evidence](../../2026-09-27-goal-create-prompt-boundary/evidence/acceptance-test-evidence.md),
  section 3: expressly no real proposal-tool result or host activation tested.
- [replay artifact index](../evidence/verbatim-product-artifact-index.json):
  original-2 and extracted-2 final specs; their exact bytes are retained in the
  corresponding raw archives. The relevant unqualified recovery appears in
  extracted-2 lines 37/42 and original-2 line 39.
- [independent diagnostic judgments](../evidence/verbatim-product-assessment.json):
  preserve both materiality standards and shared findings.
- Source/history commands: `git diff 88cbeed239e4737b0e18db6287652fde5106a115 --
  loom-workflow/skills/goal-create/SKILL.md` returned no diff; direct byte comparison
  against installed 5.32.0 returned true. Inspected `a36a1b70d` (#60), which added
  prompt/native recovery boundaries; current gate-presence test documents its
  narrower coverage.
- `/Users/kouko/.conda/envs/dbt-redshift/bin/python3 -m pytest
  loom-workflow/tests/goal-create -q` returned **21 passed in 0.29s** on 2026-12-07.
- The web reader could not retrieve the pinned SDK file from either package CDN.
  A read-only urllib request to the exact unpkg URL subsequently succeeded:
  152,195 bytes, with input at source lines 2863–2871 and output at 3737–3746.
  Raw public file retained at
  `/private/tmp/write-spec-recovery-research-20261207/claude-2.1.227-sdk-tools.d.ts`;
  no package was installed or executed.
- Upstream Codex tool source was inspected as supplementary evidence and contains
  an unfinished-Goal creation refusal. Its mutable main URL and web-cache age
  are not proof of the installed runtime revision; the local skill rule is the
  authority for this investigation's per-host comparison.

## Decision impact

Narrow the earlier recommendation: a general repair of per-host recovery is not
supported, because the source already separates the hosts. Do not modify the
Codex recovery path, expand the refactor or insert domain-specific answers into
another replay. The smallest substantiated source clarification would explicitly
exclude pending approval from Claude's terminal-failure/manual-recovery branch,
preserving the existing confirmation rule and complete overflow fallback.

Keep the current extraction held. This record neither establishes stable task
success nor changes the finding that the overview move did not reduce declared
reading. A change to runtime guidance would require its own scoped confirmed
intent and behavioral checks; this research authorizes no such edit. A broader
write-spec/review repair also needs evidence tying its proposed mechanism to the
observed generalization rather than treating one case as a universal rule.

## Limitations and open questions

- No native create/proposal tool was invoked, and no existing Goal was changed.
- The SDK declaration describes a pinned version, not the currently installed
  Claude host or proof that its tool is exposed in this session.
- Pending cancellation/rejection and host error callbacks remain untested.
- Reading the source and 21 passing structural/lint tests cannot establish the
  historical cause of generated-spec omissions or resolve assessor granularity.
- Frozen experiments and their adverse results were not edited. Only this
  research record was added; runtime skill/test/cache content remains unchanged.
