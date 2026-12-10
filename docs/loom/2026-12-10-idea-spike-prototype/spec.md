# Offer a quick throwaway concept prototype before building a new idea — spec
intent: 2026-12-10-idea-spike-prototype@a7871e099
pre-build-review: not-required — skill prose only; no security, data, public contract or cross-system architecture change, and requirements are unambiguous

## Requirements
REQ-1 — Concept prototype artifact
  WHEN the user asks to try out a new idea quickly, the prototype skill shall produce a runnable throwaway artifact isolated from production code in which the idea's key moment works and the rest may be faked → Acceptance #1
REQ-2 — Concept prototype verdict and brief
  WHEN a concept prototype ends, the prototype skill shall report a verdict (holds, unclear, does not hold) with one line of reason, what was faked, and a short brief the user can paste to start the formal path → Acceptance #2
REQ-3 — Time box
  WHEN a concept prototype runs, the prototype skill shall aim at about 15 minutes, stop at 30 minutes by recording its start time and checking elapsed time itself before substantial work, and report what blocked an unanswered question instead of continuing → Acceptance #3
REQ-4 — Offer before building
  WHEN capture-intent receives a request to build a new idea, it shall offer a quick concept prototype first or building it properly during its interview, adding no confirmation stop beyond decision point ①; per the user's agreed option B, "一律先進 capture-intent，由它在第一個決策點順便問：『要先花 15 分鐘試做，還是直接正式做？』"; and per the user's "capture-intent 詢問是否要試做時 要跟使用者清楚說明當前試做的目的 以及是否會留下原始碼", the offer states the concept prototype's purpose and that its source code is not kept → Acceptance #4
REQ-5 — Concept prototype authority boundary
  WHEN a concept prototype completes, the prototype skill shall not treat it as intent confirmation, spec approval, acceptance or production code; a later build follows the normal Loom path; a returning brief skips only the offer, and capture-intent still asks any required question the brief leaves unanswered → Acceptance #5
REQ-6 — Existing uses unchanged
  WHEN the request is a UI-structure comparison, a business-rule exploration, or a capture-intent request that is not a new idea, behaviour shall stay as before → Acceptance #6

## Design decision
- agent-decided: add the concept prototype as a third artifact reference (`references/concept.md`) routed from prototype's "Choose the artifact" list, matching the existing per-capability split (Module Criteria add = one file plus one routing entry).
- agent-decided: relax decision condition 1 only by stating that whether a new idea is worth pursuing counts as the unresolved decision; conditions 2 and 3 stay.
- agent-decided: the offer sits in capture-intent's interview (`references/interview.md`, which Step 1 already requires reading; SKILL.md body is at its 3500-word test cap), before drafting, so choosing the concept prototype skips writing a full intent; it is a `what` question and adds no stop. Choosing the concept prototype pauses intake; nothing is written.
- user-decided — option B over the smaller alternative (route only on the user's own "try first" words): word-based routing could misread requests.
- Placement in loom-design, per the user's "Explore 這一層是不是應該是放在 loom-design 裡比較適合？".

## Alternatives considered
- New standalone skill: duplicates prototype's isolation and authority rules; rejected.
- Ask at decision point ① after drafting: wastes the drafted intent when the user picks the concept prototype; rejected.
- Changing the loom-code entry hook: out of scope per intent Constraints.

## Current state evidence
- Forward: loom-design/skills/prototype/SKILL.md "Choose the artifact" routes to references/logic.md and references/ui.md
- Reverse: loom-design/tests/test_prototype_package.py asserts the two references resolve; tests/test_loom_skill_description_catalog.py pins PROTOTYPE_DESCRIPTION_CHARS = 168
- Error: loom-design/skills/prototype/SKILL.md condition 1 "a vague problem needs clarification first" declines idea-level requests
- Data: no persistent data; artifacts are standalone files
- Boundary: loom-design/skills/capture-intent/SKILL.md "## Step 1 — Interview" is the only pre-draft surface; SKILL.md is 3573 words against the 3750-word soft target

## UI flows
N/A

## Requirements change (2026-12-10 reconfirmation)
- Changed obligations: REQ-3 adds self-tracked elapsed time; REQ-5 limits a returning brief to skipping the offer. Source: outside Codex review findings after a non-convergent episode.
- Evidence retained: REQ-1, REQ-2, REQ-4 (offer content), REQ-6 trials and tests. Evidence replaced: REQ-3 and REQ-5 acceptance trials, and every review verdict.
