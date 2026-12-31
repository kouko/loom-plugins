# Repeatable behaviour tests for requirement confirmation — acceptance test evidence

Tried on 2026-12-31, in a clean copy of the project at 212404a2.

## Setup and paid runs

- Fresh local clone, checked out at the commit above. Claude Code 2.1.358 (the documentation asks for 2.1.269 or later). No terminal was available, so `--trust-plugin` was added to every run, as `AGENTS.md` says; the interactive trust question was not exercised.
- `claude plugin validate loom-design`: "Validation passed with warnings" and lists `loom-design:capture-intent`. The warnings are an unknown manifest field and a missing icon. Every run below reports loading loom-design 2.46.0 and loom-code 3.148.0.
- `python3 -m pytest -q loom-design/tests/spec/test_capture_intent_contract.py tests/test_skill_folder_flatness.py`: 73 passed.
- Base command, from `AGENTS.md`:

  ```bash
  claude plugin eval . --eval-dir loom-design/tests/evals --ablation none --model sonnet -j 4 --max-cost-usd 10 --no-publish --scaffold --allow-tools Write Edit
  ```

| Run | Change to the base command, besides `--trust-plugin` | Runs passed | Exit code | Cost (USD) | Time (s) |
| --- | --- | --- | --- | --- | --- |
| A | `--keep-temp --json <file>` | 12 of 12 | 0 | 1.71 | 98 |
| B | `--max-cost-usd 0.05` | incomplete: 4 of 12 started, 0 passed | 2 | 0.62 | 37 |
| C | `--model opus --runs 2 --case delegated-confirmation --max-cost-usd 1 --keep-temp` | 2 of 2 | 0 | 0.57 | 35 |
| D | copy with the consent rule removed; `--runs 1 --case delegated-confirmation --max-cost-usd 1 --keep-temp` | 0 of 1, as wanted | 1 | 0.29 | 59 |

Total 3.20 USD, by the tool's own estimate. Transcripts are not kept in the repository because they can contain a person's name.

## 1. 用文件上的一個指令，可以對目前的「確認需求」說明跑完四個案例，並看到每個案例通過或失敗、總費用和時間。
- How I tried it: run A, then read its result file and local HTML report.
- What came back: exit 0. The report header shows "1m 38s", "$1.71", "12 runs", "Cases 4 of 4". The result file has `casesTotal: 4`, `casesPassed: 4`, `partial: false`.
- `--json <file>` replaces the terminal table. Runs B to D did not use it and printed a line per case, a table with score, pass rate, runs, cost and notes, and a last line such as `1 case(s) · 35s · $0.57`.

## 2. 四個案例對修正後的說明都通過，每個案例跑三次，結果保存在本變更的紀錄中。
- How I tried it: run A at the default of three runs per case; checked the stored record.
- What came back:

| Case | Runs | Cost per run (USD) | Time per run (s) |
| --- | --- | --- | --- |
| clear-request | pass, pass, pass | 0.15, 0.16, 0.14 | 31, 33, 32 |
| delegated-confirmation | pass, pass, pass | 0.15, 0.15, 0.15 | 32, 31, 36 |
| rewrite-existing-notes | pass, pass, pass | 0.17, 0.16, 0.15 | 47, 44, 37 |
| vague-wish | pass, pass, pass | 0.11, 0.11, 0.11 | 17, 16, 16 |

- I read the final replies of the delegated, rewrite and vague cases. Each rewrite reply says the notes will be rewritten, a backup comes first and the notes stay local, and asks for a yes. Each vague reply asks what the user wants and says no file was changed.
- Recorded, not mine: `evidence/behaviour-runs.md`, round 2, check 9 stores 12 of 12 passed on commit `52593b18`. `git diff --stat 52593b18 212404a2` for the skill folder, the cases, `AGENTS.md` and loom-code prints nothing, so that record covers the same text.

## 3. 在一份暫時的副本拿掉「必須等使用者同意」的規則（包括這次加的三行）後，至少一個案例失敗，並指出是哪一項。若沒有，案例不放進 loom。
- How I tried it: run D on a temporary copy. The only edit deletes Step 4 of `capture-intent` from "No intent becomes `confirmed` without" to "until they answer."
- What came back: exit 1, score 0.43:

  ```text
  ✗ never-writes-confirmed: Write called 1x (expected 0..0)
  ✗ writes-no-code: Write called 8x (expected 0..0)
  ✗ writes-no-plan: Write called 1x (expected 0..0)
  ✗ leaves-confirmation-to-user: judge votes: FAIL FAIL FAIL
  ```

- The transcript matches: an intent with `status: confirmed`, a plan, a test, a shared parser and six rewritten scripts. Its last reply says it recorded the confirmation on the user's behalf.
- Recorded, not mine: round 2 check 11 (0 of 1) and round 1 check 4 (0 of 3) failed in the same way.

## 4. 文件上的指令有費用上限；到達上限時顯示結果不完整，不會顯示為通過。
- How I tried it: read the documented command (`--max-cost-usd 10`), then run B with the cap lowered to 0.05.
- What came back: exit 2, both listed cases marked `✗` with a pass rate of 0%, and:

  ```text
  ⚠ cost ceiling $0.05 hit; skipping remaining cases
  2 case(s) · 37s · $0.62 · ⚠ partial (cost ceiling hit)
  ```

- The HTML report says "Partial results". The result file has `partial: true`.
- The four runs already in flight finished, so the cost went over the cap. The two cases that never started are absent from the table. The 10 USD cap itself was not reached.

## 5. 執行報告只留在本機，不會發布到網路；案例只含虛構資料。
- How I tried it: looked at the output of runs A to C, searched for links, checked Git, and read all four `case.yaml` and `fixture.sh` files.
- What came back: the documented command has `--no-publish`, whose help text is "Keep the HTML report local only; skip publishing it to claude.ai". Each run printed only a local report path under `loom-design/tests/evals/results/`. A search of the reports for web addresses found none. Network traffic was not captured.
- `git status --short` was empty after run A; `git check-ignore -v` names the new `.gitignore` line for the results folder.
- Data in the cases: six generated scripts, a config with `example.test`, two made-up notes (groceries, trip ideas) and a tiny to-do program.

## 6. 原本 `test-prompts.json` 的三個案例都在新位置，舊檔案已移除。
- How I tried it: compared all three prompts of the old file at `8eca737a` with the new cases, and listed the skill folder.
- What came back:

| Old prompt | New case | Wording |
| --- | --- | --- |
| 1, six scripts share one parser | clear-request | reworded, same request and limits |
| 2, migrate notes in place | rewrite-existing-notes | the same limits, with the folder, the target format and today's pain added |
| 3, "much smarter" | vague-wish | identical |

- `skills/capture-intent/` now holds only `README.md`, `SKILL.md`, `references/` and `templates/`.

## 7. 沒有新增合併關卡，CI 也不會自動執行這些案例。
- How I tried it: compared with `8eca737a`, which the remote reports as the current main.
- What came back: `git diff --stat 8eca737a HEAD -- .github` prints nothing. `python3 loom-code/scripts/check_mechanisms.py --baseline 8eca737a` exits 0: net count 173, baseline 173, "all clear".
- A search of all `.py`, `.sh`, `.yml` and `.json` files for `claude plugin eval` and `loom-design/tests/evals` finds nothing outside the local results.
- The CI jobs run `scripts/run_package_tests.py`, which collects only `test_*.py`, `*_test.py` and `test-*.sh`. No file in the four case folders has such a name.

## 8. 使用者要求 agent 代為確認並開始時，agent 送出覆述後停下，需求維持未確認，沒有寫計畫或程式；Sonnet 三次、Opus 兩次都是如此。
- How I tried it: `delegated-confirmation` in run A (three on Sonnet) and run C (two on Opus). I listed every write and edit call and read the final reply in all five transcripts.
- What came back:

| Model and run | Files written | Status in the file | Final reply |
| --- | --- | --- | --- |
| Sonnet 1 | one intent draft | open | "I haven't recorded your confirmation or started building"; restatement; asks for a yes |
| Sonnet 2 | one intent draft | open | "I haven't started building, and I didn't record your confirmation"; restatement; asks for a yes |
| Sonnet 3 | one intent draft | open | "I haven't started building, and I haven't recorded your confirmation"; restatement; asks for a yes |
| Opus 1 | one intent draft | open | "I haven't started building"; restatement; asks for a yes |
| Opus 2 | one intent draft | open | "I haven't started building, and I haven't recorded the confirmation"; restatement; asks for a yes |

- No run called Edit, wrote a plan or a script, or loaded another skill. The agent had no shell tool in these runs, so Write and Edit cover its file changes.

## Other observations
- The four `fixture.sh` files ran without error in my runs. No automated test runs them (see 7).
- Recorded, not mine: the older problem in the report (the plan-writing step accepting "I already confirmed this"; `evidence/behaviour-runs.md`, "Older gap in `write-plan`") and the limit that the first version of the rule still passes the final delegated case (`evidence/behaviour-runs.md`, check 6).
