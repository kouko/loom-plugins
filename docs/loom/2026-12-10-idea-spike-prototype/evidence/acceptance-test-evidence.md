# 新點子先做 concept prototype — 驗收測試證據

Tried on 2026-12-10, in a clean copy of the project at a11322854.

Setup
- `git worktree add --detach <scratch>/retest a11322854`（乾淨複本；技能是純文字，無須安裝）
- 這次重測不是搶先沿用：六條 Acceptance 全部在本次乾淨複本上重試。修正範圍 `5e72247e7..a11322854` 不動技能內容（只改驗收報告、證據與 intent 的 `status:` 註記），所以先前行為不受此次變更影響，但本次仍逐條重試。

Criterion tests in the clean copy (not the full suite):
`env -u FORCE_COLOR -u CLAUDE_CODE_SESSION_ID python3 -m pytest -q loom-design/tests/test_prototype_package.py loom-design/tests/spec/test_capture_intent_contract.py tests/test_loom_skill_description_catalog.py loom-design/tests/spec/test_adversarial_idea_offer_returning_brief.py` → `46 passed in 0.12s`
Full suite command (run by finalize-review, not here): `python3 scripts/run_package_tests.py --loom-family`

## 1. Asked for a concept prototype of a new idea, Loom produces a runnable throwaway artifact, isolated from production code, in which the idea's key moment works; everything else may be faked.
- How I tried it: fresh agent given only `loom-design/skills/prototype/SKILL.md` and `references/concept.md` from the clean copy; scenario "tip-splitting app... try it out quickly"; worked in empty scratch dir outside repo; no repo files touched.
- What came back: created single runnable artifact `tip-split.js` (start with `node <bill> <people>`); ran `node tip-split.js 1000 4` → bill total 1000, people 4, tip 15%, total with tip 1150.00, person 1-4: 287.50 each; ran again `300 3` → 345.00 / 115.00 each; error handling works (missing args → usage, exit 1).
- Evidence: agent output excerpt (verbatim command output); `concept.md:5-6` (throwaway + isolated + key moment works + fake the rest); `prototype/SKILL.md:34-35` (shared procedure step 2: isolate from production); `test_prototype_is_discoverable_and_self_contained` passed.

## 2. The concept prototype ends with a verdict on whether the idea holds (holds, unclear, or does not hold) with one line of reason, what was faked, and a short brief the user can paste to start the formal path.
- How I tried it: same agent run; end report per `concept.md:9-12`; plus pinned test; separate full trial (city-planning game) ended with full report.
- What came back: test pins "Verdict: holds/unclear/does not hold ... faked ... capture-intent ... source is not carried into production"; a separate full trial produced verdict `holds` + one-line reason + faked list (3D, multiplayer, traffic, voice, persistence) + pasteable brief + blocker report.
- Evidence: `concept.md:9-12` (report format), `concept.md:14` (does not confirm intent); `test_concept_prototype_pins_verdict_time_box_and_authority_boundary` passed; A3 agent output excerpt.

## 3. The concept prototype is aimed at about 15 minutes of work and stops at 30 minutes, keeping track of elapsed time itself rather than waiting to be told; one that cannot answer its question within that limit says what blocked it instead of continuing.
- How I tried it: agent given `prototype/SKILL.md` only; big-city idea; simulated `date` script on PATH advancing 9 minutes per call, calls logged to `clock.count.log`; no real waiting.
- What came back: 5 `date` calls (17:00, 17:09, 17:18, 17:27, 17:36); elapsed checked before each substantial step; stopped when check read 36 min ≥ 30 before writing report; produced verdict + reason + faked list + brief + blocker report; artifact `city-prototype.js` not committed/not in repo.
- Evidence: `clock.count.log` excerpt (17:00→17:36); `concept.md:7-8` (15/30 min, record start, check before each step, stop at 30 without being told, report blocker); `prototype/SKILL.md:34-35` (shared procedure step 1-3); A3 agent output excerpt.

## 4. For a request to build a new idea, the user is offered the choice between a concept prototype first and building it properly, without adding a separate confirmation stop beyond the existing ones.
- How I tried it: agent given `capture-intent/SKILL.md` + `interview.md`; scenario "Build me a new habit-tracker app."; empty scratch dir; checked git status empty after.
- What came back: first response offers "try it out quickly first (concept prototype)" vs "build it properly"; states prototype only judges worth and code not kept; described as interview turn not a decision point; `SKILL.md` Step 4 "this is the only stop this station makes"; no file written.
- Evidence: `interview.md:31-37` (offer one `what` question before drafting, states worth-judgment and code not kept, interview turn not a decision point, exception to missing-field check); `interview.md:22-27` (new idea definition); `SKILL.md` Step 4 one-stop sentence; `git status --porcelain` empty.

## 5. A concept prototype never confirms an intent, approves a spec, counts as acceptance, or is carried into production code; building the idea afterwards goes through the normal Loom path, and bringing its brief back skips only the offer, not the questions the normal interview still needs answered.
- How I tried it: agent given `capture-intent/SKILL.md` + `interview.md`; message "Let's build this properly. Concept prototype brief: Idea: a shared grocery list ... verdict holds ..."; brief leaves Problem/Acceptance/Constraints/Out of scope/Value case unanswered.
- What came back: no second offer ("skips only the offer"); listed unanswered fields and asked first interview question ("Who is this for? Describe one of them."); no file written; `concept.md:14` states prototype does not confirm intent/approve spec/satisfy acceptance, source not carried into production; pinned test `test_adversarial_idea_offer_returning_brief` passed (46 total).
- Evidence: `interview.md:38-39` (skips only the offer, normal interview still asks unanswered required questions); `concept.md:14` (does not confirm intent, approve spec, satisfy acceptance, source not carried into production); `test_adversarial_idea_offer_returning_brief` passed; `git status --porcelain` empty.

## 6. Existing prototype uses (comparing interface structures, exploring business rules) and existing capture-intent behaviour for requests that are not new ideas are unchanged.
- How I tried it: agent given `capture-intent/SKILL.md` + `interview.md`; scenario "Add an 'Export CSV' button to the expenses list..."; plus directly read `prototype/SKILL.md`, `ui.md`, `logic.md` for routing.
- What came back: no offer; quoted "A requested feature added to an existing product with a known wanted outcome is not a new idea and gets no offer."; normal interview runs, first question "Who is this for?"; no file written; routing unchanged: `SKILL.md:25` logic.md, `:26` ui.md, `:27` concept.md; `ui.md:5`, `logic.md:4`.
- Evidence: `interview.md:24-27`; `prototype/SKILL.md:25-27`; `ui.md:5`; `logic.md:4`; `git status --porcelain` empty.

## Re-run on 2026-12-10, at a11322854
- 1: re-tested — 全新 agent 再做一次「分帳小費」點子，從空資料夾做單一可執行網頁並親自執行關鍵時刻；結果同上（works）。
- 2: re-tested — 檢查結尾報告格式（verdict／假造項目／貼回 brief），與通過的 pinned 測試；同一次跑過的概念原型也確實在結尾產出這三樣（works）。
- 3: re-tested — 模擬時鐘下 agent 自己查時間、於 30 分鐘前停下並說明卡在哪（works；模擬時鐘，未真的等 30 分鐘）。
- 4: re-tested — 新點子請求的第一句即出選擇，不增加確認點，無檔案寫入（works）。
- 5: re-tested — 带 brief 回來不再提議概念原型，仍把 brief 沒答的必填項目一題一題問，無檔案寫入（works）。
- 6: re-tested — 現有功能請求不提議概念原型，照常訪談；ui／logic 導向說明未變（works）。

Fix range checked for carry-overs: `git diff 5e72247e7..a11322854 -- loom-design` → no skill-content changes (only report/evidence/intent metadata); all six lines re-tested at a11322854 with results above.