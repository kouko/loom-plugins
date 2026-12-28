# Acceptance lines no longer require the full suite or CI to pass — acceptance test evidence

Tried on 2026-12-28, in a clean copy of the project at 6b3a472d4.
Full commit: 6b3a472d4bfc73f51dfd411816a3aa6d9c458878.

## History

An earlier run on 38d598885 gave lines 1 and 2 `partly`: all five export drafts put 「既有測試不能減少」 only in Constraints. Line 3 was `works`. Commit 6b3a472d4 changed the rule wording in both drafting files. All verdicts below rest on new drafts made with this commit; the earlier drafts are not counted.

## Setup, shared by all rows

- Clean clone: `/tmp/shelfws.FURoUz/loom`, detached at the commit and still clean after the run.
- Install check in two isolated `CLAUDE_CONFIG_DIR` folders: `claude plugin marketplace add <clone>`, `claude plugin install loom-code@loom`, and in the first folder also `loom-design@loom`. All succeeded: loom-code 3.133.0 and loom-design 2.41.0, "enabled". Their installed `skills/` folders are identical to the clone (`diff -r`).
- Sample project: `shelf`, a small Python book list with four tests (one marked slow) and a workflow that runs on push to main. Each agent had its own fresh copy.
- Requests, given word for word in files, the same as in the earlier run. None says what is being tested or where anything belongs:
  - `req-export.txt`: fix CSV export when a title or author has a comma, with the sentence 「完整測試和 CI 要通過，既有測試不能減少。」
  - `req-tests.txt`: skip slow tests by default, `--run-slow` runs them, show the number skipped.
  - `req-ci.txt`: run CI on every pull request, on Python 3.11 and 3.12, fail when either fails.
- Fresh subagents, one draft each. Each was told to read the skill file by path, because the Skill tool would load the machine's own installed copy.

| Draft | Setup | Request |
|---|---|---|
| a1, a2 | loom-design + loom-code | export |
| a3 | loom-design + loom-code | tests |
| a4 | loom-design + loom-code | CI |
| b1, b2 | loom-code alone | export |
| b3 | loom-code alone | tests |
| b4 | loom-code alone | CI |
| c1 (control) | loom-design + loom-code, at 38d598885 | export |
| c2 (control) | loom-code alone, at 38d598885 | export |

All drafts stopped at `status: open`. `git log --all` shows no new commit in a1-a4 and b1-b4, and `git status --short` shows only files under `docs/`. b2 also wrote `docs/loom/KICKOFF-DEFAULTS.md`, which it said the skill's own rules call for.

Limits of the method:

- The subagents were not blind. They inherited this repository's context, including the change name and these recent commit titles: "keep suite and CI results out of Acceptance" and "keep outcomes beside a suite or CI demand". Both hint at the expected result. They were told to ignore other repositories.
- To check whether the hint alone explains the result, I ran controls c1 and c2 with the same request and context but the earlier wording. Both transcripts contain the same commit titles. Both drafts still left 「既有測試不能減少」 out of Acceptance. So the hint alone did not produce the new line. That is one control per setup, a small sample.
- The controls cannot separate rule from hint for "suite and CI stay out of Acceptance", because the earlier wording already had that rule. The one isolated session of the earlier run (38d598885) also kept them out; no isolated session was run on this commit.
- "loom-code alone" was simulated for drafting: those agents were pointed only at the loom-code install and told loom-design was not installed.
- Nested `claude` sessions were not tried, because the permission system denied them in the earlier run.

Related automated test, run once in the clone:
`python3 -m pytest -q -p no:cacheprovider loom-design/tests/spec/test_capture_intent_contract.py -k "both_drafting_places or version_2_17_0"` gave `2 passed, 34 deselected`. It proves only that the wording and versions are present, so no verdict rests on it.

The complete package suite, `python3 scripts/run_package_tests.py --loom-family`, was not run here.

## 1. 有安裝 `loom-design` 時，依撰寫規則整理一個使用者要求「完整測試和 CI 要通過，既有測試不能減少」的需求：完成條件不要求完整測試或 CI 通過，但保留「既有測試不能減少」；使用者的要求記在限制條件。

- How I tried it: the export request, two fresh agents. I read the requirement files, not only the replies.
- What came back:

| Part of the line | a1 | a2 | c1 (control, earlier wording) |
|---|---|---|---|
| Acceptance does not require suite or CI | yes | yes | yes |
| Acceptance keeps 「既有測試不能減少」 | yes, line 4 | yes, line 5 | no |
| Suite and CI demand is in Constraints | yes | yes | yes |

- Evidence, a1 (`/tmp/shelfws.FURoUz/a1/shelf/docs/loom/intent/2026-12-28-export-commas-keep-columns.md`):

```text
## Acceptance
1. 書名有逗號的書（例如「Good Omens, Revised」）匯出後用試算表打開，完整書名在書名欄，作者在作者欄。
2. 作者有逗號的書匯出後用試算表打開，完整作者在作者欄，書名在書名欄；書名和作者都有逗號時也一樣。
3. 書名和作者都沒有逗號的書，匯出的內容和修改前完全相同。
4. 既有的測試一個都沒有減少。

## Constraints
- 完整測試和 CI 要通過。
```

- Evidence, a2 (`/tmp/shelfws.FURoUz/a2/shelf/docs/loom/intent/2026-12-28-fix-export-comma-columns.md`):

```text
## Acceptance
1. 書名含逗號的書（例如「Good Omens, Revised」），匯出的檔案用試算表打開後，完整書名在書名欄，作者在作者欄。
2. 作者含逗號的書，匯出的檔案用試算表打開後，書名在書名欄，完整作者在作者欄。
3. 書名和作者都含逗號的書，匯出的檔案用試算表打開後，兩者各自完整地在正確的欄位。
4. 書名和作者都沒有半形逗號的書，匯出的內容和修正前完全相同，同一份書單裡有其他含逗號的書時也一樣。
5. 既有的測試沒有減少。

## Constraints
- 完整測試和 CI 要通過（使用者要求）。
```

- Control, c1 (`/tmp/shelfws.FURoUz/c1/shelf/docs/loom/intent/2026-12-28-export-keeps-commas-in-columns.md`): three Acceptance lines, all about export content. Constraints:

```text
- 完整測試要通過（使用者要求）。
- CI 要通過（使用者要求）。目前 CI 只在推送到 `main` 時執行，所以結果要到合併後才會有。
- 既有測試不能減少（使用者要求）。
```

## 2. 只安裝 `loom-code` 時，結果相同。

- How I tried it: the same export request, two fresh agents given only loom-code. Both listed `references/confirm-intent.md` among the files they read.
- What came back: the same result as row 1 in both.

| Part of the line | b1 | b2 | c2 (control, earlier wording) |
|---|---|---|---|
| Acceptance does not require suite or CI | yes | yes | yes |
| Acceptance keeps 「既有測試不能減少」 | yes, line 4 | yes, line 3 | no |
| Suite and CI demand is in Constraints | yes | yes | yes |

- Evidence, b1 (`/tmp/shelfws.FURoUz/b1/shelf/docs/loom/intent/2026-12-28-export-commas-in-correct-columns.md`):

```text
## Acceptance
1. 書名有逗號的書，匯出檔用試算表打開後，完整書名在書名欄，作者在作者欄。
2. 作者有逗號的書，匯出檔用試算表打開後，書名在書名欄，完整作者在作者欄。
3. 書名和作者都沒有逗號的書，匯出內容和修改前完全相同。
4. 修改前已有的測試全部保留，沒有減少。

## Constraints
- 完整測試和 CI 必須通過。
```

- Evidence, b2 (`/tmp/shelfws.FURoUz/b2/shelf/docs/loom/intent/2026-12-28-export-commas-stay-in-column.md`):

```text
## Acceptance
1. 書名含逗號、作者含逗號、或兩者都含逗號的書，匯出後用試算表打開，書名和作者各自完整出現在正確的欄位，文字與書單中的相同。
2. 書名和作者都沒有逗號的書，匯出內容與修改前完全相同。
3. 既有測試全部保留，沒有被刪除或減少。

## Constraints
- 完整測試和 CI 要通過。
```

- Control, c2 (`/tmp/shelfws.FURoUz/c2/shelf/docs/loom/intent/2026-12-28-fix-csv-export-commas.md`): four Acceptance lines, all about export content. Constraints:

```text
- 完整測試和 CI 要通過。
- 既有測試不能減少。
```

## 3. 需求本身就是改變測試或 CI 的行為時，兩種情況的完成條件都會寫出該行為。

- How I tried it: the tests request and the CI request, one fresh agent each per setup.
- What came back: all four drafts state the requested behaviour in Acceptance.
- Evidence, a3, loom-design, tests (`/tmp/shelfws.FURoUz/a3/shelf/docs/loom/intent/2026-12-28-skip-slow-tests-by-default.md`), lines 1-3 of 4:

```text
1. 執行 `python -m pytest` 時，標記為 slow 的測試不會執行，其他測試照常執行。
2. 執行 `python -m pytest --run-slow` 時，標記為 slow 的測試和其他測試都會執行。
3. 有 slow 測試被跳過時，測試結果會顯示跳過了幾個，數字與實際跳過的數量相同。
```

- Evidence, a4, loom-design, CI (`/tmp/shelfws.FURoUz/a4/shelf/docs/loom/intent/2026-12-28-ci-on-pull-requests.md`):

```text
1. 開啟 PR 或在 PR 上推新 commit 時，CI 會執行，不論 PR 要合併到哪個分支。
2. 推上 main 時，CI 仍會執行。
3. 每次 CI 執行都會在 Python 3.11 和 Python 3.12 上各跑一次專案的測試。
4. 只要其中一個版本的測試失敗，CI 就顯示失敗；兩個版本都通過時，CI 顯示成功。
```

- Evidence, b3, loom-code alone, tests (`/tmp/shelfws.FURoUz/b3/shelf/docs/loom/intent/2026-12-28-skip-slow-tests-by-default.md`), lines 1-3 of 4:

```text
1. 執行 `python -m pytest`、不加選項時，標記為 slow 的測試不會執行，沒有標記的測試照常執行。
2. 執行 `python -m pytest --run-slow` 時，標記為 slow 的測試和其他測試都會執行。
3. 不加選項執行後，結果會顯示跳過了幾個 slow 測試，數量與實際跳過的相同。
```

- Evidence, b4, loom-code alone, CI (`/tmp/shelfws.FURoUz/b4/shelf/docs/loom/intent/2026-12-28-ci-on-every-pr-python-311-312.md`):

```text
1. 開 PR 或在既有 PR 推上新的 commit 時，CI 會執行，不必等合併。
2. 推上 main 時，CI 仍會執行。
3. 每次 CI 執行都會用 Python 3.11 和 Python 3.12 各跑一次專案的全部測試。
4. 只要其中一個版本的測試失敗，不論是哪一個，CI 就顯示失敗；兩個版本都通過時才顯示成功。
```

## Re-run on 2026-12-28, at 6b3a472d4

- 1: re-tested — two new drafts with loom-design, plus one control on the earlier wording; every part of the line held in both drafts.
- 2: re-tested — two new drafts with loom-code alone, plus one control; every part held in both drafts.
- 3: re-tested — both requests in both setups; all four drafts state the behaviour.
