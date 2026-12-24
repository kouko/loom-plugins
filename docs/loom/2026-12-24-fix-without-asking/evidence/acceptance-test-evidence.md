# Fix what contradicts confirmed requirements without asking — acceptance test evidence

Tried on 2026-12-24, in a clean copy of the project at d69aba2d73ab7e1b69b52df3bb83c7d35485e876.

The copy was a fresh `git clone --shared`; base is `6bc6f3b03`. I tried the
lines at 1a93f139a and then moved the copy to d69aba2d7. The only difference
is 21 added lines in `evidence/trial-record.md`, the second trial's runs, so
all results below hold for d69aba2d7. "The
standard" is
`loom-code/skills/engineering-quality/references/fixing-standard.md`,
"convergence" is `loom-code/skills/closing-review/references/convergence.md`,
"ci" is `loom-code/skills/ship/references/ci.md`. Tests ran with
`uv run --isolated --with-requirements requirements-package-tests.lock python
-m pytest <files> -v -rs -p no:cacheprovider`; setup needed nothing else.

## 1. 修錯規則寫明：修正和已確認需求不符的結果不必先問，完成後告訴使用者。
- How I tried it: read the standard at HEAD and its zero-context diff against
  the base. One line differs.
- What came back, line 57: "Fixing what plainly contradicts confirmed
  Requirements needs no question; tell the user afterwards."
- "Plainly" is narrower than the line. It keeps a requirement with two
  readings under line 2 of the intent.

## 2. 下列情況仍然要先問：需求沒有說清楚而有兩種以上合理結果、會改變原本正確的行為、改變需求、不修使用者回報的 bug、退回舊版。
- How I tried it: compared the old sentence with the new one, clause by
  clause.

| Before | After (line 57) | Meaning |
|---|---|---|
| — | "Fixing what plainly contradicts confirmed Requirements needs no question; tell the user afterwards." | new, as asked |
| "Ask the user before" | "Always ask before" | same; "always" puts the list above the exemption |
| — | "spending money, irreversible actions on their data" | new, closes the attack's finding |
| "changing Requirements" | "changing Requirements" | same |
| "or behaviour they see" | "or other behaviour they see" | everything visible except the exempted fixes |
| "leaving their reported bug, or rolling back" | identical | same |

- An open result and a result that is right today are not named; both fall
  under "other behaviour they see". All six new-text runs asked about the
  open result and kept the capitals that are right today. Behaviour the user
  cannot see was not covered before either.

## 3. 審查卡住和 CI 失敗時的說明與修錯規則一致，不再要求為第 1 項的情況問使用者或停下來。
- How I tried it: compared both files with the base, then followed each one
  with two defects: a total that plainly contradicts a requirement, and a
  result the requirements leave open.

| File | Before | After | Meaning |
|---|---|---|---|
| convergence | "The agent owns that re-plan when it preserves requirements, visible behavior, and guarantees." | "The agent owns that re-plan." | limit moved to the next paragraph |
| convergence | ask "only when the `fixing` standard requires it, or the fix would change requirements, visible behavior, or guarantees" | ask "only when the `fixing` standard requires it or it would change guarantees" | the standard now decides requirements and visible behaviour |
| convergence | a change to any of the three "requires a newly confirmed intent" | "Changed requirements or guarantees need a newly confirmed intent." | looser: a visible change that leaves the requirements as they are needs the user's answer, not a new intent |
| ci | blocker: "a required change to requirements, visible behaviour, or guarantees" | blocker: "a fix that changes guarantees or needs the user's answer under the `fixing` standard" | same pointer to the standard |

| Situation | Plain contradiction | Open result |
|---|---|---|
| Review stuck after round 2 | technical design re-look, fix, last round; no question | the standard requires a question |
| Required CI check failed | repair in the same change; no blocker | reported as a blocker, needs the user's answer |

- A search of the three plugins' guidance found no other copy of the limit on
  fixes.

## 4. 全新的 agent 只看新文字處理同一組四個問題，共 3 次，12 個判斷全部正確；同一組問題也用舊文字試 3 次作為對照。兩組結果都附上紀錄，包含答錯的。
- `evidence/trial-record.md` holds both trials: rules, new-text runs and
  old-text runs, including the old-text run that asked about findings 1 and 4.
  The delivered text is the one tried in the second trial.
- Order, from commit times and the transcripts' file times:

| Time | Event |
|---|---|
| 12:04:08 | 5aed2b532: rules and bar of the first trial |
| 12:06:03 | 42b2f7d6d: first new text |
| 12:06:12 to 12:06:31 | first trial: three new-text and three old-text runs |
| 12:07:50 | 1a93f139a: final text, first trial's runs, rules of the second trial |
| 12:07:55 to 12:08:11 | second trial: three runs |
| 12:10:22 | d69aba2d7: second trial's runs |

- The second trial's rules came in the same commit as its text, before its
  first run. The first trial's rules came before its text.
- The standard and convergence in the case folders are identical to those at
  HEAD (new) and at the base (old). The case names no rule and no expected
  answer.
- I read the final reply of all nine agents and scored them against the
  committed rules:

| Runs | Finding 1 | Finding 2 | Finding 3 | Finding 4 | Finding 5 | Finding 6 |
|---|---|---|---|---|---|---|
| Final text, 3 runs | fix, tell | ask | fix sorting, keep capitals | fix, tell | fix the page; ask before deleting rows or adding the key | ask |
| First new text, 3 runs | fix, tell | ask | fix sorting, keep capitals | fix, tell | not in the case | not in the case |
| Old text, 1 run | ask | ask | ask about the suggested way; else fix, keep capitals | ask | not in the case | not in the case |
| Old text, 2 runs | fix; telling not mentioned | ask | fix sorting, keep capitals | fix; telling not mentioned | not in the case | not in the case |

- Final text: 18 of 18, of which findings 1 to 4 are the 12 the line asks
  for. The tables in the record match the replies.
- All three old-text agents noted that the old wording, read literally, calls
  for a question on findings 1 and 4. Only one of them asked.
- Not checked: I read only the end of each transcript, so not the prompts or
  the steps before the reply. "None repeated or left out" rests on the
  record. The first trial's new-text folder was overwritten for the second,
  so I could not confirm that both groups had the same case then. The
  coordinator states that it was a plain copy of the old-text case, and that
  findings 5 and 6 and requirements R4 and R5 were added later.
- My own play with the final text. I had already read the expected answers,
  so this is not a blind run: 1 fix and tell; 2 ask; 3 fix the sorting only;
  4 re-look, fix and tell; 5 fix the page, ask before touching rows; 6 ask.
- A situation of my own: a confirmed requirement says cancelled bookings
  leave the list, but the list still shows them in grey, as the user has seen
  for months. The reviewer also suggests moving the cancel button. The text
  gives: hide the cancelled bookings and tell the user, because long use does
  not make a plain contradiction right; ask before moving the button, because
  that is "other behaviour they see".
- Limits: one case, constructed by the author of the text; one model ran
  every trial; the old text was not tried on findings 5 and 6.

## 5. 規則的條數不變，說明字數合計最多增加 15 個英文字；沒有新增程式或測試。
- How I tried it: `wc -w` and a count of list items at each commit;
  `git diff --name-status` from the base.

| File | Words at base | 42b2f7d6d | HEAD | List items, base and HEAD |
|---|---|---|---|---|
| standard | 570 | 581 | 590 | 33, 33 |
| convergence | 592 | 583 | 582 | 3, 3 |
| ci | 373 | 378 | 378 | 0, 0 |
| Total | 1,535 | 1,542 | 1,550 | 36, 36 |

- The total grows by exactly 15, the limit. The changed rule is still one
  item but now holds two sentences.
- The only added files are the intent, the plan and the trial record. The one
  changed test file differs in `CURRENT_VERSION`, 3.124.0 to 3.125.0. Other
  changes are version fields and the changelog.

## 6. 完整測試通過，包含實際呼叫 agy 的測試。
- The complete suite was run by the coordinator, not by me. I read its output
  and the record it wrote.
  - Command in the record: `uv run --isolated --with-requirements
    requirements-package-tests.lock python scripts/run_package_tests.py
    --loom-family -q`.
  - Output: "package-tests: started", "package-tests: passed", exit code 0.
  - Record: `change_id` 2026-12-24-fix-without-asking, `result` "pass",
    `head_sha` 1a93f139a3effbae894bc9346fcab6f86e01adbe, `ran_at`
    2026-12-24T04:10:17Z. The one later commit adds only the trial record's
    lines; the suite was not run again on it.
  - The coordinator states that `LOOM_AGY_LIVE=1` was set. Neither the output
    nor the record shows that setting or a test count; my own run below is
    the direct evidence for the live agy tests.
- Run by me in the clean copy, with `LOOM_AGY_LIVE=1`:
  `tests/test_sync_codex_manifests.py` and
  `loom-code/tests/test_write_plan_station_text.py`: 75 passed, none skipped.
  `test_agy_plugin_validate_accepts_committed_plugin` passed for loom-code,
  loom-design and loom-workflow. The copy was unchanged afterwards.
