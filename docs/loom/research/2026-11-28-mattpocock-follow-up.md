---
title: "Matt Pocock skills: deferred decisions and remaining inventory"
type: loom-research
status: concluded
created: 2026-11-28
updated: 2026-11-28
tags:
  - loom/research
---

# Matt Pocock skills: deferred decisions and remaining inventory

## Question and scope

Reassess the four deferred/rejected design choices in the [earlier research](2026-11-28-mattpocock-skills.md), and screen every other skill for a distinct capability worth studying for Loom. Do not change runtime contracts. Recommendations require a concrete gap, compatibility with existing user decision boundaries, and a smaller alternative comparison; structural coverage does not establish behavioral improvement.

## Method and rationale

Source inspection and a lightweight trade study. Upstream is the retained local checkout `/tmp/mattpocock-skills-research/skills`, commit `6f7f7831a625f040a8e06a0e7954826b87ce775a` (2026-11-25); Loom HEAD `9250013d8d8d23f743fd013f3d3b84eb3019f3fc`. `git ls-files 'skills/*/*/SKILL.md' | wc -l` returned **39**, not the 38 recorded earlier: 20 engineering, 7 productivity, 8 in-progress, 4 misc. The prior count is not used as a completeness denominator. Inspect main instructions and relevant references in depth for candidates; classification of lower-relevance entries uses their description and selected body sections. No runtime execution, installation, external publication, or upstream update.

## Deferred design choices

| Question | Evidence and recommendation |
|---|---|
| Move refactoring out of the test loop? | Upstream [tdd](https://github.com/mattpocock/skills/blob/6f7f7831a625f040a8e06a0e7954826b87ce775a/skills/engineering/tdd/SKILL.md) explicitly does so and [code-review](https://github.com/mattpocock/skills/blob/6f7f7831a625f040a8e06a0e7954826b87ce775a/skills/engineering/code-review/SKILL.md) reports smells, but the latter does not perform the repair. Loom's [engineering baseline](../../../loom-code/references/engineering-baseline.md) §2 makes cleanup with green tests part of the cycle and reverts a failing cleanup. Keep local behavior-preserving cleanup there; reserve broader restructuring for a separate scoped change or review finding. A wholesale move delays feedback and shifts repair to a later agent. No observed comparison establishes lower cost or fewer defects. |
| Existing-code architecture inspection? | [improve-codebase-architecture](https://github.com/mattpocock/skills/blob/6f7f7831a625f040a8e06a0e7954826b87ce775a/skills/engineering/improve-codebase-architecture/SKILL.md) starts with user pain or frequently changed paths, investigates shallow modules, recommends before/after changes, then asks which to explore. Loom's [architecture-design](../../../loom-design/skills/architecture-design/SKILL.md) ratifies architecture, [critique](../../../loom-workflow/skills/critique/SKILL.md) judges a concrete proposal, and [code design standard](../../../loom-code/references/code-design-standard.md) judges current changes. The reconnaissance step is distinct. Existing [circular dependency incident](../memory/a-lazy-import-does-not-break-a-module-cycle.md) provides a credible architectural failure, not evidence that periodic surveys would prevent it. Recommend a read-only, user-invoked pilot on one hotspot, not a new scheduled gate or permanent skill yet. Compare actionable, evidence-backed findings to a normal critique and targeted architecture investigation. |
| Independent standards skill? | [writing-for-agents skill mechanics](https://github.com/mattpocock/skills/blob/6f7f7831a625f040a8e06a0e7954826b87ce775a/skills/productivity/writing-for-agents/SKILL-MECHANICS.md) itself distinguishes shared reference files from independently discoverable skills. PR #183 already shares [tests](../../../loom-code/references/tests-standard.md), [code design](../../../loom-code/references/code-design-standard.md), and [docs](../../../loom-code/references/docs-standard.md). Keep shared files, unless an actual outside-station user needs independent routing. A wrapper referencing existing files would be smaller than duplicating text. No new host invocation benchmark in this round. |
| Separate review axes? | Upstream code-review uses two fresh contexts, separate standards/spec reports, and skips spec if unavailable. [Loom reviewer](../../../loom-code/agents/reviewer.md) reconciles omissions, overclaims, contradictions and, after #185, excess; independent acceptance is a separate role and lens policy is in [closing-review](../../../loom-code/skills/closing-review/SKILL.md). Keep current responsibility split. Splitting the existing reviewers reduces overlap where two review the same change; adding reviewers costs extra work. Revisit if review evidence demonstrates consistently missed dimensions or an axis obscuring findings. |

## Whole-pack screening

The following table accounts for all 39 tracked skill names once, grouped by decision, not a claim of full behavioral evaluation. Upstream source paths are under [the pinned skills tree](https://github.com/mattpocock/skills/tree/6f7f7831a625f040a8e06a0e7954826b87ce775a/skills).

| Skill(s) | Distinct behavior / comparison | Recommendation |
|---|---|---|
| `codebase-design`, `tdd`, `diagnosing-bugs`, `code-review` | Existing #183–185 adaptations; hard-bug feedback loop remains conditionally useful, not a universal gate | Keep adopted changes; deferred questions above |
| `improve-codebase-architecture` | Hotspot-driven survey before a concrete proposal | Pilot first |
| `domain-modeling`, `grill-with-docs` | Resolve overloaded terminology against actual behavior, keep glossary free of implementation, record only consequential decisions with rationale | Try in a domain-heavy real project; use existing intent/spec or decisions first, add glossary only for recurring ambiguity |
| `prototype` | Runnable state walkthrough or competing UI variants as primary decision evidence; separate throwaway artifact | Try within design-research/engineering-research on a decision prose cannot settle; no production exemption or automatic branch publication |
| `writing-for-agents` | Trigger wording, co-location, branch-specific disclosure, observable completion bounds, pruning no-ops | Use focused comparison for a documented missed read or premature completion; no global rewrite |
| `wayfinder` | Explicit dependency frontier of unresolved decisions, distinct from implementation tasks | Candidate for unusually large cross-session efforts; first use existing roadmap unresolved-questions section; no second tracker without collaboration need |
| `triage` | External issue/PR intake, verify claims, distinguish already implemented versus rejected recurring requests, agent-ready brief | Conditional on actual external intake volume; maintain covers incident intake, not this full queue |
| `grilling`, `grill-me` | Ask independent user decisions together, defer dependent questions, investigate facts rather than asking users | Borrow question ordering where useful in capture-intent; do not add interviews or ask technical choices the agent owns |
| `to-spec`, `to-tickets` | Synthesize prior conversation, vertical tickets, explicit blockers, expand-contract exception | Mostly existing intent/spec/plan; preserve concrete migration sequencing where applicable, not extra tracker or technical approval |
| `implement`, `implement-spec`, `pr`, `retro` | Build, integration branch, PR evidence and environmental improvement | Existing Loom build/ship/project-retro; PR #82/#91 already adapted relevant ideas |
| `research` | Background primary-source research note | Existing engineering-research/design-research; async execution optional |
| `ask-matt` | Router with phase-boundary distinction: continue, clear, handoff, delegate, compact | Existing routing and handoff; useful as a contextual decision aid, no mandatory new router |
| `handoff`, `claude-handoff`, `wait-what` | Portable restart, automatic Claude restart, re-explain confusing message | Existing handoff/recap/plain-language; auto restart is host-specific, not required |
| `chief-of-staff` | Dated historical wiki with revision anchors and friction follow-up | Existing loom-memory/history; retain dated evidence rather than adding a second wiki |
| `wizard`, `to-questionnaire` | Manual-only interactive setup and eliciting outside stakeholder knowledge | Useful standalone when actually requested; not core development stages |
| `setup-matt-pocock-skills` | Configure issue tracker, labels, domain document layout | Pack-specific setup, do not import |
| `setup-ts-deep-modules`, `setup-pre-commit`, `git-guardrails-claude-code`, `migrate-to-shoehorn` | TypeScript import boundary enforcement, precommit automation, Git local hooks, test-fixture helper migration | Project/host-specific; consider existing linters and hooks when needed, no global defaults |
| `software-factory`, `loop-me` | Vocabulary for automated delivery or recurring workflow specification | Broader orchestration, not a demonstrated gap in Loom's user-supervised workflow |
| `teach`, `writing-beats`, `writing-fragments`, `writing-shape`, `scaffold-exercises` | Learning or editorial content workflows | Outside present engineering scope; a future independent use case may merit separate research |

## Evidence and decision impact

- The strongest new candidate is the architecture reconnaissance step, because it starts without a proposed change while existing Loom tools start from architecture ratification, a proposal, or a changed diff. The first pilot should select a frequently changed module, identify actual cross-module change friction or testability problems, and report possible smaller changes without implementing them. A useful finding names callers, repeated edits or inaccessible behavior and a feasible smaller alternative; a generic list of smells is not success. Compare with existing tools before adding a skill.
- Domain modeling targets ambiguity before implementation, not every project needing a glossary. See [domain-modeling](https://github.com/mattpocock/skills/blob/6f7f7831a625f040a8e06a0e7954826b87ce775a/skills/engineering/domain-modeling/SKILL.md). First find a real ambiguous domain term, cross-check current behavior and use the existing spec; store a glossary only if ongoing shared usage warrants it.
- [prototype](https://github.com/mattpocock/skills/blob/6f7f7831a625f040a8e06a0e7954826b87ce775a/skills/engineering/prototype/SKILL.md) complements the existing [design research](../../../loom-design/skills/design-research/SKILL.md) and [engineering research](../../../loom-code/skills/engineering-research/SKILL.md). Its concrete walkthrough and alternative previews are the useful part, not another station. Preserve the question, decision and runnable evidence if appropriate.
- [writing-for-agents](https://github.com/mattpocock/skills/blob/6f7f7831a625f040a8e06a0e7954826b87ce775a/skills/productivity/writing-for-agents/SKILL.md) argues for sharper triggers before inlining and checkable completion criteria before splitting; these are testable hypotheses, not measured improvements. [Docs standard](../../../loom-code/references/docs-standard.md) already requires evidence for added mechanisms. Compare existing wording against one targeted variant using the same observed failure case.
- [wayfinder](https://github.com/mattpocock/skills/blob/6f7f7831a625f040a8e06a0e7954826b87ce775a/skills/engineering/wayfinder/SKILL.md) explicitly distinguishes decision tickets from build tasks. [Roadmap](../../../loom-workflow/skills/roadmap/SKILL.md) already retains unresolved questions and explicitly avoids a duplicate planning runtime, so add dependencies to an existing document if that suffices; consider tracker-level decision tickets only if multi-person concurrent claiming is necessary.
- [triage](https://github.com/mattpocock/skills/blob/6f7f7831a625f040a8e06a0e7954826b87ce775a/skills/engineering/triage/SKILL.md) checks redundancy and prior rejection before verification and brief formation; [maintain](../../../loom-code/skills/maintain/SKILL.md) reproduces external incidents and routes them into intent. Not equivalent, but a persistent external backlog is not established. Reuse intent history and issue labels rather than adding an issue state machine without that workload.

## Limitations

The screening covers every tracked skill name, with deeper reading for candidates and selected source sections for low-fit entries. It is not a full audit of bundled references, executable helpers, host behavior or user outcome effects. No controlled pilots were executed; recommendations are conditional on their evidence. No latest upstream release or remote PR status was refreshed. Previous research is preserved; no runtime contracts changed.
