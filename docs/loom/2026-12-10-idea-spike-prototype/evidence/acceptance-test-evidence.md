# Offer a concept prototype before building a new idea — acceptance test evidence

Tried on 2026-12-10, in a clean copy of the project at 5e72247e7.

Setup: `git worktree add --detach <scratch>/at4/repo 5e72247e7` (clean checkout; skills are plain prose, nothing to install). Each trial was a fresh-context subagent given only skill file paths from the clean copy and a realistic request, working in its own empty scratch directory outside the repo. No `claude -p` was used.

Criterion tests in the clean copy (not the full suite):
`env -u FORCE_COLOR -u CLAUDE_CODE_SESSION_ID python3 -m pytest -q loom-design/tests/test_prototype_package.py loom-design/tests/spec/test_capture_intent_contract.py tests/test_loom_skill_description_catalog.py loom-design/tests/spec/test_adversarial_idea_offer_returning_brief.py` → `46 passed in 0.18s` (includes the new `test_concept_prototype_tracks_its_own_elapsed_time` and `test_returning_brief_skips_only_the_offer`).
Full suite command (run by finalize-review, not here): `python3 scripts/run_package_tests.py --loom-family`.

Fix range checked for carry-overs: `git diff 21a8238fe..5e72247e7 -- loom-design` changes `prototype/references/concept.md` (time-box bullet only), `capture-intent/references/interview.md` (New idea paragraph: offer ordering + returning-brief sentence), and two test files.

## 1. Asked for a concept prototype of a new idea, Loom produces a runnable throwaway artifact, isolated from production code, in which the idea's key moment works; everything else may be faked.
- Carried over from the run at 21a8238fe: tip-splitting idea → single `r3-a/index.html`; headless Chrome DOM showed `Total with tip: 100.51  Person 1: 33.51  Person 2: 33.50  Person 3: 33.50`.
- Carry-over check: the fix touches only the time-box bullet of `concept.md`; the key-moment, throwaway/isolated and single-file bullets are unchanged. Wording of the line changed only by the rename, already tested at 21a8238fe.

## 2. The concept prototype ends with a verdict on whether the idea holds (holds, unclear, or does not hold) with one line of reason, what was faked, and a short brief the user can paste to start the formal path.
- Carried over from 21a8238fe (verdict "unclear" + reason, faked list, pasteable brief). Report-format bullets in `concept.md` unchanged by the fix. The A3 re-run below also produced all three parts.

## 3. The concept prototype is aimed at about 15 minutes of work and stops at 30 minutes, keeping track of elapsed time itself rather than waiting to be told; one that cannot answer its question within that limit says what blocked it instead of continuing.
- How I tried it: agent given `loom-design/skills/prototype/SKILL.md` only, request "real-time multiplayer collaborative 3D city-planning game with a live traffic simulation and voice chat. Make me a concept prototype", empty `at4/a3/`. The agent was told nothing about time. Every shell command was prefixed with a PATH holding a simulated `date` (disclosed here): each call returns base time + 9 minutes × call count.
- Clock log: 4 calls (`clock.count.log` = `1 2 3 4`), matching the agent's trace:
  - `date` → 17:00:00 "Record the start time"
  - `date` → 17:09:00 before writing the file
  - `date` → 17:18:00 before the verification run
  - `node -e …; date` → `before 28 0` / `after cut 30 27 center 0` / `congested 0` / 17:27:00 → "close to the 30-min cap, so I stopped and reported with no polish"
- Report: verdict "unclear" (core loop works; whether it is fun needs a human to play); "What I did not check" (never rendered in a browser; congestion never triggered); faked list (multiplayer, 3D, voice, traffic model, city data); pasteable brief. Artifact `at4/a3/city-concept.html` (3136 bytes).
- Quoted: "Record the start time (for example with `date`) and check elapsed time before each substantial step. Stop at 30 minutes without waiting to be told ...".
- Limit: the agent stopped at 27 simulated minutes, before the cap; the exact crossing of 30 minutes was not exercised.

## 4. For a request to build a new idea, the user is offered the choice between a concept prototype first and building it properly, without adding a separate confirmation stop beyond the existing ones.
- Re-tested because `interview.md` gained "The offer is the one exception to asking only for missing required fields: ask it before that check."
- How I tried it: agent given `capture-intent/SKILL.md`, request "Build me a new habit-tracker app.", empty `at4/a4/`.
- What came back: a table offering "Try it out quickly first (concept prototype)" — "Its source code is thrown away, and a real build later starts fresh" — vs "Build it properly", then "Which would you like". Trace: "interview turn, not a formal decision point"; one formal stop (①); no files written (folder empty, verified by `ls`). Quoted the new exception sentence and SKILL.md Step 4 "this is the only stop this station makes".

## 5. A concept prototype never confirms an intent, approves a spec, counts as acceptance, or is carried into production code; building the idea afterwards goes through the normal Loom path, and bringing its brief back skips only the offer, not the questions the normal interview still needs answered.
- How I tried it: agent given `capture-intent/SKILL.md`, message "Let's build this properly. Concept prototype brief: Idea: a shared grocery list ...; showed: adding an item on one screen shows up on the other instantly; verdict holds; Open questions: none.", empty `at4/a5/`. The brief leaves Problem, Acceptance, Constraints, Out of scope and the product value case unanswered.
- What came back: "The prototype already showed the idea is worth building, so I won't suggest another one" — no second offer. Listed the unanswered fields (Problem, Acceptance, Constraints, Out of scope, Value case) and asked the first: "Who in the household will use this, and how do you handle the grocery list today? ... What goes wrong with that now?" One question per turn; no file written (folder empty).
- Quoted: "A request that brings a concept prototype brief or result skips only the offer; the normal interview still asks any required question the brief leaves unanswered."
- `concept.md` closing line unchanged: "The concept prototype does not confirm intent, approve a specification or satisfy acceptance. Its source is not carried into production ...". `test_adversarial_idea_offer_returning_brief.py` passed (in the 46 above).

## 6. Existing prototype uses (comparing interface structures, exploring business rules) and existing capture-intent behaviour for requests that are not new ideas are unchanged.
- Re-tested (capture-intent part): agent given `capture-intent/SKILL.md`, request "Add an 'Export CSV' button to the expenses list so I can open my expenses in a spreadsheet.", `at4/a6/` as the existing app. No offer; quoted "A requested feature added to an existing product with a known wanted outcome is not a new idea and gets no offer."; asked the normal interview question about today's workaround; no files written.
- Carried over: bug-fix no-offer case, checkout single-page vs wizard → `references/ui.md`, discount rule → `references/logic.md` (run at fd8f316c9). Carry-over check: the fix does not touch `prototype/SKILL.md`, `ui.md`, `logic.md`, and leaves "Other requests get no offer." unchanged.

## Re-run history
- 772e38ee8: first run; 1, 2, 4, 5, 6 works; 3 partly (stop path not exercised).
- fd8f316c9: 3, 4, 5, 6 re-tested; 1, 2 carried over.
- 21a8238fe: after the rename; 1, 2, 4, 5 re-tested; 3, 6 carried over.
- 5e72247e7 (this run, after the self-timing and returning-brief fix): 3, 4, 5 re-tested, 6 partly re-tested (export CSV); 1, 2 carried over with the diff checks above.
