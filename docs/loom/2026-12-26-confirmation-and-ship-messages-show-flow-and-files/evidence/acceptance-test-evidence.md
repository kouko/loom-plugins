# 確認訊息和 ship 結果說明都列出完整流程與檔案清單 — acceptance test evidence

Commit ids of the first run and the first re-run are those before the branch was
rebased onto `deb0888ec`, a documents-only trunk update. After it: db84a9e67 is
90fc7a911, 7b404a6b1 is 0f006b631, e6e95f8ad is 1ac8e168d, 8b94d9542 is f5d95fc3c
and 4bf8cd0b1 is a3fbab925. `f5e0644f0`, `3df2a3bee` and `1e90da8f1` are ids after the rebase.

Tried on 2026-12-26, in a clean copy of the project at 1e90da8f1.

- Third re-run: same tester and clone, updated to `1e90da8f1`. That commit reorders `no-intent-interview.md`, asks for the reason of each branch in `confirm-intent.md`, says in Gather step 1 of `result-message.md` that confirmed Requirements and UI flows outrank an agent-decided line, and changes three tests. Results are in the "Third re-run" parts and in the last dated section.
- Second re-run: one tester in a new clone at `3df2a3bee`, after the closing-review fix `f5e0644f0`. Its results are in the "Second re-run" parts of sections 2, 3, 6, 9 and 10, in "Text order" and in the last dated section. The fix changes what the saved intent must keep (`confirm-intent.md`, `no-intent-interview.md`, `capture-intent/SKILL.md`, the three intent templates, `contract/manifest.yaml`), what ship compares with (`result-message.md`, Gather step 1), and three test files. The clone stayed clean; trial files were made in a second, throwaway clone.
- First run: three testers at `e6e95f8ad`, each in a clean clone. First re-run: one tester in a new clone, first at `8b94d9542`, then at `4bf8cd0b1`. The second commit changes only `evidence/message-trials.md`; line 9 was judged on it, and the tests of line 10 were run at both. The clones stayed clean; nothing was published or merged.
- Fix range between the runs: `e6e95f8ad..8b94d9542`. It moves the visualization-skill rule in `confirm-intent.md` into "Before composing the message", extends the marking sentence in part 3 of `result-message.md`, extends two tests, and replaces three trial messages.
- Limit of all composed messages here except those in `message-trials.md`: the tester who wrote them also judged them. They show that the rules can be followed, not how often another agent follows them.
- Short names: "D" and "E" are the confirmation messages in Appendix A; "S" is the result message in Appendix B; "M" is the final report in Appendix C.

## 1. 確認訊息和 `ship` 的結果說明中，行為有判斷或迴圈時，都說明從開始到結束的完整流程，每個分支都有條件和結果，不會只用前後對照表代替。
- How I tried it (first run): composed confirmation messages from each of the two rule sets for a request with nested decisions and a loop ("run every package test group, retry a failed one once") and for a request with no branch (one README sentence); composed result messages for PR #280, for a scratch change (S) and for a wording-only change. Traced every branch against the code or guidance.
- What came back: the branching messages have separate flowcharts from start to end beside the before/after table, every branch with condition and result. The messages without a branch leave the flow out.
- Evidence: S (Appendix B) for the result message; D and E (Appendix A), written in the re-run, show the same for the confirmation; tests `test_confirmation_message_shows_full_flow_and_expected_files`, `test_code_only_confirmation_shows_full_flow_and_expected_files`.

## 2. 確認訊息和需求檔列出預計新增、修改、刪除的檔案，以及每個檔案的用途和這次的內容，並標明是預計。
- How I tried it (first run): four confirmation messages and one saved intent from the requests of line 1; a script read the tables and checked the modified paths against the clone.
- What came back: every text has add, modify and delete rows with purpose and content, an estimate label, and what cannot be determined yet. Every path listed as modified exists. The saved intent carried this table in its Proposed outcome, under 「預計的檔案清單（依 `e6e95f8ad` 的現況推估，實際可能不同）」:

```text
修改 scripts/run_package_tests.py       跑完整測試的指令 / 全部跑完、失敗的組再跑一次、最後列出總結
修改 tests/test_run_package_tests.py    檢查上面那個指令的測試 / 加入失敗、不穩定、沒跑到、全部通過的測試
新增 docs/loom/ records of the change   這次變更的紀錄 / 由流程產生
刪除 無
```

- `loom_checker.py intent` on that intent reported only `intent.needs-design-reason`, because the trial file was not committed; it did not object to the list.
- Evidence: the above; `test_intent_charter_allows_one_estimated_file_list`; `tests/test_contract_template_copies.py`.
- Second re-run, saved intent: wrote the intent of section 3's second re-run (Appendix D). Its Proposed outcome keeps the add, modify and delete rows with purpose and content, the estimate label and what cannot be determined yet; the rows equal those of message E. Both modified paths exist. The altitude pass removes nothing, because the text now names the list among what it keeps.
- Second re-run, confirmation message: the fix changes no sentence about the message's file list. The covering tests passed at `3df2a3bee`: `test_confirmation_message_shows_full_flow_and_expected_files`, `test_code_only_confirmation_shows_full_flow_and_expected_files`. No new message was composed.
- Third re-run at `1e90da8f1`: the file-list rules are unchanged; the updated trial intent (Appendix D) still holds the same list, and both tests pass.

## 3. 第 1、2 條對確認訊息的要求，在安裝和沒安裝 `loom-design` 時都成立。
- How I tried it (re-run): new invented request, one message per rule set at HEAD:

> `sync_codex_manifests.py` 一次只能給一個 plugin，我改了好幾個就要跑好幾次。讓我一次給多個；有一個打錯就跳過，繼續做完其他的，最後告訴我哪些打錯，算沒過。`--all` 不要動。

  - D: `loom-design/skills/capture-intent/SKILL.md` Step 4, `confirmation-ready-template.md`, `motive.md`.
  - E: `loom-code/skills/write-plan/references/confirm-intent.md`, `one-way-door.md`; no loom-design file read.
  - Current behaviour checked in the clone: a wrong name gives a `FileNotFoundError` traceback, exit 1; two names give `unrecognized arguments`, exit 2; no name gives a usage error, exit 2.
- What came back: both have a flowchart with the loop and the same outcomes (`--all`, no name, unknown name, sync, `--check` equal or different, summary) and the same four file rows, labelled as an estimate. Both mark the `--check` behaviour as added by the agent.
- The moved rule now stands in the preparation list, before "Compose **one message**", and is read before the first drawing. Only the write-plan text names the visualization skill; that was already so at the base `99067bb2f` and lines 1 and 2 do not ask for it.
- Limit: no host session was started with loom-design uninstalled.
- Evidence: Appendix A; both suites' station-text tests (line 10).
- Second re-run: took the request and message E above (three levels of decision and a loop) and wrote the intent to save after the yes, by `confirm-intent.md`, `no-intent-interview.md` and the write-plan template only. Committed it on a branch of a throwaway clone and ran the checker:

```text
loom_checker.py intent docs/loom/intent/2026-12-26-sync-several-plugins.md   exit 0
```

| Asked of the Proposed outcome | write-plan text (no loom-design) | capture-intent text | Trial intent (Appendix D) |
|---|---|---|---|
| Wanted capability | yes | yes, as purpose | present |
| Every branch with condition and result | yes | yes | all outcomes of E's chart: `--all`, no name, wrong name, sync, `--check` equal or different, both summaries |
| Reason of each branch | not asked | asked | absent |
| Mermaid flowchart for two levels or a loop | yes | yes (`confirmation-ready-template.md`) | present |
| Expected file list | yes | yes | present |
| Kept by the author or altitude pass | "keeps all of these" | "keeps both the flow and the list" | nothing removed |

- The missing "reason" in the write-plan text is the only difference; lines 1 to 3 ask for condition and result, not for a reason.
- Observation: `confirm-intent.md` says of the carried-details list "It never enters the intent file", while the flow now holds the same behaviour in the agent's words. I read the first as being about the quoted list.
- Third re-run at `1e90da8f1`: `confirm-intent.md` now asks for "every branch with its condition, result and reason", as capture-intent does, so the difference in the table above is gone. Added a reason for each branch to the trial intent and ran the checker again on a branch from `1e90da8f1`: exit 0. The three intent templates still name only condition and result; the station texts that govern the writing ask for the reason.
- `no-intent-interview.md` compared with its version at `3df2a3bee`, condition by condition; none is lost:

| Condition before | Now |
|---|---|
| Hand over the template path and stop, unless the user wants to describe the change now | step 1 |
| A feature or bug-fix request goes straight to the interview; template only when asked for | step 1 |
| Interview replaces step 3's restate-and-confirm; its three questions | step 2 |
| Apply the rules in `confirm-intent.md`; short prose plus flow and file list | step 3 |
| Open questions not empty, exactly `- none` | step 3 |
| The agent writes the file, never the user; form of `<change-id>` | step 4 |
| Only when `loom-design` is not installed | opening sentence |

## 4. `ship` 請使用者接受結果時，訊息依序包含結論、目的、修改前後對照、怎麼運作、實際的檔案清單、完成條件的結果、合併前要知道的事，以及回答「可以」代表什麼；沒有內容的部分會省略。
- How I tried it (first run): listed the headings of the three result messages.
- What came back: the #280 message and S have the eight parts in the order of the line and end with the acceptance question. The wording-only message has the same order without "怎麼運作" and "合併前要知道的事". No message was shown to a real user, and land was not run.
- Evidence: Appendix B; `test_result_message_gathers_from_git_then_writes_the_parts_in_order`.

## 5. `ship` 的檔案清單涵蓋分支動到的所有檔案，沒有遺漏或多列；和預計清單不同的檔案會標明原因。
- How I tried it (first run): a script compared the message tables with `git -c core.quotePath=false diff --no-relative --name-status -M <range>`.
- What came back:

```text
#280 message         git paths: 18  listed: 18  missing: []  extra: []
S (scratch change)   git paths: 9   listed: 10  missing: []  extra: []  listed as untouched: src/report.py
wording-only change  git paths: 2   listed: 2   missing: []  extra: []
```

- Planted differences in S, all marked with the recorded reason: `src/retry.py` (unplanned), `src/names.py` to `src/titles.py` (rename), `src/report.py` (planned, untouched), `config/default.toml` (forbidden by a Constraint). The other two changes have no expected list, and their messages say so.
- Evidence: the output above; Appendix B.

## 6. 實際完成的行為和當初確認的內容不同時，結果說明會標明差異。
- How I tried it (re-run): wrote part 3 of the result message for #274 (`40ebd9a04`) under the current sentence, "Mark each difference from the confirmed behaviour, including delivered behaviour the confirmation left out", after running the script of that commit on sample folders.
- What the script did:

```text
imported:        ok;                       first session silent;   second session silent
not imported:    claude_md_missing_import; first session reminds;  second session silent
unreadable:      claude_md_missing_import; first session reminds;  second session silent
no CLAUDE.md:    ok;                       first session silent;   second session silent
no AGENTS.md:    missing_agents_md;        first session silent;   second session silent
```

- The composed part:

| 情境 | 修改前 | 修改後 | 和確認內容相比 |
|---|---|---|---|
| `CLAUDE.md` 沒引入 `@AGENTS.md` | 沒有提醒 | 回報 `claude_md_missing_import`，開 session 時提醒 | 相同 |
| 沒有 `AGENTS.md` | 沒有回報 | 只回報，不提醒 | **不同**：確認的是回報與提醒。沒有記錄原因 |
| 同一個 repo 24 小時內再開 session | 沒有這種提醒 | 不再提醒 | **確認時沒有提到**。沿用原有的筆記提醒間隔；沒有記錄原因 |
| `CLAUDE.md` 讀不出來 | 沒有回報 | 當成沒引入 | **確認時沒有提到**。沒有記錄原因 |

- S from the first run agrees: it marks a changed method with its reason, a missed limit (2 attempts instead of 3) and a behaviour never mentioned (only blank notes), the last two with 「沒有記錄原因」.
- Evidence: the output and table above; Appendix B; the extended assertion in `test_result_message_gathers_from_git_then_writes_the_parts_in_order`.
- Second re-run: applied the new Gather step 1 to #246 (`b32121c89`, change `2026-12-23-fix-file-preview-text-and-paths`), whose spec has `confirmed-behavior: 2026-12-23 @2f4923a`. Its plan has no user-decided Risk. Ran the delivered diff loader on a scratch repository, both views, with the same result in each:

```text
new.txt      ok-rows 3 rows, all added: true, truncated: false
empty.txt    no-changes
bin.dat      unavailable: binary file
ignored.txt  ok-rows 1 rows, all added: true, truncated: false
long.txt     ok-rows 3000 rows, all added: true, kept 2500, truncated: true
```

- The composed part (excerpt, diff views only):

| 情境 | 修改前 | 修改後 | 和確認內容相比 | Source of the judgement |
|---|---|---|---|---|
| 還沒加入 git 的新檔案 | 顯示無法比較 | 每一行顯示為新增 | 相同 | intent 3; spec REQ-3 |
| 空的新檔案 | 顯示無法比較 | 「No changes」 | 相同 | only in the spec's UI flows |
| 不是文字的新檔案 | 顯示無法比較 | 「Cannot compare: binary file」 | 相同 | only in the spec's UI flows |
| 太長的新檔案 | 顯示無法比較 | 只顯示開頭，標明「File truncated」 | **不同**：確認的是每一行。原因：Claude Code 的面板有上限 | spec REQ-3 and UI flows; reason in the PR body |
| 被 git 忽略的檔案 | 顯示無法比較 | 每一行顯示為新增 | **確認時沒有提到**。原因：它同樣不在 git 裡 | only an agent-decided Design decision line |

- With the old step 1 (intent only), rows 2 and 3 would have been marked as not mentioned. The "修改前" column comes from the intent's Problem, the PR body and reading `diff.ts` at `b32121c89^` (any untracked file: "file is not tracked by git"); I did not run the older version.
- Observation: a behaviour can stand both in an agent-decided line and in confirmed UI flows (in #248, a pressed view button starts at the top). I read it as confirmed, because the UI flows are; the text at `3df2a3bee` does not spell this case out.
- Third re-run at `1e90da8f1`: the text now settles that case. Judged the table again. "空的新檔案" stands both in an agent-decided line and in the confirmed UI flows, so it counts as confirmed: 相同, unmarked. The long file stays marked as different. "被 git 忽略的檔案" is named only in an agent-decided line, so it stays marked as not mentioned; a reader who takes REQ-3 ("a file that git does not track yet") to include ignored files would leave it unmarked. The delivered code is the same commit, so it was not run again.
- Evidence: the output above; `test_result_message_gathers_from_git_then_writes_the_parts_in_order`, which now pins the spec and plan sources.

## 7. 使用者事先要求做到合併時，不會多問一次，完成報告包含同樣的目的、前後對照、完整流程、檔案清單、結果和注意事項。
- How I tried it (first run): walked four situations by `SKILL.md`, `close-out.md`, `land.md` and `result-message.md` over the real records of #279 and #280. Merge, cleanup and CI were not performed; their results in the messages are assumptions.
- What came back:

| Situation | Extra question? | Message |
|---|---|---|
| #279, 「檢查沒問題就合併」 before the result was shown; the open question bears on no Acceptance line | No | Final report with parts 2 to 7 (M) |
| #280, same request; an open question may bear on Acceptance 2 | One, as intended | Acceptance question, parts 1 to 8 |
| The user answers it and adds 「補上 `partly` 的定義，然後合併」 | No | Final report with parts 2 to 7 of the new content |
| The user answers 「可以」 | No | Short report of the merge only |

- File tables of the three long messages against git: 21, 18 and 18 paths, none missing, none extra.
- Observation: if the user asks for an edit without answering the open question, step 5 may ask it again. That text is unchanged from the base.
- Evidence: Appendix C; `close-out.md`, step 5, step 6 and "Final report".

## 8. PR 內文的九個標題不變，現有檢查照常通過；行為改變和實作段落使用和結果說明相同的對照、流程和檔案清單。
- How I tried it (first run): composed a PR body for #280 by `draft.md` and ran the repository's checks on it.
- What came back:

```text
loom_checker.py pr-floor --body-file <body> --base 99067bb2f^ --head 99067bb2f   verification::valid, exit 0
validate_contextual_pr_body(body)              accepted
same body with "## Behavior change"            heading "Behavior change" is not one of the nine contextual headings
privacy-scan.py --text-file <body>             []  exit 0
```

- All file-table rows equal those of the #280 result message; the before/after tables differ only in wording in 3 of 11 lines; the two Mermaid charts have the same branches as the two text charts. This change does not touch `loom-code/scripts` or `.github`.
- Not tried: opening a PR, the GitHub check itself, rendering the charts.
- Evidence: the output above; `test_ship_station_text.py` and `test_loom_publish.py`, run again in the re-run (line 10).

## 9. 請沒看過這次討論的 agent 依新規則試寫至少三則確認訊息和三則結果說明，兩種訊息都至少有一則包含多層判斷；每則都符合上述規則，而且內容和儲存庫紀錄一致。
- How I tried it (re-run): read the six messages in `evidence/message-trials.md` at `4bf8cd0b1` and judged each against the current rules, the intents, plans, attestations and diffs of #274 and #276, and this change up to `8b94d9542`; compared the file tables with git by script; ran the script of `40ebd9a04` on sample folders.
- What came back:

```text
result-1 git 16 named 16 missing [] extra [] status mismatch []
result-2 git 17 named 17 missing [] extra [] status mismatch []
result-3 git 36 named 36 missing [] extra [] status mismatch []
confirm-1, confirm-2, confirm-3: every path listed as modified exists in the base tree
script of 40ebd9a04: run from a subfolder -> missing_agents_md; BOM before @AGENTS.md -> ok;
  "See @AGENTS.md here", "@./AGENTS.md", CLAUDE.md as a symlink -> claude_md_missing_import
```

| Message | Current rules | Agreement with the repository |
|---|---|---|
| confirm-1 | Conforms: three charts, all branches, agent additions marked, estimated files, order | `recall.md` said "cite it, don't re-derive it" |
| confirm-2 | Conforms: three charts, agent additions marked | 24-hour cooldown and silence on error match the script |
| confirm-3 | Conforms: loop chart, agent additions marked, request recorded. Nit: "the reviewer count rule stays the same" is an unmarked addition | "Optional" dispatch, one tester, and the +30% trial match the records |
| result-1 (rewritten from the final rules) | Conforms: marks the 24-hour limit, the unreadable file, the subfolder case, the BOM and the state file as differences or as not mentioned; marks the root `README.md` and its own records as outside the Constraint | Every state above, 8 new tests, the state file path and the unfixed nit match |
| result-2 | Conforms: marks the root `README.md` and both added rules. Nit: the change's own records also lie outside the plugin folder and are not marked | The two added rules came from the fix after the adversary (`e72073bd2`); three unfixed nits match |
| result-3 (rewritten from the final rules) | Conforms: marks differences and unmentioned behaviour, with reasons or "no reason recorded". Nits: the chart omits the branch where land refuses; that records may share one row is marked for the confirmation message only | 36 files (4 added, 32 modified), 127 tests in the four files, versions and trial record match |

- An earlier pass of this re-run, at `8b94d9542`, found result-1 and result-3 short of the last rule (behaviour the confirmation left out was unmarked). Both were then rewritten; the table judges the new texts.
- That the writers had not seen the discussion is the record's statement; I could not check it.
- Evidence: `evidence/message-trials.md`; the output here and under line 6.
- Second re-run: read the six messages again against the rules at `3df2a3bee`. The message texts are the same as at `4bf8cd0b1`; only the note on commit ids was added.
  - confirm-1 to confirm-3: the fix changes what the saved intent keeps, not what the message says. Nothing to judge anew.
  - result-1 (#274) and result-2 (#276): neither change has a spec, and neither plan has a user-decided line, so step 1 adds no source. The plan Risk that allows the root `README.md` is not user-decided, so marking that file stays right.
  - result-3 (this change): no spec, but the plan's Risk 4 (text order) is user-decided, so it now counts as confirmed. The message marks that row 「⚠ 未提」, which it defines as not mentioned at the original confirmation, and adds 「你在確認後要求，已記在計畫裡」. The mark is superfluous under the new rule; the content is true and no difference is hidden. Nit; still conforms to lines 1 to 8.

## 10. 完整 package 測試通過，有改動的 plugin 版號、CHANGELOG 和 README 一致。
- How I tried it (re-run): `uv run --offline --isolated --with-requirements requirements-package-tests.lock python -m pytest -q -p no:cacheprovider`, one session per test root, then `python3 scripts/sync_codex_manifests.py --check --all`.
- What came back:

```text
loom-code: write_plan_station_text, ship_station_text, simplified_station_text, loom_publish   173 passed
loom-design: test_capture_intent_contract                                                       35 passed
loom-workflow: test_release_metadata                                                            15 passed
root: sync_codex_manifests, file_preview_registration, contract_template_copies                 42 passed, 3 skipped
manifest check                                                                                  exit 0
```

- The 3 skipped tests need the real agy CLI. `loom-code` is 3.131.0 and `loom-design` 2.40.0 in the manifests, READMEs, root `README.md` and CHANGELOGs.
- Not run by me: the complete suite, `uv run --isolated --with-requirements requirements-package-tests.lock python scripts/run_package_tests.py --loom-family -q`. The main agent ran it at `8b94d9542` and reports exit 0; I did not see its output. A failure blocks acceptance.
- Evidence: the output above.
- Second re-run at `3df2a3bee`, same command:

```text
loom-code: write_plan_station_text, ship_station_text, simplified_station_text, loom_publish   173 passed
loom-code: contract_charter, contract_manifest                                                  32 passed
loom-design: test_capture_intent_contract                                                       35 passed
loom-workflow: test_release_metadata                                                            15 passed
root: sync_codex_manifests, file_preview_registration, contract_template_copies                 42 passed, 3 skipped
sync_codex_manifests.py --check --all                                                           exit 0
check_contract_citations.py                                                                     exit 0
loom_checker.py charter                                                                         exit 0
```

- The 3 skipped tests need the real agy CLI. Versions read by grep: `loom-code` 3.131.0 and `loom-design` 2.40.0 in all four manifests, the three READMEs, the top CHANGELOG entry, and both places each in the root `README.md`.
- Third re-run at `1e90da8f1`: the same tests and checks with the same results (173, 32, 35 and 15 passed; 42 passed, 3 skipped; three checks exit 0), plus `test_write_plan_shape_text.py`, which pins the interview order: 24 passed. No version or CHANGELOG file changed.
- Complete suite: not run by me. The main agent reports exit 0 at `3df2a3bee` and started it again at `1e90da8f1`; I have not seen that result. Added by the main agent afterwards: it passed (exit 0) at `1e90da8f1`.

## Text order (user request after confirmation, plan Risk 4)
- How I tried it: read `ship/SKILL.md`, `land.md`, `close-out.md`, `draft.md`, `result-message.md`, `confirm-intent.md`, `capture-intent/SKILL.md` and `confirmation-ready-template.md` from top to bottom, asking at each step whether a rule, input or check it needs comes later.
- What came back: no instance found. `ship/SKILL.md` section 1 points ahead to the `close-out` row and `confirm-intent.md` points to later steps, each by name.
- Second re-run: read the files the fix edited. `result-message.md` names all confirmed sources in Gather step 1, before the comparison in step 5. `confirm-intent.md` and `capture-intent/SKILL.md` state what the Proposed outcome holds before the pass that must keep it. The fix adds no late rule.
- One instance in `no-intent-interview.md`, which was not read in the earlier runs: lines 16 to 18 say to write the file, and lines 21 to 24 then say that Open questions must not be empty. The fix edited the sentence between them, not this order; the text predates the change, and the checker rejects an empty section. Nit.
- Third re-run at `1e90da8f1`: that instance is fixed. The interview now runs route, interview, rules, write. The other two edited texts keep their order. No instance found.

## Decisions stated in the report
- Version: `loom-code/CHANGELOG.md` has 3.130.0 as "Acceptance testing stops repeating work", merged as #280 (`99067bb2f`).
- Manifest: `loom-code/contract/manifest.yaml` changed `task split or file lists` to `task split or per-task files (one estimated file list for the whole change is allowed)`; it is not in the intent's expected list; plan Risk 3 records it. The fix `f5e0644f0` also changed `requirement-level behaviour` to `requirement-level behaviour (the confirmed flow of the result is allowed)`.
- Templates: `loom-code/contract/templates/intent.md`, `loom-code/skills/write-plan/references/intent.md` and `loom-design/skills/capture-intent/templates/intent.md` now ask for the flow and the expected file list in the Proposed outcome (plan Risk 5 for the list, the fix for the flow). They and `no-intent-interview.md` are not in the intent's expected list either.
- One format: `land.md`, `close-out.md` and `draft.md` all point to `result-message.md`; no file under `loom-code/scripts` changed (plan W1-02 Risk).
- Weak coverage: reported by the adversary's earlier check, not measured by this run: 15 protective sentences in the ship, write-plan and capture-intent texts were altered one at a time, and no test caught 12 of them. At least 14 of the 15 concern rules that predate this change; one is in the new `result-message.md`. The fix adds assertions for several sentences, among them the file accounting sentence of `result-message.md`; the count was not measured again.

## Re-run on 2026-12-26, at 4bf8cd0b1
- 1: carried over — "How it will work" and "How it works" are unchanged; the fix moves one drawing rule and extends part 3.
- 2: carried over — no file-list rule changed.
- 3: re-tested — one new message per rule set, see section 3.
- 4: carried over — the parts and their order are unchanged.
- 5: carried over — "Gather" and part 5 are unchanged.
- 6: re-tested — a composed part checked against the running script, see section 6.
- 7: carried over — `close-out.md` and `land.md` are unchanged.
- 8: carried over — `draft.md` and the checks are unchanged; the covering tests were run again.
- 9: re-tested — all six messages, see section 9.
- 10: re-tested — see section 10.

## Second re-run on 2026-12-26, at 3df2a3bee
Reasons checked against `git show f5e0644f0`.
- 1: carried over — "How it will work" and "How it works" are unchanged; the fix changes the saved intent and what ship compares with.
- 2: re-tested — a saved intent by the new text, and the covering tests, see section 2.
- 3: re-tested — the same intent compared with what capture-intent requires, see section 3.
- 4: carried over — the parts and their order in "Write" are unchanged.
- 5: carried over — Gather step 3 and part 5 are unchanged; step 1 still takes the expected files from the Proposed outcome.
- 6: re-tested — the new Gather step 1 on #246 and its running code, see section 6.
- 7: carried over — `close-out.md`, `land.md` and `ship/SKILL.md` are unchanged.
- 8: carried over — `draft.md`, `loom-code/scripts` and `.github` are unchanged; only assertions were added, and they pass.
- 9: re-tested — all six messages against the changed rules, see section 9.
- 10: re-tested — see section 10.

## Third re-run on 2026-12-26, at 1e90da8f1
Reasons checked against `git show 1e90da8f1`.
- 1, 4, 5, 7, 8: carried over — the message parts, flow and file-list rules, `close-out.md`, `land.md`, `draft.md` and the checks are unchanged.
- 2, 3: re-tested — trial intent with reasons, and the interview text condition by condition, see sections 2 and 3.
- 6: re-tested — the #246 table under the new precedence sentence, see section 6.
- 9: carried over — the new sentence concerns specs, and no trial subject has one; the other edits concern the saved intent, not the message.
- 10: re-tested — see section 10.

## Appendix A. Confirmation messages of the re-run (line 3)

### D: with loom-design

~~~~markdown
## 目的

你維護這個 repo 時，改了幾個 plugin 就要逐一執行同步，因為 `sync_codex_manifests.py` 一次只收一個名稱；名稱打錯時只會看到一大段 Python 錯誤。這次讓它一次收多個名稱、逐一處理，打錯的先跳過，最後一起告訴你。

這是你提出的做法，前提是各 plugin 的同步互不影響。

## 修改前後

沒有標示的列不變。

| 情況 | 現在 | 修改後 |
|---|---|---|
| 一次給多個名稱 | 顯示用法錯誤，什麼都不做 | 逐一處理（改變：原本不接受） |
| 某個名稱不存在 | 出現一大段 Python 錯誤 | 跳過它，繼續處理其他的，最後列出（改變：原本中斷） |
| 加 `--check` 時有內容不同步 | 說明哪裡不同步，算沒過 | 每個名稱都檢查完，才算沒過（agent 補充，請確認） |
| 使用 `--all` | 處理所有 plugin | 處理所有 plugin |
| 沒有名稱，也沒有 `--all` | 顯示用法錯誤 | 顯示用法錯誤 |

## 怎麼運作

```text
有加 --all？
  ├─ 有 ──→ 照現在的方式處理所有 plugin，結束
  └─ 沒有 → 有給名稱？
              ├─ 沒有 → 顯示用法錯誤，結束
              └─ 有 ──→ 取第一個名稱
                          │
                          ▼
   ┌──────────────→ 這個 plugin 存在嗎？
   │                  ├─ 不存在 → 記為「打錯」
   │                  └─ 存在 ──→ 有加 --check？
   │                               ├─ 沒有 → 同步
   │                               └─ 有 ──→ 只檢查；不同步就記為「不同步」
   │                                         （agent 補充，請確認）
   │                      （以上各種結果都接這裡）
   │                          ▼
   └── 有，取下一個 ──── 還有名稱嗎？
                              │ 沒有
                              ▼
                  有「打錯」或「不同步」嗎？
                    ├─ 有 ──→ 列出來，算沒過
                    └─ 沒有 → 算通過
```

## 預計的檔案

依儲存庫目前的內容推估；你得到的結果不變時，檔案有出入不會再問你。

| 動作 | 檔案 | 用途 | 這次的內容 |
|---|---|---|---|
| 修改 | `scripts/sync_codex_manifests.py` | 同步各 plugin 的設定檔 | 接受多個名稱、跳過打錯的、最後列出 |
| 修改 | `tests/test_sync_codex_manifests.py` | 上面指令的測試 | 加入多個名稱、打錯、不同步和 `--all` 不變的測試 |
| 新增 | `docs/loom/` 下這次變更的需求、計畫和審查紀錄 | 開發紀錄 | 由流程產生 |
| 刪除 | 無 | | |

還無法判斷是否需要規格和驗收報告。這個指令不屬於任何 plugin，所以不改版號。

## 完成條件

1. 一次給多個名稱時，存在的都會處理。
2. 有名稱打錯時，其他的仍會處理，最後列出打錯的名稱，並算沒過。
3. `--all` 的行為不變。

## 你指定的行為細節

| 你的原話 |
|---|
| 「有一個打錯就跳過，繼續做完其他的，最後告訴我哪些打錯，算沒過」 |

## 回答「對」代表什麼

我會開始實作。審查和開 PR 前的檢查都通過後，會自動 push（不會 force push），並開一個等待合併的 PR。合併由你另外決定；PR 開出來之前，你都可以要求不要自動開。

這是你要的嗎？
~~~~

### E: without loom-design

~~~~markdown
**目的**

`sync_codex_manifests.py` 會把每個 plugin 的設定檔同步給其他工具使用，現在一次只收一個名稱。你改了幾個 plugin 就要執行幾次；名稱打錯時只看到一大段 Python 錯誤。這次讓你一次給多個名稱，並在最後知道哪些打錯。

**修改前後**

| 情況 | 修改前 | 預期修改後 |
|---|---|---|
| 給多個名稱 | 用法錯誤 | 逐一處理 |
| 有名稱不存在 | Python 錯誤 | 跳過，最後列出，算沒過 |
| 加 `--check` 且有內容不同步 | 說明並算沒過 | 檢查完所有名稱，再算沒過（agent 補充，請確認） |
| `--all`，或沒給名稱 | 處理全部；用法錯誤 | 不變 |

**怎麼運作**

```text
開始
 ├─ 有 --all → 照現在的方式處理全部，結束
 └─ 沒有 --all
     ├─ 沒給名稱 → 用法錯誤，結束
     └─ 有給名稱 → 取下一個名稱 ◀─────────────────────┐
         ├─ 還有名稱                                  │
         │   ├─ 不存在 → 記為「打錯」─────────────────┤
         │   └─ 存在                                  │
         │       ├─ 沒加 --check → 同步 ──────────────┤
         │       └─ 有加 --check（agent 補充，請確認）│
         │           ├─ 內容相同 ─────────────────────┤
         │           └─ 內容不同 → 記為「不同步」─────┘
         └─ 都處理完了
             ├─ 有「打錯」或「不同步」→ 列出，算沒過
             └─ 都沒有 → 算通過
```

**預計的檔案**（依儲存庫目前的內容推估；你得到的結果不變時，檔案有出入不會再問你）

| 動作 | 檔案 | 用途 | 這次的內容 |
|---|---|---|---|
| 修改 | `scripts/sync_codex_manifests.py` | 同步各 plugin 的設定檔 | 接受多個名稱、跳過打錯的、最後列出 |
| 修改 | `tests/test_sync_codex_manifests.py` | 上面指令的測試 | 加入多個名稱、打錯、不同步和 `--all` 不變的測試 |
| 新增 | `docs/loom/` 下這次變更的需求、計畫和審查紀錄 | 開發紀錄 | 由流程產生 |
| 刪除 | 無 | | |

還無法判斷是否需要規格和驗收報告。

**範圍和完成條件**

只改這個指令。完成後：

1. 給多個名稱時，存在的都會處理。
2. 有名稱打錯時，其他的仍會處理，最後列出打錯的名稱，並算沒過。
3. `--all` 的行為不變。

**你指定的行為細節**

| 你的原話 |
|---|
| 「有一個打錯就跳過，繼續做完其他的，最後告訴我哪些打錯，算沒過」 |

**你要確認的事**

回答「對」，就是同意我開始做，並在審查和開 PR 前的檢查通過後自動 push（不會 force push）、開一個等待合併的 PR。合併由你另外決定；PR 開出來之前，你可以要求不要自動開。

這是你要的嗎？
~~~~

## Appendix B. S: result message for the scratch change (lines 1, 4, 5, 6)

The scratch change was built with planted differences; its PR link is a placeholder.

~~~~markdown
## 結論

修改完成，測試已通過，等你決定是否合併：https://example.invalid/pull/1

有三處和你確認的內容不同，其中寫入失敗的重試次數沒有達到你的要求。

## 目的

原本匯出時，空白筆記會變成空章節，已存在的輸出檔也會直接被蓋掉，你因此丟過一次檔案。這次匯出會跳過空白筆記，也不再蓋掉舊檔；寫入失敗時會再試一次。

## 修改前後對照

| 情境 | 修改前 | 修改後 | 和確認內容的差異 |
|---|---|---|---|
| 有空白筆記 | 變成空章節 | 跳過，結束時說明匯出幾則、跳過幾則 | 相同 |
| 輸出檔已存在 | 直接蓋掉 | 舊檔不變，改寫到加數字的新檔名，例如 `out-1.md` | **不同**：你確認的是停下來並說明。原因：匯出由夜間排程執行，沒有人在場，停下來會少掉當晚的匯出 |
| 寫入失敗 | 直接出錯 | 最多試 2 次，仍失敗就說明原因 | **不同**：你確認的是最多 3 次。沒有記錄原因 |
| 全部都是空白筆記 | 輸出只有空章節的檔案 | 不產生檔案，說明沒有可匯出的筆記，並以失敗狀態結束 | **確認時沒有提到**。沒有記錄原因 |

## 怎麼運作

```text
取下一則筆記 ◄─────────────────────┐
  │                                 │
  ▼                                 │
內容是空白的嗎？                    │
  ├─ 是 ─→ 跳過，跳過數加 1 ─┐      │
  └─ 否 ─→ 加入匯出內容 ─────┤      │
                             ▼      │
                       還有筆記嗎？─ 有
                             │
                            沒有
                             ▼
有可匯出的內容嗎？
  ├─ 沒有 ─→ 說明沒有可匯出的筆記和跳過幾則 ─→ 以失敗狀態結束
  └─ 有
       │
       ▼
     輸出檔名已經有檔案嗎？
       ├─ 是 ─→ 檔名改加下一個數字（-1、-2…）─→ 再檢查一次
       └─ 否
            │
            ▼
          寫入檔案
            ├─ 成功 ─→ 說明匯出幾則、跳過幾則、寫到哪個檔案 ─→ 正常結束
            ├─ 第 1 次失敗 ─→ 等待設定的時間 ─→ 再寫一次
            └─ 第 2 次失敗 ─→ 說明原因 ─→ 以失敗狀態結束
```

## 實際的檔案清單

| 動作 | 檔案 | 用途 | 實際改動 | 和預計清單的差異 |
|---|---|---|---|---|
| 新增 | `src/retry.py` | 寫入檔案並在失敗時重試 | 最多寫 2 次，回報最後一次的失敗原因 | **不在預計清單**：獨立成一個檔案，讓重試可以和匯出分開測試 |
| 修改 | `src/export.py` | 匯出指令 | 跳過空白筆記、避開已存在的檔名、呼叫重試、說明結果 | 相同 |
| 修改 | `docs/使用說明.md` | 使用說明 | 加入三項新的處理方式 | 相同 |
| 修改 | `tests/test_export.py` | 自動測試 | 移除原本的「匯出兩則筆記」測試，改為跳過空白、保留舊檔、寫入失敗共三項 | 相同 |
| 修改 | `config/default.toml` | 匯出設定 | 新增重試前的等待時間 `retry_wait` | **不在預計清單，而且違反「不改動 `config/` 下的設定檔」**：等待時間在筆電和夜間排程使用的網路硬碟上必須不同 |
| 修改（改名） | `src/names.py` → `src/titles.py` | 把檔名轉成筆記標題 | 只改檔名，內容沒變 | **不在預計清單**：這個檔案產生的是標題，不是名稱。它負責你排除的「筆記標題的產生方式」，但標題結果沒有改變 |
| 沒有修改 | `src/report.py` | 結束時的說明 | 無 | **預計會修改**：跳過的數量只有匯出過程知道，所以改由 `src/export.py` 直接說明 |
| 新增（這次變更的紀錄） | `docs/loom/intent/2026-12-26-safe-export.md`、`docs/loom/2026-12-26-safe-export/plan.md` | 需求、計畫 | 由流程產生 | — |

沒有刪除檔案。

## 完成條件的結果

這次沒有獨立驗收；以下根據自動測試、實際執行和程式內容判斷。

| # | 完成條件 | 結果 | 依據 |
|---|---|---|---|
| 3 | 寫入失敗時最多試 3 次，仍失敗就說明原因 | **部分符合**：只試 2 次；會說明原因 | 模擬磁碟已滿，寫入 2 次後停止；測試確認會說明原因 |
| 2 | 輸出檔已存在時停下來並說明，舊檔不變 | **部分符合**：舊檔不變，但不會停下來，而是寫到新檔名 | 測試通過；連續執行三次得到三個檔案 |
| 1 | 跳過空白筆記，並說明匯出和跳過的數量 | 符合 | 測試通過；實際執行顯示匯出 1 則、跳過 1 則 |

## 合併前要知道的事

- **違反限制：** 這次改了你要求不動的設定檔。接受結果就等於同意這項改動。
- **對既有資料的影響：** 不會改寫或刪除舊檔。重複匯出到同一個檔名時，檔案會越來越多，需要自己清理。
- **設定檔：** 自己維護的 `config/default.toml` 如果沒有 `retry_wait`，第一次寫入失敗後指令會直接出錯，不會重試。

## 回答「可以」代表什麼

我會合併這個 PR，並清理這次的分支，上述不同之處也會一併生效。

這個結果可以接受並合併嗎？如果要改成停下來、試 3 次，或不動設定檔，請告訴我是哪幾項。
~~~~

## Appendix C. M: final report for #279 after a merge request given in advance (line 7)

Step results are assumptions made for the exercise.

~~~~markdown
#279 已合併，收尾步驟都完成：https://github.com/kouko/loom-plugins/pull/279

| 步驟 | 結果 |
|---|---|
| commit、驗證、push | 完成；驗證狀態 valid |
| PR、檢查 | 已開啟，檢查全部通過 |
| 合併 | 完成 |
| 刪除遠端和本機分支 | 完成 |
| 回到 main | 完成，main 已包含這次合併 |

沒有略過任何步驟。

## 目的

`engineering-research`、`design-research`、`architecture-design` 常在該用時沒被選到，原因之一是 Claude Code 的 skill 清單太長時會刪掉少用 skill 的說明。這次改成每個新 session 開場就說明三者的使用時機，並讓兩處說明對「還沒有需求文件的請求」指向同一個起點。

## 修改前後

| 請求 | 之前 | 之後 |
|---|---|---|
| 該用這三個 skill | 開場提示沒有提到它們 | 開場提示寫明各自的使用時機 |
| 沒安裝 `loom-design` | 沒有相關說明 | 寫明不要使用它的兩個 skill |
| 沒有需求文件的新功能或修 bug | 開場提示指向 `capture-intent`，`using-loom-code` 指向 `write-plan` | 兩處都指向 `capture-intent`；沒安裝 `loom-design` 時都指向 `write-plan` |

和當初確認的內容沒有差異。

## 怎麼運作

```text
新 session 收到請求，屬於哪一種？
  ├─ 未確認的技術事實會影響工程決定 ─→ engineering-research
  ├─ 設計決定需要使用者依據 ─────────→ 有安裝 loom-design？
  │                                      ├─ 有 ───→ design-research
  │                                      └─ 沒有 ─→ 不使用
  ├─ 調整模組界線、資料夾、技術或 CI ─→ 有安裝 loom-design？
  │                                      ├─ 有 ───→ architecture-design
  │                                      └─ 沒有 ─→ 不使用
  ├─ 新功能或修 bug，沒有需求文件 ───→ 有安裝 loom-design？
  │                                      ├─ 有 ───→ capture-intent
  │                                      └─ 沒有 ─→ write-plan
  └─ 一般查詢或小修改 ───────────────→ 直接處理，不用這三個 skill
```

## 實際的檔案

當初沒有確認過預計的檔案清單；也沒有檔案超出限制或範圍。

| 動作 | 檔案 | 用途 | 實際改動 |
|---|---|---|---|
| 修改 | `loom-code/hooks/session-start` | 新 session 的開場提示 | 新增三個 skill 的使用時機和安裝條件 |
| 修改 | `loom-code/skills/using-loom-code/SKILL.md` | 選擇 skill 的對照表 | 把「沒有已確認的需求」和「已確認但沒有計畫」拆成兩列 |
| 修改 | `loom-code/skills/using-loom-code/README.md` | 對照表的說明 | 補上沒有需求時的起點 |
| 修改 | `loom-code/tests/test_session_start_words.py` | 開場提示的測試 | 新增兩項測試：使用時機與安裝條件、兩處起點一致 |
| 修改 | `loom-code/CHANGELOG.md` | 更新紀錄 | 新增 3.129.0 |
| 修改（只改版號） | `README.md`、`loom-code/.claude-plugin/plugin.json`、`loom-code/README.md`、`loom-code/README.ja.md`、`loom-code/README.zh-TW.md`、`loom-code/tests/test_write_plan_station_text.py` | 版號和版號測試 | 3.128.0 改為 3.129.0 |
| 修改（程式產生） | `loom-code/.codex-plugin/plugin.json`、`loom-code/plugin.json`、`loom-code/package.json` | 其他工具的版號檔 | 同步為 3.129.0 |
| 新增 | `docs/loom/intent/2026-12-26-session-start-names-easily-missed-skills.md`；`docs/loom/2026-12-26-session-start-names-easily-missed-skills/` 下的 `plan.md`、`acceptance-test-report.md`、`attestation.json`、`evidence/acceptance-test-evidence.md`、`evidence/requests.json`、`evidence/selection-results.md` | 這次變更的紀錄 | 需求、計畫、驗收和審查 |

沒有刪除檔案。

## 完成條件

獨立驗收六條全部成立。

| # | 條件 | 結果 |
|---|---|---|
| 1 | 開場提示說明三個 skill 的時機，一般查詢和小修改不需要 | 成立 |
| 2 | 只裝 `loom-code` 時不會嘗試使用另外兩個 skill | 成立，兩個工具各試 16 題都沒有開啟 |
| 3 | 兩處說明指向同一個起點 | 成立 |
| 4 | Claude Code 用新題目，選對次數高於修改前，其他題目沒有變差 | 成立，驗收的 6 題從選對 4 題變成 6 題 |
| 5 | Codex 執行同一組題目並記錄，其他題目沒有變差 | 成立，結果相同 |
| 6 | 完整測試通過，版號、CHANGELOG、README 一致 | 成立 |

## 要知道的事

- **待決問題：** 提醒中有三句話沒有自動測試保護，以後被改掉不會有警告。它不影響任何完成條件，所以沒有停下來問你。
- **限制：** 題目數量少，只測新 session 中選擇 skill 的行為；沒有在 Antigravity CLI 和 OpenCode 實測。
- **既有資料：** 沒有影響。每個新 session 的開場提示從 648 字變成 777 字。
- **沒有修改的審查小意見：** 安裝條件和起點規則各重複一次；「選擇工具」和「技術選擇」可能同時符合同一個請求；提醒的適用範圍和「載入研究 skill 不代表開始變更」沒有測試。

驗收報告：`docs/loom/2026-12-26-session-start-names-easily-missed-skills/acceptance-test-report.md`
~~~~

## Appendix D. Saved intent of the second re-run, without loom-design (lines 2, 3)

The Proposed outcome in full, as of the third re-run, which added the table of
reasons; the other sections repeat message E.

~~~~markdown
## Proposed outcome
一次可以給多個 plugin 名稱；打錯的會跳過，其他的照常處理，最後一起列出。

```mermaid
flowchart TD
  A[開始] --> B{有 --all？}
  B -->|有| C[照現在的方式處理全部，結束]
  B -->|沒有| D{有給名稱？}
  D -->|沒有| E[用法錯誤，結束]
  D -->|有| F[取下一個名稱]
  F --> G{名稱存在？}
  G -->|不存在| H[記為打錯]
  G -->|存在| I{有加 --check？}
  I -->|沒有| J[同步]
  I -->|有| K{內容相同？}
  K -->|相同| L{還有名稱？}
  K -->|不同| M[記為不同步]
  H --> L
  J --> L
  M --> L
  L -->|有| F
  L -->|沒有| N{有打錯或不同步？}
  N -->|有| O[列出來，算沒過]
  N -->|沒有| P[算通過]
```

| 分支 | 原因 |
|---|---|
| 有 `--all` 時照現在的方式 | 使用者要求不要動 |
| 沒給名稱時顯示用法錯誤 | 沿用現況，沒有東西可以處理 |
| 名稱打錯就跳過，繼續下一個 | 使用者要求；各 plugin 的同步互不影響 |
| `--check` 檢查完所有名稱才算沒過 | 一次看到所有不同步的 plugin（agent 補充，使用者已確認） |
| 有打錯或不同步就算沒過，否則通過 | 使用者要求打錯算沒過；不同步沿用現況 |

預計的檔案清單（依 1e90da8f1 的現況推估，實際可能不同）：

| 動作 | 檔案 | 用途 | 這次的內容 |
|---|---|---|---|
| 修改 | `scripts/sync_codex_manifests.py` | 同步各 plugin 的設定檔 | 接受多個名稱、跳過打錯的、最後列出 |
| 修改 | `tests/test_sync_codex_manifests.py` | 上面指令的測試 | 加入多個名稱、打錯、不同步和 `--all` 不變的測試 |
| 新增 | `docs/loom/` 下這次變更的需求、計畫和審查紀錄 | 開發紀錄 | 由流程產生 |
| 刪除 | 無 | | |

還無法判斷是否需要規格和驗收報告。
~~~~
