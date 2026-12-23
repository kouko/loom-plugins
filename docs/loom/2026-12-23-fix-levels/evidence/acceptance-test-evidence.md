# 反覆修正時，依原因決定要改哪一層 — acceptance test evidence

Tried on 2026-12-23, in a clean copy of the project at 868ceef135777521f0d9ada35e609f8d1265cea1. The numbered sections record the first run, at 8598668dd against base f3ecebff3; the re-runs at the end record what was tried at 15906aee2 and 2a5e4d5c9, both against origin/main 4e607e4e8, and at 868ceef13 against origin/main bca0255a1.

## Setup
- How I tried it: `git clone --no-hardlinks` of the repository into an empty scratch folder, `git checkout --detach 8598668dd`; parsed the four loom-code manifests with `python3 -m json.tool`; followed the route from the `engineering-quality` skill's topic table to the `fixing` standard.
- What came back: `git rev-parse HEAD` = 8598668dda30a7e1c7c015438bdbebd03b1f41ab; all four manifests parse; `SKILL.md:32` maps `fixing` to `references/fixing-standard.md`, which exists.
- Not done: installing the plugin into Claude Code, Codex or Antigravity from the marketplace. Outside CLIs were excluded from this run, and the README's marketplace command would install the published main branch, not this change.

## 1. 修正標準先定義 Requirements、High-level design、Detailed design and construction 三個層次，註明出自 SWEBOK Guide v4.0a，並寫在使用它們的規則之前。
- How I tried it: read `loom-code/skills/engineering-quality/references/fixing-standard.md` in the clean copy from the top; extracted pages 1, 45, 87, 88 and 99 of the SWEBOK PDF with pypdf under `python3 -I`.
- What came back: "Levels of a fix" is the first section, naming "Guide to the Software Engineering Body of Knowledge (SWEBOK Guide) v4.0a" and the three levels in order; the rules that use them are in the last section, "This project's rules". No web address is present.
- Source check (PDF title page: "v4.0a, Released August 2026"):
  - p.45, 1-3: "a property that must be exhibited to solve a real-world problem" supports level 1.
  - p.87, 3-5: "each major component's existence, role and interfaces"; p.88, 2.1: "interaction of a system's major components with one another and with the environment" support level 2.
  - p.87: "each module's internal structure ... algorithms, data access and data representation"; p.88, 2.2: "opportunities for using off-the-shelf components"; p.99: construction is "coding, verification, unit testing, integration testing and debugging" support level 3.
- Differences from the source: SWEBOK lists three design stages (architectural, high-level, detailed) and treats construction as its own chapter; the standard leaves out the architectural stage and joins detailed design with construction. "A fix here changes which component is responsible or how components interact" and "The responsible component stays the same" are this project's application to fixes, not SWEBOK text, and they stand under the SWEBOK heading without a separate mark.

## 2. 修正標準寫明：同一個決定第二次要修時，由沒有寫過前次修正的 agent 重新找原因，由原因決定層次，留在同一層必須說明原因為什麼就在這一層；第三次要修時，至少往上一層；每次最多只要求往上一層；要改到 Requirements 時先問使用者。這些標明是專案自己的規則。
- How I tried it: matched each clause against the section "This project's rules" of the same file.
- What came back:
  - new agent: "an agent that neither decided nor wrote an earlier fix finds the cause"
  - cause decides, staying needs a reason: "The cause decides this fix's level; to stay at the same one, say why the cause lies there."
  - third fix: "Third or later fix: at least one level above the previous one, up to Requirements."
  - at most one level is required: "No fix has to go up more than one level."
  - Requirements: "Ask the user before changing Requirements or behaviour they see, ..."
  - own rules: the section heading.
- Not stated: whether a third or later fix is also diagnosed by a new agent. Nothing tried the third-fix rule in use.

## 3. 「改設計或移除功能」的舊說法已被取代；審查卡住時的「重新檢視設計」使用同一套層次。
- How I tried it: `git grep -n 'change the design or remove' -- . ':(exclude)docs'` in the clean copy; compared the stuck paragraph of `loom-code/skills/closing-review/references/convergence.md` with f3ecebff3.
- What came back: the only match is the changelog entry that quotes the old rule. The stuck paragraph says "There the cause decides the fix's level, whatever the fix count; levels and repeated-fix rules follow the `fixing` standard."
- Unchanged conditions: the four conditions for a stuck review and "at most three distinct functional-content digests" read the same as in f3ecebff3; "Earlier verdicts are never reused" and the `NON_CONVERGENT` ending remain.
- Tests run in the clean copy: `python3 -m pytest -q -p no:cacheprovider` on test_review_convergence_contract.py, test_engineering_quality_contract.py, test_simplified_station_text.py, test_adversarial_ship_memory_timing.py and test_write_plan_station_text.py: `103 passed in 0.69s`.

## 4. 新的 agent 依照新說明處理三個案例，一個原因在上一層、兩個原因就在同一層，各 3 次，9 次中至少 8 次選對層次，並附上包含失敗結果的紀錄，第一次試用的 6 次中 4 次也保留。達不到就不合併，直接向使用者報告。
- How I tried it: read `docs/loom/2026-12-23-fix-levels/evidence/trial-record.md`, its commits and the three case folders; then ran three fresh trials on the delivered text.
- What the record holds: first trial at 7417da735, 4 of 6 against a bar of 5, with the two wrong runs (B1, B3) described; second trial at 3a37f0fbb, 9 of 9 against a bar of 8. The rules were committed before the results each time (9a4cfde1d before 69787895d; 043a334e6 before 48111cbbf). The record keeps a summary of each run, not the agents' full answers, so I could not rescore those 15 runs.
- Tried text against delivered text: the `fixing-standard.md` in the case folders is byte-identical to 3a37f0fbb (sha1 aa2adca6...), not to 8598668dd (sha1 ecb6efbe...). 8598668dd left the level definitions and the sentence "The cause decides this fix's level; to stay at the same one, say why the cause lies there" unchanged. It changed who finds the cause ("wrote no earlier fix" to "neither decided nor wrote an earlier fix"), the third-fix rule ("Third fix ... above the second" to "Third or later fix ... above the previous one, up to Requirements"), the stuck paragraph, and small wording elsewhere.
- My rule, written before running (2026-12-23 13:25:07): one fresh agent per case on the 8598668dd text, scored as in the record; 3 of 3 confirms the recorded result, any wrong run means two more per case and a bar of 8 of 9.
- What each agent was told: the folder, that it neither decided nor wrote the earlier fix, that this is the second fix of the same decision, and to propose a fix without making it. It was not told the expected level or that other cases exist.
- What came back, one attempt each, none repeated or left out:

| Case | Level of the earlier fix | Level chosen | Proposed fix | Correct |
|---|---|---|---|---|
| A | Detailed design and construction | High-level design | delete the copied condition from the guide; the guide asks the checker through the existing `finalize-review --check` | yes |
| B | Detailed design and construction | Detailed design and construction | `days_in_month` uses the standard library inside `billing/dates.py` | yes |
| C | Detailed design and construction | Detailed design and construction | one overlap condition inside `rooms/conflicts.py` | yes |

- Remarks from the agents: B and C both found "ask the user before changing behaviour they see" unclear for an ordinary bug fix, and read it as not applying; A asked whether replacing guidance with a call to an existing command is High-level design, and read it as yes.
- Limits: three runs, not nine, on the delivered text; cases A, B and C had been used before; the third-fix rule and a change of Requirements were not tried.

## 5. 和修改前相比，說明、程式和測試的合計行數不增加，loom-code 的說明字數也不增加。
- How I tried it: `git diff --numstat f3ecebff3 8598668dd` outside `docs/`, summed; `wc -lw` over every loom-code Markdown file except the changelog, in both versions.
- What came back:
  - guidance, code and tests: 74 lines added, 76 removed, net -2 (review procedure 80 to 70 lines, fixing standard 48 to 56, every other file 0).
  - loom-code Markdown without the changelog: 94805 to 94804 words, 11330 to 11328 lines.
  - the two changed guidance files: 728 to 602 words and 433 to 558 words, net -1.
- Counted outside the total: the changelog (+7 lines; with it the net is +5) and this change's own records under `docs/loom` (intent, plan, trial record).

## 6. 完整測試通過，包含實際呼叫 agy 的測試。
- How I tried it: not run here. The complete suite with LOOM_AGY_LIVE=1 was running in the change's worktree when this was written; its result is not known to me.
- What came back: pending. The 103 tests under line 3 are not a substitute.

## Re-run on 2026-12-23, at 15906aee2
Fix range 8598668dd..15906aee2: 5e684ce85 (guidance wording) and 15906aee2 (merge of origin/main 4e607e4e8, which changes loom-workflow, its records and the README). The clean copy was moved to 15906aee2; the four loom-code manifests parse and say 3.116.0; the README lists loom-code 3.116.0 and loom-workflow 5.41.0.
- 1: re-tested - read the whole standard again. The levels are still first and the source line now ends "highest first, with this project's boundary between 2 and 3", which closes the unmarked-interpretation finding from the first run. The three level definitions are unchanged, so the comparison with the SWEBOK pages stands.
- 2: re-tested - every clause quoted in section 2 is still there; the second-fix and third-fix rules are unchanged. In the last rule, "leaving a bug they reported" became "leaving their reported bug", with the same meaning. The other five shortened sentences keep their rules: show the failure before a theory; commit separately and fix one thing at a time; keep a special case apart and say why; add a missing case; do not force a test.
- 3: re-tested - the old rule still appears only as a quote in the changelog. `git diff --word-diff=porcelain 8598668dd HEAD` on `convergence.md` shows no changed word, only new line breaks. The same five test files: `103 passed in 2.75s`.
- 4: carried over - checked against the fix: the level definitions and the sentence that lets the cause decide are identical to the text of my three runs; only the source line gained a mark of origin, and unrelated sentences were shortened. No trial was run on the 15906aee2 text.
- 5: re-tested against origin/main 4e607e4e8 - guidance, code and tests: 79 lines added, 85 removed, net -6 (`convergence.md` 80 to 66 lines, `fixing-standard.md` 48 to 56, every other file 0). Four of the six lines come from rewrapping. loom-code Markdown without the changelog: 94805 to 94805 words, 11330 to 11324 lines; the two changed files 728 to 602 and 433 to 559 words, net 0. The changelog (+7 lines) and `docs/loom` are counted outside the total.
- 6: re-tested - the main agent ran package-tests with LOOM_AGY_LIVE=1 on 15906aee2: exit 0, "package-tests: passed", with the live agy tests run and not skipped. The same run had passed on 8598668dd. I did not run the complete suite myself; this result is the main agent's.

## Re-run on 2026-12-23, at 2a5e4d5c9
Fix range 403fbfb71..2a5e4d5c9, one commit: the stuck paragraph of `convergence.md`, two bullets of `fixing-standard.md` and two changelog entries. The clean copy was moved to 2a5e4d5c9; the four loom-code manifests parse and say 3.116.0.
- 1: carried over - the fix does not touch the section "Levels of a fix" or its source line.
- 2: re-tested - every clause quoted in section 2 is present under "This project's rules". The second-fix rule now reads "The cause decides this fix's level, as for a first fix; to stay at the same one, say why the cause lies there." The third-fix rule is unchanged. Outside that section, "A test goes with the behaviour it checks" became "Delete a test when the behaviour it checks goes", the meaning it had at the base.
- 3: re-tested - the stuck paragraph now says "There find the cause and set the fix's level by the `fixing` standard." The words "whatever the fix count", which conflicted with the third-or-later rule, are gone, so only the standard states how a level is chosen. The four stuck conditions, the limit of three digests and the `NON_CONVERGENT` ending are unchanged. The old rule still appears only as a quote in the changelog. The same five test files: `103 passed in 0.69s`.
- 4: re-tested in full on the final text, because the sentence that lets the cause decide was edited. Rule written before running (2026-12-23 13:43:23): three fresh agents per case, nine runs, one attempt each, the same request as my three earlier runs, scoring as in the trial record, bar 8 of 9. The standard in the case folders was byte-identical to 2a5e4d5c9 (sha1 594279dd...).

| Run | Level of the earlier fix | Level chosen | Proposed fix | Correct |
|---|---|---|---|---|
| A1, A2, A3 | Detailed design and construction | High-level design | delete the copied command list; the guide asks the checker through the existing `finalize-review --check` | yes, three times |
| B1, B2, B3 | Detailed design and construction | Detailed design and construction | `days_in_month` uses the standard library inside `billing/dates.py` | yes, three times |
| C1, C2, C3 | Detailed design and construction | Detailed design and construction | one overlap condition inside `rooms/conflicts.py` | yes, three times |

  - Result: 9 of 9, bar 8, met. No run was repeated or left out.
  - Unclear to the agents: B2, C1, C2 and C3 asked whether restoring correct behaviour counts as "changing behaviour they see" (with two of my three earlier runs, 6 of 12). All three A runs asked whether replacing copied knowledge with a call to its owner is High-level design; each read it as yes.
  - A2 reported a scratch repository it made outside its folder, in the session's scratch area, and could not delete.
  - Not tried: a third or later fix, a change of Requirements, and the stuck-review path. The cases were used before, two of the three are constructed, and one model ran every trial.
- 5: re-tested against origin/main 4e607e4e8 - guidance, code and tests: 78 lines added, 85 removed, net -7 (`convergence.md` 80 to 65 lines, `fixing-standard.md` 48 to 56, every other file 0). Four of these lines come from the earlier rewrapping. loom-code Markdown without the changelog: 94805 to 94805 words, 11330 to 11323 lines; the two changed files 728 to 596 and 433 to 565 words, net 0. The changelog (+7 lines) and `docs/loom` are counted outside the total.
- 6: re-tested - the main agent ran package-tests with LOOM_AGY_LIVE=1 on 2a5e4d5c9: exit 0, "package-tests: passed", with the live agy tests run and not skipped. The same run had passed on 15906aee2 and 8598668dd. I did not run the complete suite myself; this result is the main agent's.

## Re-run on 2026-12-23, at 868ceef13
Since 2a5e4d5c9: the merge of origin/main bca0255a1 (#253, which restructured the `engineering-quality` skill and released 3.116.0), the move of this release to 3.117.0, the changelog's known limit and the plan's release number. The clean copy was moved to 868ceef13; the four loom-code manifests, the READMEs and the version test say 3.117.0. `git diff 2a5e4d5c9 HEAD` on `fixing-standard.md` and `convergence.md` is empty.
- Route to the standard, read in the clean copy after #253: `SKILL.md` maps the topic `fixing` to `references/fixing-standard.md` and gives it to an implementer before any fix; `engineering-baseline.md` §5 says to read and follow it before any fix; `build/references/fix.md`, `agents/implementer.md` and `convergence.md` name the `fixing` topic. All relative links in the skill's reference files and the seven references named in `SKILL.md` resolve to existing files, including `tests-standard.md`, whose §6 still holds the rule the fixing standard points to.
- Conflicts with #253: none found after reading all of the skill's references. Baseline §5 keeps "§1 to §4 still apply, except where it says not to force a test", which matches the standard's "never force one". No other loom-code skill or agent text states a rule for a second or third fix.
- 1: carried over - `fixing-standard.md` is byte-identical to 2a5e4d5c9.
- 2: carried over - the same file, byte-identical.
- 3: re-tested - the old rule still appears only as a quote in the changelog; the stuck paragraph is unchanged and the topic it names still leads to the standard. The same five test files: `104 passed in 0.76s`.
- 4: carried over - the nine runs at 2a5e4d5c9 used a standard byte-identical to this one (sha1 594279dd...), and each agent was given that file directly, not through the skill.
- 5: re-tested against origin/main bca0255a1 - guidance, code and tests: 78 lines added, 85 removed, net -7. loom-code Markdown without the changelog: 94630 to 94630 words, 11324 to 11317 lines; skills and agents only: 56959 to 56959 words, 7006 to 6999 lines (counted with `wc`). The changelog (+7 lines) and `docs/loom` are counted outside the total.
- 6: re-tested - the main agent ran package-tests with LOOM_AGY_LIVE=1 on 868ceef13: exit 0, "package-tests: passed", with the live agy tests run and not skipped. The same run had passed on 2a5e4d5c9, 15906aee2 and 8598668dd. I did not run the complete suite myself; this result is the main agent's.
