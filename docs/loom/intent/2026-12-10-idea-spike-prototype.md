# Offer a throwaway concept prototype before building a new idea
originator: kouko
kind: engineering
needs-design: no — skill prose and references only; no CLI, API, template or other interface surface, and no multi-object workflow
evidence: [loom-design/skills/prototype/SKILL.md, loom-design/skills/prototype/references/ui.md, loom-design/skills/prototype/references/logic.md, loom-design/skills/capture-intent/SKILL.md]
status: confirmed 2026-12-10 (canonical)
publication: automatic — authorized 2026-12-10 by kouko
intent_confirmed_sha: 6cf4740a8cbee1fc52f0f0dcf04edc3fc53f6f16

## Problem
When the user has a new idea, Loom offers only the full path: intent, plan, build, review and acceptance. There is no cheap way to first see whether the idea feels right before committing to that path. The existing prototype capability only answers an already-identified design question inside a known change, and explicitly declines when the problem is still vague, so an idea that is still vague cannot be tried out through Loom at all. The user either pays for the full path on ideas they would drop after one look, or leaves Loom to try ideas elsewhere.

## Proposed outcome
Loom can produce a quick, throwaway, runnable concept prototype of a new idea whose only purpose is to answer whether the idea is worth pursuing. When the user brings a new idea, Loom offers this concept prototype before the formal intent is confirmed. The concept prototype ends with a verdict and a short brief the user can bring back to start the formal path.

## Acceptance
1. Asked for a concept prototype of a new idea, Loom produces a runnable throwaway artifact, isolated from production code, in which the idea's key moment works; everything else may be faked.
2. The concept prototype ends with a verdict on whether the idea holds (holds, unclear, or does not hold) with one line of reason, what was faked, and a short brief the user can paste to start the formal path.
3. The concept prototype is aimed at about 15 minutes of work and stops at 30 minutes, keeping track of elapsed time itself rather than waiting to be told; one that cannot answer its question within that limit says what blocked it instead of continuing.
4. For a request to build a new idea, the user is offered the choice between a concept prototype first and building it properly, without adding a separate confirmation stop beyond the existing ones.
5. A concept prototype never confirms an intent, approves a spec, counts as acceptance, or is carried into production code; building the idea afterwards goes through the normal Loom path, and bringing its brief back skips only the offer, not the questions the normal interview still needs answered.
6. Existing prototype uses (comparing interface structures, exploring business rules) and existing capture-intent behaviour for requests that are not new ideas are unchanged.

## Constraints
- Lives in loom-design; the loom-code entry rule that sends feature and bug-fix requests to capture-intent is not changed.
- Capture-intent keeps exactly its existing decision point ① as its only stop.
- Follows the repository's skill folder and Module Criteria conventions.

## Out of scope
- A keepable "prototype worth keeping" path, unattended or overnight runs, multi-round polishing or judge loops in the style of the 100x main pipeline.
- Automated visual checks (screenshot viewport checks) and property or mutation verification borrowed from 100x.
- Changes to loom-code stations or to write-plan as the entry when loom-design is not installed.

## Open questions
- none
