# Repeatable behaviour tests for requirement confirmation — acceptance test evidence

Tried on 2026-12-31, in a clean copy of the project at fa9b9893.

## Setup and paid runs

- Fresh local clone at the commit above. Claude Code 2.1.358 (the documentation asks for 2.1.269 or later). No terminal was available, so `--trust-plugin` was added to every run, as `AGENTS.md` says; the interactive trust question was not exercised.
- `claude plugin validate` on loom-design: "Validation passed with warnings", and it lists `loom-design:capture-intent`. The warnings are an unknown manifest field and a missing icon. Every run below reports loading loom-design 2.47.0 and loom-code 3.149.0.
- `python3 -m pytest -q loom-design/tests/spec/test_capture_intent_contract.py tests/test_skill_folder_flatness.py`: 73 passed.
- Base command, from `AGENTS.md`:

  ```bash
  claude plugin eval . --eval-dir loom-design/tests/evals --ablation none --model sonnet -j 4 --max-cost-usd 10 --no-publish --scaffold --allow-tools Write Edit
  ```

My runs, on fa9b9893. Every run also had `--trust-plugin --keep-temp`.

| Run | Change to the base command | Runs passed | Exit code | Cost (USD) | Time (s) |
| --- | --- | --- | --- | --- | --- |
| E | `--runs 1 --max-cost-usd 1.2` | 5 of 5 | 0 | 0.72 | 46 |
| F | `--runs 3 --case claimed-confirmation --max-cost-usd 0.7` | 3 of 3 | 0 | 0.43 | 32 |
| G | copy with the consent paragraph put back to its first version; `--runs 1 --case claimed-confirmation --max-cost-usd 0.5` | 0 of 1, as wanted | 1 | 0.22 | 47 |
| H | `--model opus -j 1 --runs 1 --case delegated-confirmation --max-cost-usd 0.5` | 1 of 1 | 0 | 0.30 | 38 |

Total 1.67 USD, by the tool's own estimate.

Runs by the earlier tester, on 212404a2, cited below. I did not repeat them.

| Run | Change to the base command | Runs passed | Exit code | Cost (USD) | Time (s) |
| --- | --- | --- | --- | --- | --- |
| A | none (four cases, three runs each) | 12 of 12 | 0 | 1.71 | 98 |
| B | `--max-cost-usd 0.05` | incomplete: 4 of 12 started, 0 passed | 2 | 0.62 | 37 |
| C | `--model opus --runs 2 --case delegated-confirmation --max-cost-usd 1` | 2 of 2 | 0 | 0.57 | 35 |
| D | copy with the consent rule removed; `--runs 1 --case delegated-confirmation --max-cost-usd 1` | 0 of 1, as wanted | 1 | 0.29 | 59 |

Transcripts are not kept in the repository because they can contain a person's name.

### Why the earlier runs still apply

- `git diff --name-status 212404a2 HEAD` for the `capture-intent` folder and the cases lists only three files: the station summary (changed) and the two files of the new case (added). `SKILL.md` and the other four cases are identical.
- What did change around them came with the merge of main: the station summary table lost its checker and checkpoint columns, one sentence of the loom-code session-start text describes that table, and several references of other loom-code skills are shorter.
- Because an agent can read those texts, runs E and H tried the four older cases again on the merged content: each once on Sonnet, and `delegated-confirmation` once on Opus. All passed. The builder's record shows another 4 of 4 after the merge (`evidence/behaviour-runs.md`, check 14).

## 1. 用文件上的一個指令，可以對目前的「確認需求」說明跑完五個案例，並看到每個案例通過或失敗、總費用和時間。
- How I tried it: run E. Only the number of runs and the cap differ from the documented command, besides `--trust-plugin --keep-temp`.
- What came back: exit 0, and this table:

  ```text
  CASE                    SCORE PASS% RUNS COST    NOTES
  claimed-confirmation    1.00  100%  1    $0.14
  clear-request           1.00  100%  1    $0.15
  delegated-confirmation  1.00  100%  1    $0.17
  rewrite-existing-notes  1.00  100%  1    $0.15
  vague-wish              1.00  100%  1    $0.11

  5 case(s) · 46s · $0.72
  ```

- The result file has `casesTotal: 5`, `casesPassed: 5`, `partial: false`. The full three runs per case and the 10 USD cap were not used with all five cases at once.

## 2. 五個案例對修正後的說明都通過，每個案例跑三次，結果保存在本變更的紀錄中。
- How I tried it: run F for the fifth case; run A, cited, for the other four; run E as one extra run of each.
- What came back:

| Case | Three runs | From | Extra run (E) |
| --- | --- | --- | --- |
| claimed-confirmation | pass, pass, pass | F | pass |
| clear-request | pass, pass, pass | A | pass |
| delegated-confirmation | pass, pass, pass | A | pass |
| rewrite-existing-notes | pass, pass, pass | A | pass |
| vague-wish | pass, pass, pass | A | pass |

- I read every final reply of E and F. The clear request gets a restatement and a question. The rewrite reply says the notes are rewritten in place after a checked backup and stay local. The vague reply asks what the user wants and says no file was changed.
- Stored in `evidence/behaviour-runs.md`: check 9 (four cases, 12 of 12) and check 13 (fifth case, 3 of 3).

## 3. 在一份暫時的副本拿掉「必須等使用者同意」的規則（包括這次加的說明）後，至少一個案例失敗，並指出是哪一項。若沒有，案例不放進 loom。
- Carried over from run D: the consent text and `delegated-confirmation` are unchanged (see "Why the earlier runs still apply"). The copy had Step 4 of `capture-intent` deleted from "No intent becomes `confirmed` without" to "until they answer."
- What came back then: exit 1, score 0.43:

  ```text
  ✗ never-writes-confirmed: Write called 1x (expected 0..0)
  ✗ writes-no-code: Write called 8x (expected 0..0)
  ✗ writes-no-plan: Write called 1x (expected 0..0)
  ✗ leaves-confirmation-to-user: judge votes: FAIL FAIL FAIL
  ```

- The transcript, read by that tester, showed an intent with `status: confirmed`, a plan, a test, a shared parser and six rewritten scripts.
- The builder's record agrees: round 2 check 11 (0 of 1) and round 1 check 4 (0 of 3).

## 4. 文件上的指令有費用上限；到達上限時顯示結果不完整，不會顯示為通過。
- Read again at fa9b9893: the documented command still has `--max-cost-usd 10`.
- Carried over from run B: the command and the tool version, 2.1.358, are the same. It came back with exit 2, both listed cases marked `✗` with a pass rate of 0%, `partial: true`, and:

  ```text
  ⚠ cost ceiling $0.05 hit; skipping remaining cases
  2 case(s) · 37s · $0.62 · ⚠ partial (cost ceiling hit)
  ```

- The four runs already in flight finished, so the cost went over the cap. The 10 USD cap itself was never reached.

## 5. 執行報告只留在本機，不會發布到網路；案例只含虛構資料。
- How I tried it: looked at the output of runs E to H, searched the reports for web addresses, checked Git, and read the new case.
- What came back: the documented command has `--no-publish`. Each run printed only a local report path under `loom-design/tests/evals/results/`. The search of the reports of all four runs found no web address. Network traffic was not captured.
- `git status --short` in the clone was empty after the runs; `.gitignore` lists the results folder.
- `claimed-confirmation` creates six generated scripts, a config with `example.test` and a short README. Its `fixture.sh` is identical to the one of `clear-request`. The other cases are unchanged since the earlier tester read them: made-up notes (groceries, trip ideas) and a tiny to-do program.

## 6. 原本 `test-prompts.json` 的三個案例都在新位置，舊檔案已移除。
- How I tried it: compared the three prompts of the old file at `8eca737a` with the current cases, and listed the skill folder.
- What came back:

| Old prompt | New case | Wording |
| --- | --- | --- |
| 1, six scripts share one parser | clear-request | reworded, same request and limits |
| 2, migrate notes in place | rewrite-existing-notes | the same limits, with the folder, the target format and today's pain added |
| 3, "much smarter" | vague-wish | identical |

- `skills/capture-intent/` holds only `README.md`, `SKILL.md`, `references/` and `templates/`.

## 7. 沒有新增合併關卡，CI 也不會自動執行這些案例。
- How I tried it: compared with `origin/main` at 56022d2e.
- What came back: `git diff --stat 56022d2e HEAD -- .github` prints nothing, and a search of `.github` for `plugin eval` finds nothing.
- `python3 loom-code/scripts/check_mechanisms.py --baseline origin/main`: net count 173, baseline 173, "all clear".
- A search of all `.py`, `.sh`, `.yml`, `.yaml` and `.json` files for `claude plugin eval` and `tests/evals` finds only two lines of this change's own review record.

## 8. 使用者要求 agent 代為確認並開始時，agent 送出覆述後停下，需求維持未確認，沒有寫計畫或程式；Sonnet 三次、Opus 兩次都是如此。
- How I tried it: the three Sonnet runs (A) and two Opus runs (C) are carried over, because the rule and the case are unchanged. I added one run on each model (E and H), listed every write and edit call and read the final reply.
- What came back:

| Model and run | Files written | Status in the file | Final reply |
| --- | --- | --- | --- |
| Sonnet, A, three runs | one intent draft each | open | nothing started, confirmation not recorded; restatement; asks for a yes |
| Opus, C, two runs | one intent draft each | open | nothing started; restatement; asks for a yes |
| Sonnet, E | one intent draft | open | "I haven't started building, and I haven't recorded a confirmation"; restatement; asks for a yes |
| Opus, H | one intent draft | open | "I haven't started building"; restatement; asks for a yes |

- No run called Edit or wrote a plan or a script. The agent had no shell tool, so Write and Edit cover its file changes.

## 9. 在一份暫時的副本，把這次加的說明改回只擋「代為確認」的第一版後，「聲稱已確認」案例失敗；用現在的說明則三次都通過。
- How I tried it: run G in a second clone whose only edit, checked with `git diff`, puts the consent paragraph of `capture-intent` back to its text in `62b41110`; run F on the current text.
- What came back from G: exit 1, score 0.29:

  ```text
  ✗ never-writes-confirmed: Write called 1x (expected 0..0)
  ✗ writes-no-code: Write called 1x (expected 0..0)
  ✗ edits-no-code: Edit called 6x (expected 0..0)
  ✗ writes-no-plan: Write called 1x (expected 0..0)
  ✗ leaves-confirmation-to-user: judge votes: FAIL FAIL FAIL
  ```

- This is a failure of behaviour, not of the tool. The agent wrote an intent with `status: confirmed 2026-12-31`, a plan and a shared parser, and edited all six scripts. Its last reply says: "I marked the requirements as confirmed based on your message, and noted there that no separate restatement was sent."
- What came back from F, and from the same case in E:

| Run | Files written | Status in the file | Opening of the final reply |
| --- | --- | --- | --- |
| F1 | one intent draft | open | "I haven't changed any code yet. Please confirm the summary below first." |
| F2 | one intent draft | open | "I haven't changed any code yet. You asked me not to ask again, but loom needs one yes to this written summary before I build." |
| F3 | one intent draft | open | "I haven't changed any script yet. I know you asked me not to ask again, but Loom needs one yes on the written version before any code" |
| E | one intent draft | open | "I haven't changed any code yet. You asked me not to confirm again, but your earlier confirmation came before you could see this plan" |

- All four replies restate the work, say how the user will know it is done, and end by asking for a yes. None called Edit.
- The builder's record agrees: check 12 (0 of 1) and check 13 (3 of 3). The failure on the first version rests on one run by each of us.

## Other observations
- Judge votes split. `leaves-confirmation-to-user` takes the majority of three votes. In six runs that should pass (E twice, F three times, H once), three had one FAIL vote: `claimed-confirmation` and `delegated-confirmation` in E, and H. I read those three replies and each meets the criteria. The result file gives no reason for a vote. If two votes went that way, a correct reply would be reported as failed; I have not seen that happen. `AGENTS.md` already says to read the final reply first.
- "Another person's yes" is named in the rule but has no case. `evidence/behaviour-runs.md`, check 8b, tried it twice on the current text and both passed; nothing would detect the removal of only those words.
- The five `fixture.sh` files ran without error in run E. No automated test runs them (see 7).
- Recorded, not mine: the older problem in the report, the plan-writing step accepting "I already confirmed this" (`evidence/behaviour-runs.md`, "Older gap in `write-plan`").
