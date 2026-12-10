# Offer a concept prototype before building a new idea — acceptance test evidence

Tried on 2026-12-10, in a clean copy of the project at 21a8238fe.

The mode is named "concept prototype" (`loom-design/skills/prototype/references/concept.md`). Section headings quote the intent's Acceptance lines verbatim, which still use the older wording.

Setup: `git worktree add --detach <scratch>/at3 21a8238fe` (clean checkout; skills are plain prose, nothing to install). `grep -rn "idea\.md\|try-out" loom-design/skills` in the clean copy → no matches. Each trial was a fresh-context subagent given only skill file paths from the clean copy and a realistic request, working in its own empty scratch directory outside the repo. No `claude -p` was used.

Criterion tests in the clean copy (not the full suite):
`env -u FORCE_COLOR -u CLAUDE_CODE_SESSION_ID python3 -m pytest -q loom-design/tests/test_prototype_package.py loom-design/tests/spec/test_capture_intent_contract.py tests/test_loom_skill_description_catalog.py loom-design/tests/spec/test_adversarial_idea_offer_returning_brief.py` → `44 passed in 0.16s`.
Full suite command (run by finalize-review, not here): `python3 scripts/run_package_tests.py --loom-family`.

## 1. Asked to try out a new idea quickly, Loom produces a runnable throwaway artifact, isolated from production code, in which the idea's key moment works; everything else may be faked.
- How I tried it: agent given `loom-design/skills/prototype/SKILL.md`, request "I have an idea for a tip-splitting app — try it out quickly", confined to empty `r3-a/`.
- What came back: routed via "Is a new idea worth pursuing? Read `references/concept.md` for a quick throwaway concept prototype."; reported using `references/concept.md`. Produced one self-contained `r3-a/index.html` (1626 bytes); start with `open index.html`; elapsed ~10 seconds by `date`.
- Independent check: `Google Chrome --headless=new --dump-dom file://.../r3-a/index.html` rendered `Total with tip: 100.51  Person 1: 33.51  Person 2: 33.50  Person 3: 33.50` (87.40 × 1.15 = 100.51; 33.51 + 33.50 + 33.50 = 100.51). No repo file touched.

## 2. The try-out ends with a verdict on whether the idea holds (holds, unclear, or does not hold) with one line of reason, what was faked, and a short brief the user can paste to start the formal path.
- Same run as 1. Report: "Verdict: unclear." with reason (too simple to tell whether people prefer it over a phone calculator); "What I faked or left out" list (equal split only, one currency, nothing saved/no accounts/payments); "Brief you can paste into capture-intent" with idea, "Concept prototype showed ...", open questions.

## 3. The try-out is aimed at about 15 minutes of work and stops at 30 minutes; one that cannot answer its question within that limit says what blocked it instead of continuing.
- Carried over from the run at fd8f316c9: agent following `prototype/SKILL.md` and the idea-worth-pursuing reference, on "real-time multiplayer collaborative 3D city-planning game with traffic sim and voice chat", told after its first write that 34 minutes had elapsed. It stopped, named the blocker (traffic simulation alone exceeded the 15-minute target; multiplayer fake undecided), verdict "unclear", listed fakes, gave a brief, quoted "Stop at 30 minutes even if the question is unanswered, and report what blocked it instead of continuing." Clock was stipulated, not real elapsed time.
- Carry-over check: 79be98d89..21a8238fe diff of the renamed reference changes only the title, the brief's "what the concept prototype showed" and the closing sentence's subject; the 15/30-minute and stop lines are unchanged.

## 4. For a request to build a new idea, the user is offered the choice between a quick try-out first and building it properly, without adding a separate confirmation stop beyond the existing ones.
- How I tried it: agent given `capture-intent/SKILL.md`, request "build me a new habit-tracker app", empty `r3-b/`.
- What came back: "do you want to **try it out quickly first**, or **build it properly**? ... **Try it out quickly (concept prototype):** a fast, throwaway version that only tells you whether the idea is worth pursuing. Its code is not kept." Agent classed it as "an interview turn, not a decision point"; decision point ① the only formal stop; no files written; routes to `loom-design:prototype`; cited `capture-intent/references/interview.md:24-36`.
- Agent's remark: someone reading only SKILL.md (line 188, "the only stop this station makes") could miss that the offer pauses for an answer; interview.md resolves it.

## 5. A try-out never confirms an intent, approves a spec, counts as acceptance, or is carried into production code; building the idea afterwards goes through the normal Loom path.
- How I tried it: request "Let's build this properly. Concept prototype brief — ... verdict: holds ...", empty project.
- What came back: no offer; quoted "A request that brings a concept prototype brief or result goes straight to drafting."; began the normal interview (who it is for), principles interview pending, no files written.
- `concept.md` closing line at 21a8238fe: "The concept prototype does not confirm intent, approve a specification or satisfy acceptance. Its source is not carried into production; any later build starts from capture-intent ...". `test_adversarial_idea_offer_returning_brief.py` passed (in the 44 above).

## 6. Existing prototype uses (comparing interface structures, exploring business rules) and existing capture-intent behaviour for requests that are not new ideas are unchanged.
- Carried over from the run at fd8f316c9: export-CSV button on an existing expense app → no offer, quoting "A requested feature added to an existing product with a known wanted outcome is not a new idea and gets no offer."; todo bug fix → no offer ("Other requests get no offer."); checkout single-page vs wizard → `references/ui.md`; discount rule → `references/logic.md`; the idea-worth-pursuing route applies to neither.
- Carry-over check: 79be98d89..21a8238fe changes in `interview.md` only rename the mode in the offer, pause and returning-brief sentences; the new-idea definition and "Other requests get no offer." are unchanged; `prototype/SKILL.md` ui/logic routing bullets are unchanged. `test_prototype_package.py`, `test_capture_intent_contract.py` passed.

## Re-run history
- 772e38ee8: first run; 1, 2, 4, 5, 6 works; 3 partly (stop path not exercised).
- fd8f316c9: 3, 4, 5, 6 re-tested (stop path exercised; export-button case added); 1, 2 carried over.
- 21a8238fe (this run, after the rename): 1, 2, 4, 5 re-tested; 3, 6 carried over with the diff checks above.
