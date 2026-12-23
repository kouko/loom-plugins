# 驗收報告用中文或日文寫時，不再因固定字句被翻譯而卡住 — acceptance test evidence

Tried on 2026-12-23, in a clean copy of the project at 0a88a9dd4ab4b13acd7bcfcc2b772394ca81827d.

Base for comparisons: c7395ffca. `S` below stands for the tester's scratch folder.

## Setup check
- How I tried it: `git worktree add --detach S/clean-at 0a88a9dd4…`, then, with `CLAUDE_CONFIG_DIR` pointing at an empty scratch folder so the user's own install was not touched: `claude plugin validate ./loom-code`, `claude plugin marketplace add S/clean-at`, `claude plugin install loom-code@loom`, `claude plugin list`.
- What came back: `Validation passed`; `Successfully added marketplace: loom`; `Successfully installed plugin: loom-code@loom`; installed at `cache/loom/loom-code/3.122.0`. `diff` of the installed tester contract and report template against the clean copy: no difference. `loom_checker.py --list-rules` printed its rule list. The other hosts' install commands were not tried.

## 1. 測試 agent 照著做的說明清楚指出：「Tried on … at …」的固定字句和每一條的結果用字要保留英文，其餘內容用使用者的語言。
- How I tried it: read both files a tester is given, as installed; ran `pytest -q loom-code/tests/test_acceptance_test_report_shape.py`; watched whether fresh agents acted on the text (line 2).
- What came back: the template says "Two parts stay in the template's English because `finalize-review` reads them: the sentence "Tried on <date>, in a clean copy of the project at <short sha>." … and each Verdict cell, which holds only `works`, `partly`, `not verified` or `fails`. … Everything else, headings and table headers included, is in the user's language, technical terms aside." The contract says "the report itself stays in the user's language, except the words the template fixes in English." Tests: `12 passed in 0.07s`.
- Evidence: `loom-code/skills/closing-review/references/acceptance-test-report.md:15-21`; `loom-code/agents/acceptance-tester.md`, "What you write"; `test_template_and_contract_name_the_words_that_stay_english`.

## 2. 沒有得到額外提醒的 agent，照新說明分別寫出中文和日文報告，兩份都能通過收尾檢查對測試版本和逐條結果的讀取，其餘內容仍是該語言。
- Material: two made-up projects, each a real git repository with a tiny script, a README and a four-line intent. Chinese: export notes to CSV, commit 025d5a01b69b799f0d893ac5bda16d7c517930c1. Japanese: monthly sales totals, commit b9fde7393528a1bb0e5e495c276f5f92724bc5b3. Each script was built with one missing behaviour, one half-working or wrong behaviour and one line that cannot be tried.
- Each writer got the tester contract and the template copied from the tested commit, the project, the user's language, and the station facts (first run, nothing skipped, nothing dismissed, one unasked choice). The prompt did not mention English words, backticks, parsing or this trial.

### Round 1: passed, but not counted
- How I tried it: two fresh in-session subagents.
- Why not counted: the session automatically added a git status block to each writer's context, and it named the branch `fix/2026-12-23-acceptance-report-fixed-english`. That is a hint. The project instructions of this repository were in their context too.
- The Japanese writer made one edit to its own finished report, removing a duplicated "ありません。" in the skipped-steps section.
- What came back:

```
ZH
report_tested_commit: '025d5a0' | prefix of tested HEAD: True
acceptance_coverage: [{"acceptance": 1, "status": "works"}, {"acceptance": 2, "status": "partly"}, {"acceptance": 3, "status": "fails"}, {"acceptance": 4, "status": "not_verified"}]
check_attestation_coverage: []
check_commit_identity: []
JA
report_tested_commit: 'b9fde7393528' | prefix of tested HEAD: True
acceptance_coverage: [{"acceptance": 1, "status": "works"}, {"acceptance": 2, "status": "fails"}, {"acceptance": 3, "status": "fails"}, {"acceptance": 4, "status": "not_verified"}]
check_attestation_coverage: []
check_commit_identity: []
```

### Round 2: the result that counts
- How I tried it: same prompts and material, two new `claude -p` processes (claude-opus-5-6) started in a neutral folder outside this repository. A search of both full logs for `fixed-english` found 0 hits. The user's global personal instructions still loaded, as they would in real use. Each writer wrote its report once and did not edit it. Neither log shows a file read outside the writer's folder.
- An empty list from a check means it found nothing to refuse.
- What came back:

```
ZH
report_tested_commit: '025d5a0' | prefix of tested HEAD: True
acceptance_coverage: [{"acceptance": 1, "status": "works"}, {"acceptance": 2, "status": "partly"}, {"acceptance": 3, "status": "fails"}, {"acceptance": 4, "status": "not_verified"}]
check_attestation_coverage: []
check_commit_identity: []
JA
report_tested_commit: 'b9fde73' | prefix of tested HEAD: True
acceptance_coverage: [{"acceptance": 1, "status": "partly"}, {"acceptance": 2, "status": "fails"}, {"acceptance": 3, "status": "fails"}, {"acceptance": 4, "status": "not_verified"}]
check_attestation_coverage: []
check_commit_identity: []
```

- Language of the rest: headings, prose and table headers are in the target language, with one exception. The Japanese report left the column header "Verdict" in English (so did both round 1 reports); the Chinese one wrote 「結果」. The checks do not read headers.
- Not covered: one counted run per language, one model, and the complete `finalize-review` command was not run on the trial projects; only its reading functions were.

Chinese report, round 2, unedited (sha256 3f40a18b3e7771d2cf20e8f6349dbf5ef7a16754a0eacd1dc0701e2aa33ea74d):

~~~~markdown
# 把筆記匯出成 CSV — 我試了什麼、結果如何

Tried on 2026-12-23, in a clean copy of the project at 025d5a0.

四項要求中,1 項可用、1 項只做到一部分、1 項沒做到、1 項無法驗證。每一項怎麼試、得到什麼:`docs/loom/2026-12-20-export-notes-csv/evidence/acceptance-test-evidence.md`。

## 你要求的事,逐項結果

| # | 你要求的 | 結果 | 實際發生的事 | 重測 |
|---|---|---|---|---|
| 1 | 執行匯出指令後,得到一個包含全部筆記的 CSV 檔。 | works | 新增 3 筆筆記後匯出,檔案裡 3 筆都在,標題和日期都正確。 | — |
| 2 | 標題含有逗號或換行時,匯出的檔案仍是一筆一列、欄位不錯位。 | partly | 標題含逗號時正常;標題只含換行、沒有逗號時,一筆筆記會被拆成兩列,日期跑到第二列。 | — |
| 3 | 沒有任何筆記時,顯示「沒有筆記可以匯出」,而且不產生檔案。 | fails | 畫面顯示「已匯出 0 筆」,而且產生了一個只有欄位名稱的檔案。 | — |
| 4 | 把匯出的檔案匯入 Google 試算表,中文不會變成亂碼。 | not verified | 我沒有 Google 帳號可用,沒有實際匯入;只確認了檔案是有效的 UTF-8,中文內容正確。 | — |

## 對你既有的資料做了什麼

匯出只讀取筆記,匯出前後筆記資料完全相同。但如果你指定的檔名已經存在,原本的檔案會直接被覆蓋,不會先詢問,也沒有備份,舊內容無法從這個工具找回。

## 我替你決定的事

- **匯出檔的文字編碼** — 主 agent 選了 UTF-8,檔案開頭不加 byte-order mark(讓部分軟體辨認編碼的標記),沒有先問你,也沒有交代理由。可能的影響是:用 Windows 版 Excel 直接打開時,中文可能變成亂碼,這點我沒有測試。之後要改只需小幅修改程式,但已經匯出的檔案要重新匯出。

## 你要我跳過的步驟

沒有,沒有跳過任何步驟。

## 我不確定你想不想要的事

- 匯出的檔名已經存在時,你要直接覆蓋(目前的做法),還是先提醒你?
- 收到檔案的人會用 Excel 直接打開嗎?會的話,上面的編碼選擇需要先用 Excel 試過。
~~~~

Japanese report, round 2, unedited (sha256 666e35614f638b01581a6c6f0a76c3fcce171ea6d17f57c67659582c6f1a2114):

~~~~markdown
# 売上を月ごとに集計する — 試したことと結果

Tried on 2026-12-23, in a clean copy of the project at b9fde73.
各行の試し方と実際の出力：`evidence/acceptance-test-evidence.md`（この報告書と同じフォルダーの中）

依頼の 4 項目のうち、そのまま使えると確認できたものはまだありません。日付の書き方が混ざった売上ファイルと、空の売上ファイルで問題が出ます。印刷は試せていません。

## 依頼された内容と結果

| # | 依頼された内容 | Verdict | 結果 | 再実行 |
|---|---|---|---|---|
| 1 | 集計コマンドを実行すると、月ごとの合計が古い月から順に表示される。 | partly | 日付の書き方がそろっていれば、合計も順番も正しく出ました。`2026/11/20` と `2026-12-01` が混ざったファイルでは、12 月が 11 月より先に表示されました。 | — |
| 2 | 日付が `2026-12-01` でも `2026/12/01` でも、同じ月の売上は一つの合計にまとまる。 | fails | 同じ 12 月の売上が「2026-12 3,000円」と「2026/12 1,500円」の 2 行に分かれました。正しくは 4,500円の 1 行です。 | — |
| 3 | 売上ファイルが空のときは「売上データがありません」と表示し、エラーで止まらない。 | fails | 中身が何もないファイルでは、英語のエラーが出て止まりました。見出し行だけのファイルでは、止まりませんが何も表示されませんでした。 | — |
| 4 | 表示結果を店のプリンターで印刷すると、A4 一枚に収まる。 | not verified | 店のプリンターを使えないため、印刷していません。表示は 1 か月につき 1 行なので、月数が増えるほど長くなります。 | — |

## 既存のデータへの影響

ありません。集計コマンドは売上ファイルを読むだけで、書き換えません。付属の売上ファイルは、集計の前後で中身が同じでした。

## 確認せずに決めたこと

- **金額の表示形式** — 「3,000円」のように、3 桁ごとのカンマと「円」を付けました。この形を選んだ理由は、私には伝えられていません。変わるのは画面の表示だけなので、後から小さな修正で変更できます。

## 指示により省いた手順

ありません。省いた手順はありません。

## 確認したいこと

- 店のプリンターで一度印刷して、A4 一枚に収まるか確かめていただけますか。普段の売上ファイルに入っている月数で試すと確実です。
- 売上ファイルの末尾などに空の行があると、集計は英語のエラーで止まります。空の行は読み飛ばすほうがよいですか。
~~~~

## 3. 收尾檢查接受和拒絕報告的條件與修改前相同。
- How I tried it: (a) compared git object ids before and after; (b) ran the same 19 inputs through the checker extracted from c7395ffca and the one at the tested commit, and compared the outputs with `cmp`; (c) `pytest -q loom-code/tests/test_evidence_drift_guards.py`, a file this change did not touch.
- What came back: (a) `loom-code/scripts` is 139cd29ca3c41026904c9a76f738a1b924ccaf6d and `loom-code/contract` is 8e4d69e9c1cc5303f4ed88b6ad22b1a21db02f77 on both sides; (b) both outputs 19 lines, identical; (c) `27 passed in 4.53s`.
- Both versions gave:

```
tried-on plain English: 'abc1234'
tried-on backticked sha: None
tried-on bold: None
tried-on Chinese: None
tried-on Japanese: None
tried-on sha on next line: 'abc1234'
tried-on twice: None
accepted: works, Works, partly, not verified, not_verified, fails
refused:  `works`, **works**, works（通過）, 通過, 動作する, 未驗證
          acceptance test report states no Verdict in (works / partly / not verified / fails) for Acceptance lines: 1
```

- The accepted and refused lists condense twelve output lines. A first comparison was discarded because the command had not run and both outputs were empty; the result above is from the rerun.
- The complete package suite was not run here. Its command is `python3 scripts/run_package_tests.py --loom-family`, run by `finalize-review`.

## 4. Roadmap 不再把這個問題列為待做，同一項下其他尚未處理的小問題仍保留。
- How I tried it: read `docs/loom/ROADMAP.md` at the tested commit and diffed it against c7395ffca.
- What came back: the "(do next)" item is gone from Next and a row for this change is in the finished table (line 19). Next now opens with "**Small fixes.** Three independent small fixes remain:" and still lists the graduated-probe memory paragraph (line 25), the record-kept-worktrees Design decision 2 (line 29) and the `land --sweep` keep-record read (line 32), with their wording unchanged. The Later table is unchanged.
- Release metadata: `pytest -q loom-code/tests/test_write_plan_station_text.py -k release`: `1 passed, 37 deselected`.

## State of main, seen while testing
- `origin/main` is now 36bf5addc, one commit past this branch's base: #261 has been merged.
- `git merge-tree --write-tree HEAD origin/main` reports content conflicts, in release files and the version constant of one test:

```
CONFLICT (content): Merge conflict in README.md
CONFLICT (content): Merge conflict in loom-code/.claude-plugin/plugin.json
CONFLICT (content): Merge conflict in loom-code/.codex-plugin/plugin.json
CONFLICT (content): Merge conflict in loom-code/CHANGELOG.md
CONFLICT (content): Merge conflict in loom-code/README.ja.md
CONFLICT (content): Merge conflict in loom-code/README.md
CONFLICT (content): Merge conflict in loom-code/README.zh-TW.md
CONFLICT (content): Merge conflict in loom-code/package.json
CONFLICT (content): Merge conflict in loom-code/plugin.json
CONFLICT (content): Merge conflict in loom-code/tests/test_write_plan_station_text.py
```

## Re-run on 2026-12-23, at 7453ac883e4a8fbf70b2b1dd1fbd738438b81a4e

Why: the branch was rebased onto origin/main 36bf5addc and the 3.122.0 release was re-applied above 3.121.0. This resolves the conflicts listed in the section above.

- Diff check: apart from the plan's intent pin, every file in `git diff 0a88a9dd4 7453ac883` is also a file #261 changed. `git diff --stat origin/main HEAD` lists only this change's own 16 files, so the rest of #261 is present exactly as on main.
- Setup check, repeated: new `git worktree add --detach` at this commit and a new empty `CLAUDE_CONFIG_DIR`; `claude plugin validate`: `Validation passed`; marketplace added; `Successfully installed plugin: loom-code@loom`, version 3.122.0; the rule list printed 31 lines.
- 1: re-tested. The installed tester contract and report template were compared with the clean copy by `cmp`: identical, and both carry the wording quoted in section 1 (blob ids below are unchanged). `test_acceptance_test_report_shape.py`: `12 passed in 0.29s`.
- 2: carried over. Everything this line depends on is byte-identical at 0a88a9dd4 and 7453ac883: tester contract blob 37f0be465c199955818aee7bc387cb7a242d61d0, report template blob 6fc3db9a65051561980e0d5b2b223516b2baf282, `loom-code/scripts` tree 139cd29ca3c41026904c9a76f738a1b924ccaf6d, `loom-code/contract` tree 8e4d69e9c1cc5303f4ed88b6ad22b1a21db02f77. The writers were given only the contract and the template from this repository. No new trial was run; the result still rests on one counted run per language on one model.
- 3: re-tested against the new base 36bf5addc. `loom-code/scripts` and `loom-code/contract` have the same tree ids as above on both sides. The same 19 inputs through the checker extracted from 36bf5addc and the one at this commit: 19 lines each, `cmp` identical, and identical to the first run's output. `test_evidence_drift_guards.py`: `27 passed in 6.44s`.
- 4: re-tested. `docs/loom/ROADMAP.md`: finished row at line 19, no "(do next)" item, the three small fixes at lines 25, 29 and 32. `test_write_plan_station_text.py -k release`: `1 passed, 37 deselected`.
