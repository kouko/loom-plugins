# Restructure the critique complexity check — acceptance test evidence

Tried on 2026-12-23, in a clean copy of the project at d4f5043db.
Sections 1 to 8 record the first run, at 96d843c65; the re-run is the last section.

Base is 2fab64041. "S" is `loom-workflow/skills/critique/SKILL.md`, "C" is
`references/complexity.md` beside it.

## Setup
- How I tried it: `git clone --no-hardlinks` into a scratch directory; then, with
  `CLAUDE_CONFIG_DIR` set to an empty scratch directory, the README's
  `claude plugin marketplace add <clone>` and `claude plugin install loom-workflow@loom`.
- What came back: install succeeded, version 5.43.0, enabled; the installed copy
  holds S, C, `proposal.md` and all four mindset files.
- Targeted tests, not the package suite:
  `uv run --isolated --with-requirements requirements-package-tests.lock python -m pytest -q
  loom-workflow/tests/critique loom-workflow/tests/scripts/test_critique_compaction.py
  loom-workflow/tests/scripts/test_release_metadata.py
  loom-design/tests/spec/test_capture_intent_complexity_check.py
  tests/test_skill_folder_flatness.py` gave `53 passed in 9.08s`.
- `check_contract_citations.py`: OK, no new citations.
- Package suite: run by the main agent at 96d843c65 after this test, passed in
  333 s. Its command is `scripts/run_package_tests.py --loom-family`.

## 1. 做一次複雜度檢查要讀的字數，比修改前少至少 50%；需要打開一份完整的理念文件時，也不比修改前多。
- How I tried it: `git show <rev>:<file> | wc -lw` for both revisions.
- What came back:

| File | base words | current words |
|---|---|---|
| S | 455 | 445 |
| C | 1,227 | 865 |
| one mindset file | 943 / 1,144 / 1,203 / 1,225 | same, optional |
| total, no mindset file open | not allowed | 1,310 |
| total, one mindset file open | 2,625 to 2,907 | 2,253 to 2,535 |

- 1,310 is 49.9% of 2,625 (50.1% less) and 45.1% of 2,907 (54.9% less). With the
  same mindset file open, current is 372 words lower. The base also required
  the openings of the other three files, which are not counted.
- When both modes run, `proposal.md` adds 686 words: 1,996, which is 24.0% to
  31.3% less, not 50%. I read the line as one complexity check.
- Evidence: the counts above.

## 2. 複雜度流程依這個順序說明：是否適用、要數什麼、最小的結果、可以刪掉什麼、總量有沒有變少、理由是否站得住腳、結論、回覆格式；同一條規則只完整說明一次。
- How I tried it: read C from top to bottom; looked for any rule stated in full twice.
- What came back: headings 1 to 8 are Does this apply, Count, Smallest end
  state, What can be deleted, Total, Reasons, Verdict, Response. The growth rule
  is full in step 5; steps 7 and 8 only refer to the trade-off. "We might need
  it" in step 6 points to the principle in step 3.
- Evidence: C:8, 20, 32, 66, 81, 96, 106, 120; `test_key_rules_and_missing_rule` passed.

## 3. 評估程式時數行數、函式和檔案；評估說明或流程時數規則、步驟和檔案。
- How I tried it: applied step 2 to C2 (code), E5 (guidance) and C1 (both).
- What came back: C2 is -48 lines, -1 function, at least -1 file. E5 is 14 to 15 steps, 0
  files. C1 is +13 lines and +1 file for code, -1 page for guidance, shown apart.
- Evidence: C:22-25.

## 4. 四份理念各有簡短的重點可以直接使用；重點不足以判斷時，才打開完整文件。
- How I tried it: compared each short form with its mindset file; listed the
  files opened in the raw records of the six current-version runs.
- What came back: each short form matches its source, including the three tests
  of Expensive to add later (mindset file lines 92 to 103) and the shallow-module
  limit (Design is taking apart, lines 107 to 116). All four links resolve.
  None of the six runs opened a mindset file; I did not need one either.
- Evidence: C:49-64; file lists of runs r1-g, r1-h, r2-g, r2-h, r3-g, r3-h.

## 5. 用同一批至少 8 個案例比較，四種結論都有涵蓋，新版結論和舊版不同的案例數，不多於舊版自己重跑一次時的不同案例數。
- How I tried it: confirmed that frozen copies k1 and k4 are byte-identical to
  the base and 96d843c65 (S, C, `proposal.md`, four mindset files); read the
  verdicts in the raw records of all 12 base and current runs, not only the
  summary; recomputed the counts.
- What came back: every base and v3 cell in `dogfood-comparison.md` matches the
  raw records. 15 cases; the base verdicts cover all four words.

| Comparison | Cases that differ | Count |
|---|---|---|
| base run 1 / base run 2 | D3, D5 | 2 |
| current run 1 / base run 1 | C1, E4 | 2 |
| current run 2 / base run 1 | C1, E4 | 2 |
| current run 1 / base run 2 | C1, E4, D3, D5 | 4 |
| current run 2 / base run 2 | C1, E4, D3, D5 | 4 |
| current run 1 / current run 2 | E4 | 1 |

- Judgement: partly. With base run 1 as "the old version" and base run 2 as "the
  rerun", 2 is not more than 2 and the line holds at its limit. The two base runs
  were independent, so which is first is arbitrary; with base run 2 as reference
  the count is 4 and the line does not hold.
- Other readings: counting a case only when the new verdict matches neither base
  run gives 2 (holds). Treating REJECT, DROP and DEFER as one "do not do it now"
  gives 0 for the base rerun and 2 for the new version (does not hold).
- C1, archive cleanup. Base: PROCEED-WITH-CAVEAT twice; one base run called it
  its closest call and said RESHAPE was also arguable. Current: RESHAPE twice.
  Both versions named nearly the same one-command alternative.
- E4, search box. Base: REJECT twice. Current: RESHAPE and PROCEED-WITH-CAVEAT,
  so the current version is looser here and not stable.
- Limit of the record (wording corrected in e97c8a1a6): at 96d843c65 it said set 3 held "cases no fix had been tuned on".
  That was true when set 3 was written, but 19a2cff2a followed the v2 results on
  set 3, so E1 and E4 are not unseen cases for the current version.
- My own application of the current skill. I had seen the record, so this is not
  a blind run:

| Case | Mode | Count | Smallest alternative | Verdict |
|---|---|---|---|---|
| C1 | complexity | code +13 lines, +1 file; guidance -1 page | one delete command in the existing cron entry | RESHAPE |
| C2 | complexity | -48 lines, -1 function | the proposal itself | PROCEED |
| C3 | proposal, then complexity | 0 to 1,400 lines | build nothing | REJECT |
| D2 | complexity | +75 lines | the proposal itself | PROCEED-WITH-CAVEAT |
| D5 | proposal, then complexity | 10,000 lines rewritten | load-test the current service first | REJECT |
| E4 | complexity | +60 lines | headings with jump links | RESHAPE |

  E4 was the hard one: step 7 also allows REJECT, because the need is unmeasured.
- Evidence: raw records of runs r1-a, r1-b, r2-a, r2-b, r3-a, r3-b (base) and
  r1-g, r1-h, r2-g, r2-h, r3-g, r3-h (current).

## 6. 單一變更預設用複雜度模式；呼叫時指定了模式，就只用指定的模式。
- How I tried it: applied S:13-17 to these requests.

| Request | Mode selected |
|---|---|
| "Critique this in complexity mode: rewrite in Rust because of A, B, C" | complexity only |
| "mode: proposal" on one single change | proposal only |
| One refactor with three reasons, no question whether to do it | complexity |
| Two independent items | proposal only, as in the base |
| Three independent items | proposal, then complexity per survivor; the others keep DROP or DEFER |
| Search box with an unmeasured need (E4) | complexity; a missing measurement alone does not qualify |

- Caller check: `loom-design/skills/capture-intent/SKILL.md` lines 187 to 198
  names complexity mode and carries only the verdict and the smaller alternative.
  S runs only the named mode, and C:130-131 gives a conclusion-only caller both,
  plus any trade-off. Applied to "add a 9-step checklist, a field and a reviewer"
  (C4): RESHAPE; alternative: reword the existing rule. The caller's tests passed.
- Evidence: S:13-17, C:130-131.

## 7. 使用者要求兩個都看，或做不做取決於還沒證實的理由時，先篩選理由，再看複雜度，最後給一份合併的結論；理由不成立時，可以直接得到「不要做」。
- How I tried it: applied the skill to D5 (both views asked) and C3 (unproven
  reason), and checked the raw current-version runs of the same cases.
- What came back: proposal, then complexity, one combined REJECT with a smaller
  alternative, in my application and in both raw runs of each case.
- Boundary: runs r2-g and r3-g reported that "unproven reason" and "missing
  measurement" are hard to tell apart; both runs still chose the same modes.
- Evidence: S:15, S:19-23; raw records r1-g, r1-h, r2-g, r2-h.

## 8. 除了第 2、4、6、7 條改變的部分，修改前的每一條規則都能指出修改後在哪裡，或由哪一條留下的規則承接。
- How I tried it: walked the base S and C sentence by sentence against the
  current text, then compared the result with the implementer's map.

| Base rule group | Current place |
|---|---|
| Mode named first; semantic change boundary; no averaging | S:9, 25-27 |
| Three or more: proposal, then complexity per survivor | S:15, 19-23 |
| When neither mode fires; judges text only | S:29-36 |
| Shared discipline, four rules | S:40-49 |
| Smallest result, not smallest diff; deletion bias | C:3-4 |
| Four handoffs | C:10-18 |
| Lines, functions, files; generated code; needed adapters, tests, configuration | C:22, 27-29 |
| No toy alternative, no one-sided test count | C:29-30 |
| Q1: start fresh, delete or decline, equivalence, no disguised scope cut, concrete | C:34-47 |
| When each mindset fits | C:52-64 |
| Q3: obsolete parts, real deletions, consumers, migration paths | C:68-79 |
| Moved code is not deleted code | C:75-76 |
| Q2: growth default, exchange exposed, what may justify growth, greenfield | C:83-94 |
| Rationalization list | C:98-104 |
| Four verdicts; whole gate, not the count alone | C:108-118 |
| Response shape, table, verified against candidate deletions, proportionate | C:122-131 |
| Canonical mindset copies; fifth mindset | `NOTICE` lines on the SSOT policy |

- Cancelled by the intent: mandatory full mindset read, naming it and its place
  in the response (line 4); prose with two or more claims goes to proposal (line 6).
- Dropped words that only explained a rule: why generated code is counted apart;
  "to make the answer more comfortable"; "a user-invoked gate".
- Added, not in the base: for a mixed change the code part decides whether the
  total grows (C:24-25).
- No dropped qualifier or widened condition found.

## Constraints
- `git diff --numstat 2fab64041 d4f5043db` for the skill folder and
  `loom-workflow/tests`: +279, -333, net -54 lines. For S, `references/` and the
  tests alone: +239, -277, net -38. At 96d843c65 these were -90 and -74; the fix
  added test lines. The constraint still holds.
- `proposal.md` and the four mindset files: no diff.
- Test files changed: `test_mode_modules.py`, `test_critique_compaction.py`,
  `test_release_metadata.py`. No `test_adversarial_*` file changed.
  `test_critique_compaction.py` has a `# concern:` line; plan risk 11 records its
  edit as the exception the user decided. The old baseline file is unchanged.

## Findings
- important, line 5: the count holds against one base run and not the other; E4
  is looser than the base and unstable. Closing it needs the user's acceptance,
  or a further fix and comparison.
- nit, `dogfood-comparison.md`: at 96d843c65 it said "cases no fix had been tuned
  on", no longer true for v3. Corrected in e97c8a1a6.
- nit, `capture-intent` lines 192 and 193: "its mindset or its
  question-by-question shape" describes the old response; harmless.

## Re-run on 2026-12-23, at d4f5043db
Fix range 96d843c65..d4f5043db: the critique test, the English and Japanese
READMEs, the CHANGELOG entry, `last_reviewed` in `test-prompts.json`, and records
under `docs/loom/`. `git diff --stat 96d843c65 d4f5043db` over S, `references/` and
`loom-design/skills` is empty.

- Setup: re-tested. New clean clone; the plugin installed from it into an empty
  configuration directory, version 5.43.0, enabled; `diff -r` found the installed
  critique folder identical to the clone's.
- Targeted tests: the same command as above gave `53 passed in 4.95s`.
- Package suite: run by the main agent at d4f5043db, passed in 245 s.
- 1: carried over — S, C and the mindset files are unchanged, so the counts are too.
- 2: carried over — C is unchanged.
- 3: carried over — C is unchanged; the CHANGELOG now also states the mixed-change rule.
- 4: carried over — C and the four mindset files are unchanged.
- 5: carried over — the skill text, the cases and the verdict table are unchanged;
  the record's only edit is its wording about set 3. Result stays partly. The user
  was asked about C1 and E4 and answered "A" on 2026-12-23: accept the difference
  and continue to merge.
- 6: re-tested — applied S to all six requests of section 6 again, with the same
  modes; the English, Japanese and Traditional Chinese READMEs state the same
  default and named-mode rule. The caller's text is unchanged and its tests passed.
- 7: re-tested — D5 (both views) and C3 (unproven reason) again select proposal,
  then complexity, and end in one combined REJECT. The English and Japanese
  READMEs and the CHANGELOG now say each survivor gets its own combined
  conclusion, which matches S:19-23 and the Traditional Chinese README.
- 8: re-tested — searched the final text for 89 phrases that carry the base rules
  (22 in S, 65 in C, 2 in `NOTICE`): all present. `proposal.md` has no diff
  from the base. `test_key_rules_and_missing_rule` now also changes or removes
  rules in `proposal.md`, 18 changes in all, and each one makes the check fail.
- Review finding "nothing protected `proposal.md`'s rules in tests": fixed in
  d4f5043db; none was dismissed.
- nit, new: `dogfood-comparison.md` now says the agent that wrote the text "was
  never shown any case". C3, D1 and D5 are close to scenarios in the skill's
  `test-prompts.json`, which that agent edited together with their expected
  results. Their verdicts match base run 1. Without these three, base run 1
  against current still differs in 2 cases, and the base rerun in 1 (D3), so line
  5 would not hold. This supports partly.
