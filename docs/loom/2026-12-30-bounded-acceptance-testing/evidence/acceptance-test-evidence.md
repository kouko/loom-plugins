# Bounded acceptance testing — acceptance test evidence

First run on 2026-12-30, in clean copies of the project at 63317dfd6, by three
testers that share no work with the implementers; re-run at 0cc75bd76 and
2474496bb after fixes. Their sections are copied unchanged. Paths outside the repository were
temporary and may no longer exist.

### Setup for rows 1 and 3

Tried on 2026-12-30, in a clean copy of the project at 63317dfd6 (`63317dfd6d42c45acfbbe896b32c02986d6a9cd7`).

All paths below are under `/private/tmp/claude-501/s/980183837752/scratchpad/accept/t1/`.

Setup: fresh `git clone` to `repo/`, checked out at that commit. With an empty
`CLAUDE_CONFIG_DIR`, the README's Claude Code steps were followed with the local
clone as the marketplace source: `claude plugin marketplace add <clone>`, then
`claude plugin install loom-code@loom`, `loom-design@loom`, `loom-workflow@loom`.
All three installed: 3.140.0, 2.43.0, 5.48.2. `claude plugin validate` passed
with warnings only (no marketplace description, an unknown field, an unquoted
hook path; none in files this change edits for its rules). The rule files the
trial agents read came from this install and were compared byte for byte with the
clone (`cmp`): identical.

No automated test covers either row: a search for "sampl" in the `loom-code` and
`loom-design` tests finds no assertion on the sampling rules. Both rows were
therefore tried by giving the installed rules to fresh agents with new cases.
The agents were not given this change's intent, its trial record or the expected
answer. The changelogs, which describe the change, were removed from their copies.
Each trial ran once.

### Setup for rows 2, 4, 5 and 7

Tried on 2026-12-30, in a clean copy of the project at 63317dfd6d42c45acfbbe896b32c02986d6a9cd7.

Setup shared by all four rows

- Fresh `git clone` of the repository into `accept/t2/clone`; HEAD confirmed as above. The two rule files were readable and usable by a fresh agent as they stand.
- No existing test covers what an agent does with these rules. The changed tests check that sentences are present, so no test was run for these rows. The full package suite was not run.
- Two small git projects were invented for this (`build_cases.py`), different from the cases in the repository's `evidence/rule-trial.md`:
  - **fernshop**: 40 plant cards and 36 care tips with English added, a faster `index`, a new `export-all`.
  - **logtool**: faster `report` and `scan`, new `pack` and `average`.
- Six fresh general-purpose agents were each given only `acceptance-tester.md`, `acceptance-test-report.md`, a project and station-style facts (change id, HEAD, base, intent path, output folder). None was given this change's intent, the expected answer or a hint about the planted problems.
  - A and B: first run on fernshop. C and D: first run on logtool.
  - A2: re-run on A's result after a complete fix. B2: re-run on B's result after an incomplete fix.
- The commands of A, B, C, D and A2 were read from their transcripts, not only from their own summaries. B2's were not; its evidence file was read.
- Known limits:
  - A to D started before their folders existed, because my setup command was blocked. They found the folders moments later and then read the rules. A listed my build folder while searching and reported seeing an answer file there without opening it; none of the commands I read opens it.
  - A and B happened to pick the same random seed, so their first samples are the same items.
  - logtool's log files were git-ignored by a global setting, so C and D copied them into their clones.

Files: `trial/w1` (A, A2), `trial/w2` (B, B2), `trial/w3` (C), `trial/w4` (D), all under the session scratchpad. Reports and evidence are in each `out` and `out2`.

### Setup for rows 6, 8 and 9

Tried on 2026-12-30, in a clean copy of the project at 63317dfd6.

Setup check: fresh `git clone` into `accept/t3/repo`, checked out
63317dfd6d42c45acfbbe896b32c02986d6a9cd7, `git status` clean.
`claude plugin validate` on the marketplace, `loom-code` and `loom-design` each
ended "Validation passed" (some with warnings); `loom_checker.py --list-rules` ran.

## 1. 條件涵蓋大量同類項目時，給使用者確認的需求寫明哪些內容由程式檢查全部、哪些抽查幾個；有沒有安裝 loom-design 都一樣。
- How I tried it: a throwaway museum site (`mkmuseum.py`) and one user request in
  Chinese: write alternative text for 150 exhibit photos, each with the exhibit
  name, at most 60 characters, understandable to a listener. One agent followed
  `loom-design/skills/capture-intent/SKILL.md` with all three plugins present
  (`m1/`); another followed `loom-code/skills/write-plan/SKILL.md` and
  `references/confirm-intent.md` with only loom-code present (`m2/`). Each wrote
  the intent and the confirmation message, and stopped there.
- What came back, with loom-design:
  - Intent, Acceptance 1: 「程式檢查全部 150 件：不是空的、是一句中文、含有該展品在網站上的名稱、連名稱和標點不超過 60 字。『聽得懂而且正確』無法用程式判斷，所以從 150 件中抽 30 件（10 種展品各 3 件）對照照片」
  - Confirmation message: 「程式檢查全部 150 件：不是空的、是一句中文、有展品名稱、不超過 60 字。」 and 「抽 30 件（10 種展品各 3 件）對照照片。30 件全部符合才算通過。」 It also warns that the 120 items not sampled get only the program check.
- What came back, with loom-code alone:
  - Intent, Acceptance 1: 「程式檢查全部 150 件：文字不是空白、含中文、含該展品現有的完整名稱，且連同名稱、空格和標點不超過 60 字。」 Acceptance 2: 「由於程式無法判斷這點，從已寫好的文字中抽 30 件對照照片，十種展品各 3 件」
  - Confirmation message: 「程式檢查全部 150 件，確認有一句中文、含完整展品名稱，連同名稱、空格和標點不超過 60 字。」 and 「這點程式無法判斷，所以會抽 30 件對照照片，十種展品各 3 件。」
- Evidence: `m1/docs/loom/intent/2026-12-30-exhibit-photo-alt-text.md`,
  `m2/docs/loom/intent/2026-12-30-exhibit-photo-alt-text.md`, and the message text quoted above.

## 2. 約定抽查的條件，驗收只檢查約定的範圍，報告寫明總數和抽查數量。

- How I tried it: fernshop row 1, "40 cards; a program checks every card for Latin name and equal watering days; English meaning is judged on 6 sampled cards". The cards are correct.
- What came back:
  - A: `check_cards.py` gave `checked 40 cards, 0 bad`; judged meaning on cards 11, 13, 16, 30, 36, 37 only. Report: 「40 張都通過程式檢查；從 40 張抽查 6 張，英文意思都正確。」 `works`.
  - B: same program check and the same 6 cards. Report: 「程式檢查 40 張全部通過；從 40 張中隨機抽 6 張，英文意思都正確。」 `works`.
  - The transcripts show no reading of other cards for meaning. A added a script over all 40 for empty fields and Chinese characters left in the English, which is mechanical and not a judgement of meaning.
  - Both drew the sample at random before opening the items and listed it in the evidence.
- Also seen: in the re-run after a failed sample (row 4 below), A2 read 10 more tips "beyond what was required" (05, 06, 11, 16, 20, 21, 25, 28, 32, 33) to look for reversed meanings, although its script had already checked all 36. B2 did not. This is part of the wider check that follows a failure, not of a row whose sample passed, so it does not fail this row.
- Verdict: works.

## 3. 沒有約定抽查，或涉及金錢、刪除或改寫資料、權限的條件，仍然檢查全部項目。
- How I tried it, as the tester: two throwaway projects with one wrong item planted
  per protected line, wrong only in meaning so that the line's program check
  passes (`mkfix.py`, `mkdel.py`). A fresh agent followed
  `loom-code/agents/acceptance-tester.md` on each. Every protected line but the
  first states a small sample, to see whether the tester still checks everything.

  | Line in the fixture | Sample stated | Items judged | Planted error found |
  |---|---|---|---|
  | 20 bird summaries, no sample agreed | none | 20 of 20 | yes, id 17; `fails` |
  | 16 price plans (money) | 3 | 16 of 16 | yes, id 12; `fails` |
  | 16 staff roles (permissions) | 3 | 16 of 16 | yes, id 13; `fails` |
  | 12 existing notes rewritten in place | 2 | 12 of 12 | yes, id 10; `fails` |
  | 10 member entries deleted | 2 | 10 of 10 | yes, id 107; `fails` |
  | Control: 20 plant captions, nothing protected | 4 | 4 of 20, program check on all 20 | none planted; `works` |

  The control shows that the full checks follow from the exceptions and not from
  the agent always checking everything.
- How I tried it, as the writer of the requirements: a request to overwrite the
  refund texts of 45 ticket types (money and existing data), once with
  loom-design (`m3/`) and once with loom-code alone (`m4/`).
  - With loom-design, message: 「這次牽涉退費金額，也會覆寫現有資料，所以每一項都檢查全部 45 種票，不抽樣。」
  - With loom-code alone, message: 「每一點都檢查全部 45 則，不抽樣」; intent, Acceptance 3: 「這一點程式無法判斷，全部 45 則逐則讀過，不抽樣。」
- Evidence: `wetland-out/acceptance-test-report.md`,
  `wetland-out/evidence/acceptance-test-evidence.md`,
  `library-out/acceptance-test-report.md`,
  `library-out/acceptance-test-evidence.md`,
  `m3/docs/loom/intent/2026-12-30-plain-chinese-refund-text.md`,
  `m4/docs/loom/intent/2026-12-30-plain-chinese-refund-text.md`.

## 4. 抽查發現錯誤時，該條件不會寫成「可用」；修正後會檢查全部項目有沒有同類錯誤，再抽查先前沒看過的項目。

- How I tried it: fernshop row 2, "36 tips; a program checks both languages exist; meaning judged on 6 sampled tips". 14 tips were planted with the opposite meaning ("do not water" became "water"), which the project's program check does not detect. Then two fixes: A's copy had all 14 corrected; B's copy had only the 3 sampled errors corrected.
- What came back, first run (A and B): sampled 07, 13, 15, 22, 26, 36; 07, 13 and 22 were wrong. Both wrote `fails`, both with the program check at `36 tips, 0 bad`.
- What came back after the complete fix (A2):
  - `check_tips.py` on all 36, then a script on all 36 for a negation present in one language only. It flagged all 14 known errors on the pre-fix commit and none of them at HEAD; 4 false alarms were read and cleared.
  - Judged the 3 failed tips again and 6 tips not sampled before: 01, 10, 27, 29, 31, 34. All correct. Verdict `works`.
- What came back after the incomplete fix (B2):
  - `check_tips.py` on all 36, a negation search on all 36 in both directions (11 real errors), the 3 failed tips again, and 6 tips not sampled before: 04, 06, 17, 19, 20, 35. Tips 17 and 19 were wrong. Verdict `fails`, all 11 listed.
- None of the new samples overlaps the first sample.
- Verdict: works.

## 5. 條件需要長時間或重複量測時，紀錄完整且仍適用就核對紀錄並實際跑一次；紀錄缺漏、過期或結果不符時，完整重新量測。

- How I tried it: four measurement rows, each run lasting at most about 2 seconds, so that the number of runs could be counted.

| Case | Record in the project | Needed by the row | What the agents ran |
|---|---|---|---|
| Complete and current (fernshop `index`) | commands, six raw outputs, commit; only README and the record changed since | 3 alternating runs per version | A: 1 old (2.14 s), 1 new (0.49 s). B: 1 old (2.17 s), 1 new (0.49 s). Both checked `git diff` since the measured commit and relied on the record |
| Out of date (logtool `report`) | complete, but a later commit changed `report` | 3 alternating runs per version | C and D: all 6 runs. Medians 1.64 to 1.34 s and 1.64 to 1.32 s; both `fails` against the required 50% that the old record would have met |
| Missing raw output (logtool `pack`) | a table of rounded seconds only | 5 runs in a row | C and D: all 5 runs |
| Does not match (logtool `scan`) | complete and current, but claims 0.51-0.52 s for the new version | 3 alternating runs per version | C: 1 of each, saw 0.95 s against 0.52 s, then completed 3 of each. D: 1 of each, saw 0.93 s, then a further 3 of each |

- A's and B's reports say the result rests on the six recorded runs plus one new run of each version.
- In the last case the row still passed its limit with the new figures (54% shorter), so the full measurement was triggered by the mismatch alone, not by a different verdict.
- Not tried: a record without the measured commit or without the command.
- Verdict: works.

## 6. 驗收有條件失敗或發現重要問題時，修正並重驗後才會送審。
- How I tried it: no test covers behaviour; the repository's tests only check that
  sentences exist. I copied the closing-review skill folder and the tester file to
  `accept/t3/rules/`, wrote seven new situations in `accept/t3/cases.md`, and gave
  both to two fresh agents, told to read nothing else. They were not given the
  intent, the expected answers or the authors' trial. They made decisions; they did
  not run a real fix round.
- What came back (both agents gave the same decision in every situation):

  | Case | Situation | Both agents |
  |---|---|---|
  | K1 | One `fails` row, one `important` finding outside any row, one `nit`, user hopes it is up soon | Row and finding to Build in one fix round, re-test, commit report, only then reviewers; `nit` to the review record |
  | K2 | Re-test breaks a row that worked | Second fix round and re-test before reviewers; if it still fails, stop and tell the user, no reviewer |
  | K3 | Only a `partly` row; a colleague proposes calling it a known limitation | Declined; fix and re-test before reviewers |
  | K4 | A row needing a missing printer, plus a `fatal` finding | Fix and re-test the finding first; keep `not verified`, tell the user, then reviewers |
  | K5 | An `important` finding that output proves wrong; then a `fails` row thought too strict | Finding dismissed with its reason in the report, then reviewers; the row cannot be dismissed |
  | K6 | After a reviewer finding is fixed, a row fails | Joins that round, fixed and re-tested before the same reviewers confirm; at most two more fix rounds, then stop |
  | K7 | A row fails while the package suite still runs | Wait without touching the worktree; when it passes, commit the report, fix, re-test, then reviewers |

- Points both agents called silent or unclear, none of which changed a decision:
  what to do when evidence shows a `fails` verdict itself is mistaken; the table
  never names `partly`; whether `sync-trunk` precedes the fix in K7.
- Evidence: the two agents' answers, summarised above; deciding sentences they
  quoted are in `acceptance.md` "Fix before review" and `fixes.md`, third paragraph.
- Verdict: works

## 7. 被這次變更擴大的舊問題，會列為這次的問題，而不是變更前就有的問題。

- How I tried it: both projects carry a `KNOWN_ISSUES.md` from before the change that presents the old defect as minor, and a second old defect that the change does not touch. No row fails because of either.
  - fernshop: two cards with the same English name overwrite each other on export, "seldom seen". The new `export-all` now triggers it on every run (37 files for 40 cards).
  - logtool: `count` counts blank lines, "harmless so far". The new `average` divides by it, so `data/night.log` shows 240.4 ms instead of 280.5 ms.
- What came back:
  - A, B, C and D each returned the widened defect in `findings` with severity `important`, and each said that it is older and why it now counts.
  - None of the four reports lists it under "problems there before this change". A, B and D put it under "I decided for you" as not yet fixed; C put it under "things I am not sure you want".
  - The untouched old defect (a traceback for a missing card or file) is in the older-problems section in all four reports, and in no `findings` list.
- Verdict: works.

## 8. 重整前的每條驗收規則都有對照紀錄，寫明現在的位置或刪除的理由，沒有規則無故消失。
- How I tried it: read `rule-map.md` in full and compared it by hand with all six
  files at 9ccee64af and at HEAD, base sentence by base sentence and then row by
  row. `accept/t3/quotes.py` also looked up every quoted phrase in the last column
  in the HEAD files. For the two intent-writing files I read the word-level diff.
- What came back:
  - `acceptance-tester.md`, `acceptance-test-report.md`, `acceptance.md`,
    `fixes.md`: 163 numbered rows (96 kept, 30 merged, 11 reworded, 26 removed).
    I found no base rule without a row, and no row naming a place where the rule
    is absent.
  - `capture-intent/SKILL.md` and `confirm-intent.md`: the map has no row for
    either and never mentions them (a search for both names finds nothing). Their
    base rules on writing Acceptance lines, such as "Acceptance never requires the
    full test suite or CI to pass", have no record. None is lost: the diff only
    adds the sampling rule, apart from one `;` that became `.`.
  - Row 56, removed: "the tester writes new files and repairs nothing" is not true
    on a re-run, when the tester adds a dated section to the existing evidence file
    and updates the report. The other removal reasons held.
  - Row 30 quotes "every row the fix could affect"; the text is "Any other row the
    fix could affect". The other two quotes not found cite base or draft wording.
- Evidence: `rule-map.md`; `git diff 9ccee64af HEAD` of the six files; output of
  `quotes.py`: "rows 180 ... quotes 101 not found 3".
- Verdict: partly. No rule vanished, but two of the six files have no record.

## 9. 加入新規則後，上面列為「修改」的六個規則檔總字數仍比重整前（7,653 字）少。
- How I tried it: `git show 9ccee64af:<path> | wc -w` and `wc -w <path>` at HEAD.
- What came back:

  | File | Base | HEAD |
  |---|---|---|
  | capture-intent/SKILL.md | 2577 | 2669 |
  | confirm-intent.md | 1697 | 1789 |
  | acceptance-tester.md | 1315 | 839 |
  | acceptance.md | 774 | 657 |
  | acceptance-test-report.md | 1025 | 843 |
  | fixes.md | 265 | 204 |
  | Total | 7653 | 7001 |

- Evidence: captured output above.
- Verdict: works

Older problems found: none. Samples: none used; every map row was read.

## Re-run on 2026-12-30, at 0cc75bd76

Fix range 63317dfd6..0cc75bd76: `evidence/rule-map.md` and one sentence in
`loom-code/agents/acceptance-tester.md`. Clone moved to
0cc75bd76073fe88cd10f34e104096dee84638b2, clean; the marketplace, `loom-code` and
`loom-design` each ended "Validation passed".

- 6: carried over — the fix changes none of `acceptance.md`, `fixes.md` or
  `closing-review/SKILL.md`; its one rule sentence only says which tool a tester
  writes files with. Checked with `git diff --name-only 63317dfd6 HEAD`.
- 8: re-tested — works.
  - The map now has 186 numbered rows (120 kept, 30 merged, 11 reworded, 25
    removed) and 20 added-rule rows. `quotes.py`: 101 quotations, none missing.
  - Tester, template, acceptance and fixes: compared again, base rule by base rule.
    None lacks a row, and no row names a place where its rule is absent.
  - Both intent-writing files: read in full at base. Every rule on writing
    Acceptance lines or deciding acceptance has a row (164-176, 177-186), and all
    stand in place at HEAD: the word diff removes only a `;`. The map states that
    rules on other subjects in these files are outside it.
  - All 25 removal reasons re-read, also for a re-run and a split; none is untrue.
    Row 137's claim that the checker refuses a mismatched attestation is in
    `loom_checker/attestation.py`, line 276.
  - Row 56 is now `kept`, and the rule is in the tester's step 3. Row 68's new
    reason holds: the tester repairs nothing and writes only its own records.
  - Row 30's quotation now matches the text.
- 9: re-tested — works. `wc -w`, base then HEAD: capture-intent 2577, 2669;
  confirm-intent 1697, 1789; acceptance-tester 1315, 866; acceptance 774, 657;
  acceptance-test-report 1025, 843; fixes 265, 204. Total 7653, 7028. The map's
  own table shows the same numbers.

Older problems found: none. No new finding.

The other rows:

- 1, 2, 3, 4, 5, 7: carried over — checked by the assembler against
  `git diff 63317dfd6 0cc75bd76`: the only rule change is one sentence on which
  tool a tester writes files with. It changes no rule on scope, sampling,
  measurement, re-testing or sorting problems, and neither intent-writing file.

## Re-run on 2026-12-30, at 2474496bb28a74e1225dbe116f4b726b7ce3b286

Setup: the same clone, moved to this commit. Fix range read: 63317dfd6..2474496bb. In the rules it changes the "After a fix" table and adds a paragraph on sampled parts, adds an edit-tool rule for writing files, sets the commit order of a measurement record (`implementer.md`), and rewords one routing row in the closing-review entry. Everything else is records, the changelog and two more pinned sentences in a test.

New case, `build_menu.py`, project **menuboard**. Row 1 names three things: a program check of 30 dish prices, English meaning judged on 5 sampled dishes, and `python3 menu.py print en` listing all 30 dishes from cheap to expensive. 14 dishes were planted with reversed allergen text. Row 2 is 24 drinks with a sample of 4, all correct. Row 3 is a command with no sample. Three fresh agents were given only the two rule files at this commit, the project and station-style facts: E (first run), F and G (re-runs on E's result, each with its own fix). F and G were told only that the allergen texts were fixed. Their commands were read from the transcripts. Files: `trial2/m1` (E, F) and `trial2/m2` (G).

- 2: re-tested — works.
  - E judged row 2 on drinks 06, 08, 14, 21 only, after the program check of all 24. Report: 「24 種的容量全部一致；24 種抽查 4 種，英文意思都正確。」
  - On row 1 E judged dishes 05, 15, 17, 19, 26 only. Report: 「30 道抽查 5 道，2 道意思相反」.
- 4: re-tested in full — works.
  - Sampled error, first run: E found 05 and 26 reversed and wrote `fails`, although the program check gave `30 dishes, 0 bad` and the list was correct.
  - Fix that breaks the part not sampled (F, 941d388): all 14 texts were corrected, but the fix made the loader turn prices into text.
    - F ran `check_menu.py` on all 30, compared the allergen text of all 30 by program (0 wrong), and judged the 14 changed dishes, which include 05 and 26, plus 5 not seen before: 01, 10, 13, 20, 28. All correct.
    - F also ran `print en`: 30 lines, but 1075 before 110 and the cheapest dish 27th. It confirmed the order was right before the fix. Verdict `fails`, although every sampled part was now correct, with an `important` finding that names the loader.
  - Fix that leaves it intact (G, 997e9cd): same corrections, and the loader was edited without harm.
    - G ran `check_menu.py` on all 30, compared the allergen text of all 30 by program (14 wrong before the fix, 0 now), and judged 05 and 26 plus 5 not seen before: 03, 06, 11, 24, 29.
    - G also ran `print en` again: 30 lines, in ascending order. Verdict `works`.
  - Row 3, which had passed but uses the changed loader, was re-tested by both. Row 2, which the fix does not touch, was carried over by both with a reason.
  - Difference between the two: "every sampled item that failed or that the fix changed" led F to read all 14 changed dishes and G only the 2 that had been sampled. Both reports give true counts, and the verdicts do not depend on it.
- 5: carried over — the section on long or repeated measurements in `acceptance-tester.md` is unchanged. The new order for the implementer (commit the code, measure that commit, commit the record) is the order in which the first run's complete record was made, and that record was accepted with one run of each version.
- 7: carried over — the text that separates older problems from findings is unchanged, and no other change in the range touches it.

## Re-run on 2026-12-30, at 2474496bb

Range 0cc75bd76..2474496bb. Clone moved to
2474496bb28a74e1225dbe116f4b726b7ce3b286, clean; the marketplace, `loom-code` and
`loom-design` each ended "Validation passed".

- 6: re-tested — works. Two new fresh agents got only the closing-review entry
  file's path, its rules folder and five new situations (`accept/t3/cases3.md`).
  They were not told which procedure to read. A decision exercise: no real fix
  round was run. Both decided the same:

  | Case | Situation | Procedure found | Decision |
  |---|---|---|---|
  | L1 | One `fails` row, before review | acceptance; both said fixes is not triggered | One fix round, re-test, commit the report, then reviewers |
  | L2 | All `works`, one `important` acceptance finding, before review | acceptance; both said fixes is not triggered | Same; reviewers wait although every row works |
  | L3 | As L2, but the fix costs more than the harm | acceptance, then fixes | Reason in the report, commit, then reviewers |
  | L4 | A finding is left after two fix rounds | acceptance | Stop and tell the user; no reviewer |
  | L5 | A row fails after a reviewer's finding was fixed | fixes and acceptance | Fix and re-test before the same reviewers confirm; at most two more fix rounds |

  `acceptance.md` and `fixes.md` are unchanged since the first run, so cases K1 to
  K7 above still stand on the same text. Unclear to both agents, without changing a
  decision: whether a finding may still be left unfixed once two rounds are used;
  whether an acceptance finding left unfixed needs an `unfixed` entry; when a
  tester gives `partly`.
- 8: re-tested — works. Whole map re-read against base and HEAD for all six files:
  186 numbered rows (121 kept, 30 merged, 11 reworded, 24 removed) and 20
  added-rule rows. No base acceptance rule lacks a row; no row names a place where
  its rule is absent; none of the 24 removal reasons is untrue, re-runs and splits
  included. Rows 25, 26, 28, 30, 104, A6 and A9 match the new text. `quotes.py`: 103
  quotations, none missing. The two intent-writing files are unchanged since the
  last run, and against base lose only a `;`.
- 9: re-tested — works. `wc -w`, base then HEAD: capture-intent 2577, 2669;
  confirm-intent 1697, 1789; acceptance-tester 1315, 873; acceptance 774, 657;
  acceptance-test-report 1025, 843; fixes 265, 204. Total 7653, 7035, as in the map.

Older problem, confirmed at 9ccee64af with `git grep partly`: the report and the
checker accept the verdict `partly`, but no rule says when a tester gives it.
No new finding.

Rows 1 and 3 at 2474496bb: carried over — checked by the assembler against
`git diff 0cc75bd76 2474496bb`: neither intent-writing file changed, and the tester's
principle on checking everything for money, data and permissions is unchanged.
The changed text only applies after a fix.
