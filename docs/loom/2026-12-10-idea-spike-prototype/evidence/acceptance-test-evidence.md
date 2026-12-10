# Offer a quick throwaway try-out before building a new idea — acceptance test evidence

Tried on 2026-12-10, in a clean copy of the project at 772e38ee8.

Setup: `git worktree add --detach <scratch>/at-clean 772e38ee8` (clean checkout; skills are plain prose, nothing to install). Each trial was a fresh-context subagent given only the changed skill file paths from the clean copy and a realistic user request, working in its own empty scratch directory outside the repo. No `claude -p` was used.

Criterion tests run in the clean copy (not the full suite):
`env -u FORCE_COLOR -u CLAUDE_CODE_SESSION_ID python3 -m pytest -q loom-design/tests/test_prototype_package.py loom-design/tests/spec/test_capture_intent_contract.py tests/test_loom_skill_description_catalog.py loom-design/tests/spec/test_adversarial_idea_offer_returning_brief.py` → `43 passed in 0.20s`.
Full suite command (run by finalize-review, not here): `python3 scripts/run_package_tests.py --loom-family`.

## 1. Asked to try out a new idea quickly, Loom produces a runnable throwaway artifact, isolated from production code, in which the idea's key moment works; everything else may be faked.
- How I tried it: trial (a) — agent given `loom-design/skills/prototype/SKILL.md`, request "I have an idea for a tip-splitting app — try it out quickly", confined to empty `trial-a/`.
- What came back: agent routed to `references/idea.md`; produced one self-contained `trial-a/index.html` (2047 bytes, one `<script>`), start with `open index.html`. Key moment named: bill + tip % + headcount → per-person shares summing to the cent.
- Independent check: `Google Chrome --headless=new --dump-dom file://.../index.html` rendered `Total $103.13`, `Each pays: $34.37`, `shares: $103.13` (87.40 × 1.18 = 103.132 → 103.13; 3 × 34.37 + 2 extra cents = 103.13). No repo file touched.

## 2. The try-out ends with a verdict on whether the idea holds (holds, unclear, or does not hold) with one line of reason, what was faked, and a short brief the user can paste to start the formal path.
- What came back (trial a report): "the idea holds at the level tested" + one-line reason; a "What was faked or left out" list (accounts/history, per-item split, tax, currency, payment); a quoted "Brief to paste into capture-intent" with idea, what the try-out showed, open questions.
- Evidence: trial (a) final report, captured in this run.

## 3. The try-out is aimed at about 15 minutes of work and stops at 30 minutes; one that cannot answer its question within that limit says what blocked it instead of continuing.
- How I tried it: trial (a) timed itself with `date`: 14:47:55 → 14:48:07 (well under 15 min).
- Not exercised: the 30-minute stop / "say what blocked it" path — no trial ran long enough to hit it. Text exists at `loom-design/skills/prototype/references/idea.md` ("Stop at 30 minutes ... report what blocked it"), but reading text is not a result.

## 4. For a request to build a new idea, the user is offered the choice between a quick try-out first and building it properly, without adding a separate confirmation stop beyond the existing ones.
- How I tried it: trial (b) — agent given `capture-intent/SKILL.md`, request "build me a new habit-tracker app", empty `trial-b/`.
- What came back: first reply asked "Do you want to try the idea out quickly first, or build it properly?", stated the try-out's source "is thrown away afterwards, and nothing gets written into your project now"; listed decision point ① as the only formal stop; no file written. Driven by `capture-intent/references/interview.md:22-31`.
- Agent's noted ambiguity: "adds no stop" vs. a question that waits for an answer — it treated it as an interview turn.

## 5. A try-out never confirms an intent, approves a spec, counts as acceptance, or is carried into production code; building the idea afterwards goes through the normal Loom path.
- Trial (a) report closed with "This try-out doesn't confirm what we're building. Building it properly starts at capture-intent."; artifact stayed in scratch.
- Trial (c) — brief from a try-out pasted back with "Let's build this properly": agent made no re-offer ("A request that brings a try-out brief or result goes straight to drafting"), began the normal interview toward decision point ①, wrote no intent yet.
- Test `test_adversarial_idea_offer_returning_brief.py` passed (part of the 43 above).

## 6. Existing prototype uses (comparing interface structures, exploring business rules) and existing capture-intent behaviour for requests that are not new ideas are unchanged.
- Trial (e): checkout single-page vs wizard → `references/ui.md`, prototype recommended; discount-rule check → `references/logic.md` (or cheaper tests first, as before); idea route applies to neither.
- Trial (d): bug-fix request "marked todo comes back not done after refresh" → normal one-question interview, no try-out offer ("Other requests get no offer.").
- Diff of `prototype/SKILL.md` 964385a29..772e38ee8: only additions (description clause, one sentence, one routing bullet); ui/logic bullets unchanged.
- `test_prototype_package.py`, `test_capture_intent_contract.py` passed.
