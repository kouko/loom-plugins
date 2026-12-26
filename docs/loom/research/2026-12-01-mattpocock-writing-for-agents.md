---
title: "Matt Pocock writing-for-agents: writing guidance and Loom fit"
type: loom-research
status: concluded
created: 2026-12-01
updated: 2026-12-01
tags:
  - loom/research
---

# Writing-for-agents: scope and applicability

## Question and scope

What is the upstream skill for, and which concepts add value to Loom's existing agent-document standards? Assess writing and organization of agent-consumed instructions, rather than treating the skill as a runtime diagnosis procedure. No plugin changes. Sufficient evidence: full source and bundled mechanics inspection, comparison with current docs standard and recent experiments, explicit separation of supported mechanics from untested behavioral claims.

## Method and rationale

Source inspection and bounded fit comparison. Read full SKILL.md and SKILL-MECHANICS.md at retained upstream commit 6f7f7831a625f040a8e06a0e7954826b87ce775a. Bundle contains those two documents plus agents/openai.yaml presentation metadata. Compare installed Loom 3.96.0 docs-standard and existing engineering-research; reuse actual recent output-comparison results. Consult current Claude Code official skills documentation only for host-specific invocation/loading mechanics, not as empirical support for the author's writing hypotheses. No latest-upstream inventory, live activation experiment or model causality study.

## Findings

The original is a reference for writing any document an agent consumes: skill bodies, AGENTS.md, CLAUDE.md and pointed-to documents. Its description selects creation/editing of skills and instruction files. The main body is writing guidance, not a skill scaffolding generator or debugging workflow. Its separate mechanics document explains frontmatter, invocation choices, shared references and routing.

| Concept | Existing Loom support | Distinct candidate or limit |
|---|---|---|
| State when to read each reference | Engineering-research has explicit conditional reference routes; engineering-quality owns topic mapping | Audit a concrete missed read before rewriting descriptions; stronger pointer wording is a hypothesis, not guaranteed activation |
| Put common steps inline, branch-specific knowledge in references | Existing skills already use references and topic routing | Evaluate individual overlong branches and their actual callers; avoid blanket splitting |
| Co-locate definition, conditions and caveats | Docs standard covers omission, ambiguity and contradiction | Useful inspection heuristic for scattered instructions; no measured reliability gain yet |
| Observable completion conditions | Research already requires substantive readback and evidence distinctions | Recent one-sentence output pilot found no demonstrated incremental gain; avoid repeating existing rules |
| Prune instructions that change no behavior | Docs standard deletion-first already requires observed need | Test deletion or replacement against an observed failure and preservation controls, not reader intuition |
| Single authority and avoid copying discoverable configuration | Existing standards are shared through engineering-quality | Strong fit; do not remove expensive-to-discover gotchas or necessary portability context merely because data exists somewhere |
| Compact leading words and positive wording | Some reusable terms exist; user-facing rules prioritize plain language | Author's model-behavior explanation is unmeasured here; do not import metaphors or erase necessary prohibitions |
| Split sequence across real context boundary only when needed | Loom uses distinct station/agent responsibilities | Upstream says later steps may induce rushing; actual same-session stopping does not prove this mechanism or justify more agents |

## Evidence and counterexamples

Upstream [main document](https://github.com/mattpocock/skills/blob/6f7f7831a625f040a8e06a0e7954826b87ce775a/skills/productivity/writing-for-agents/SKILL.md) and [mechanics](https://github.com/mattpocock/skills/blob/6f7f7831a625f040a8e06a0e7954826b87ce775a/skills/productivity/writing-for-agents/SKILL-MECHANICS.md), inspected locally in full. Author treats pointer phrasing, completion clarity, information hierarchy, co-location, leading words, positive wording and no-op pruning as behavioral levers. These source instructions establish his approach, not comparative efficacy or model-independent guarantees.

Current [Claude Code skills documentation](https://code.claude.com/docs/en/skills), read 2026-12-01, documents descriptions vs full-body loading, supporting references, and model/user invocation controls. Crucial qualification to upstream mechanics: current docs say disable-model-invocation prevents autonomous invocation, but an explicit separate skill name in a user's message can authorize the model's call. Thus the upstream absolute 'no other skill can' should not be generalized as a timeless universal restriction, especially across hosts. No claim about Codex or other-host equivalence is made. Documented progressive loading supports packaging, not a measured probability of following instructions.

Installed docs standard (loom-code 3.96.0): skills/engineering-quality/references/docs-standard.md, §§1–7: complete executable text, one live reading, agreement, source fidelity, scoped numbers, polarity preservation and deletion-first. Existing strong negative requirements are intentional constraints; switching to positive language must preserve their force.

[Recent reporting pilot](../../skill-dogfood/2026-12-01-research-output-guidance/report.md) tested complete engineering-research plus one sentence against baseline; both adequate, no overall winner, weak anonymity and small sample. This supports not adding that redundant sentence, not a universal claim that all added wording is ineffective. [Diagnostic follow-up](2026-12-01-mattpocock-diagnosing-bugs.md) retains wider tests and limitations. Real continuation failures persisted with the instruction already loaded; that is an adherence case rather than evidence a description failed to load its target. Do not use it as proof to sharpen a trigger or split a skill.

## Decision impact

Retain as a writing reference, not a new required station or automatically installed skill. Most standards overlap. Most promising next use is a small, evidence-driven audit of a real missed reference or scattered branch: trace pointer to target and caller, determine whether failure is non-discovery, missed reading, misinterpretation or non-execution, then compare one local rewrite/removal against current behavior. If target was already loaded, changing discovery text is not the supported first intervention. No particular production edit is earned yet.

Alternatives: retain present standards (preferred absent unmet case); use this reference on demand during writing/review (low additional operational burden); embed a short proven rule in shared docs standard (requires demonstrated gap); independent writing skill (overlaps existing creator/review tools and adds discovery burden). Do not rewrite all skills or remove prohibitions on the strength of rhetorical claims.

## Limitations

Fixed upstream snapshot, not latest main. Structural fit only; no new controlled behavior test, causal explanation or measured reliability gain. Current official host mechanics may differ from pinned upstream assumptions and installed host behavior. Research saved locally, not published; runtime files unchanged.


## Co-location pilot (2026-12-01)

[Bounded interpretation comparison](../../skill-dogfood/2026-12-01-writing-colocation/report.md) moved the existing no-write exception verbatim next to verification in engineering-research. Two fresh executors answered the same six boundary cases; two fresh blind rubric reviews graded both adequate throughout. No improvement demonstrated; no historical failure established. This is source rearrangement/interpretation evidence, not full runtime dogfood or equivalence. Retain current production arrangement and the experimental record.
