# Match Markdown comments and refuse unknown reviewer defaults — acceptance test evidence

Tried on 2026-12-29, in a clean copy of the project at b7012ebee. Two independent testers split the lines (1-3 and 4-7).

Tested commit: b7012ebeeba800424e933b571d1188e8227f5b31. Comparison base: 48e312560ef9ba219f185b8bf3a71b5a6897d2e2. Both were fresh clones and stayed clean. Tried on 2026-12-29.

Setup: the shipped `loom-code/scripts/loom_checker.py` was run as a subprocess from each clone against scratch git repositories, under `uv run --isolated --with-requirements requirements-package-tests.lock python`. It loaded and ran without extra steps. No repository test was run for these lines; every result below is from the tester's own inputs.

## 1. 註解開頭符號出現在句子中間、清單項目或表格裡時，不論有沒有反引號，下面的標題和計畫裡選定的外部審查都讀得到；在行首時，註解裡的標題仍不算數；以 HTML 標籤開頭的行也維持現有結果。
- How I tried it: `pr-floor --body-file <body> --base <sha> --head <sha>` on nine-heading PR bodies whose Implementation section held the marker; `reviewer-count <change-id>` on plans whose Risks held `user-decided — second-vendor selection-confirmed: codex` (2 = selection read, 1 = not read); an in-process comparison of the headings read by base and head; GitHub's public `/markdown` renderer on neutral sample text.
- What came back, PR body (exit 0 = accepted):

| Marker position | base | head |
|---|---|---|
| sentence, bullet, bullet start, nested bullet, checkbox, table (with and without outer pipes), quote, Chinese sentence, autolink line, CRLF line, second opener after a closed comment, mismatched backticks; all without a closed code span | 1 | 0 |
| sentence, numbered item, table; in backticks | 0 | 0 |
| line start, unclosed; also after 3 spaces | 1 | 1, `heading "Behaviour change" is missing` |
| `<summary>notes <!-- open</summary>`; ``<div>`<!--` text</div>`` | 1 | 1, same message |
| `## Decisions` present only inside a line-start comment | 1 | 1, `heading "Decisions" is missing` |

- What came back, plan selection (marker either before `## Risks` or inside it, same result):

| Marker position | base | head |
|---|---|---|
| sentence, list item, list item start, table; bare | 1 | 2 |
| sentence, table; in backticks | 2 | 2 |
| line start unclosed; `<p>hidden <!-- from here</p>` | 1 | 1 |
| selection only inside a line-start comment | 1 | 1 |
| selection in the intent's Constraints after a list item with a bare marker | 1 | 2 |

- "As now": 2197 generated bodies (every 3-line mix of 13 lines: line-start openers, tags, closed comments, closers, a fence, headings, plain text) gave 0 heading differences between base and head.
- Difference from GitHub, newly introduced: for `- <!-- here`, a nested `- <!-- b`, `> <!-- x`, and `<!-- note` / `ends --> then <!-- again`, GitHub's renderer returned no later heading, for example `'<ul>\n<li>\n</li></ul>'`. Head reads the later `## After`; base did not. A mid-item or table-cell marker is shown by GitHub, and head agrees. The Acceptance line asks for list items to leave later headings readable, so the verdict stands.
- Difference from GitHub, older: `<b>x</b> <!-- y` then `## After`; GitHub shows the heading, base and head both skip it.
- Evidence: captured output of the commands above; `loom-code/scripts/loom_checker/rule_checks/publish.py`, `_visible_part`.

## 2. 外部審查寫成 `agy` 時，在專案設定和單次變更的紀錄裡都等於 `google`；審查結果不是 Google 的模型時，無法結案。
- How I tried it: `reviewer-count`, `finalize-review --input <file> --check` and the real `finalize-review --input <file>`, with an in-house verdict plus one outside verdict. The verdicts and runner results were handwritten inputs, with no outside model called; the line is about what the closing step accepts.
- What came back, reviewer count:

| Where it is written | base | head |
|---|---|---|
| settings `agy` | 1 (silently ignored) | 2 |
| settings `google` | 2 | 2 |
| plan `agy`; intent `agy` without a plan | exit 2, unknown outside reviewer | 2 |
| plan `google` | 2 | 2 |

- What came back, real `finalize-review` on head; identical for settings `agy`, settings `google`, plan `agy`, plan `google` and intent `agy`:

| Outside review supplied | exit | attestation written |
|---|---|---|
| vendor google, model gemini-3-pro, executor agy | 0 | yes |
| vendor anthropic, model claude-sonnet-5, executor agy | 1, `selected outside vendor has no reviewer verdict` | no |
| vendor openai, model gpt-6 | 1, same message | no |
| vendor `agy`, model gemini-3-pro | 1, same message | no |
| vendor google, model claude-sonnet-5 (mislabelled) | 1, `receipt has an impossible model profile` | no |

- `--check` refused the wrong-vendor rows too. It accepted the mislabelled row, because it checks the planned reviewers and not returned results; the real run refused it.
- Settings `agy` with plan `none` cancelled the outside review as before (count 1).
- Evidence: captured output of the commands above.

## 3. 專案設定的固定外部審查是認不得的內容時，開始規劃時的檢查和審查前的人數計算都會拒絕，並列出可用的值；`suggest`、`ask` 和可用名稱不受影響，理由用破折號或減號接都有效。
- How I tried it: one scratch repository per settings value, then `standing <intent>` (the command write-plan step 2 runs) and `reviewer-count <change-id>`, on base and head.
- Refused on head by both (standing exit 1, count exit 2): `gpt — fixed`, `Codex — x`, `AGY - x`, `antigravity`, `codex, gemini`, a value in backticks, an empty value, `codex: fast`, `codex reason without separator`, `Suggest`, `yes`. On base `standing` accepted every one and the count was 1. Message:

  `BLOCK standing.second-vendor-valid: docs/loom/KICKOFF-DEFAULTS.md sets `second-vendor` to an unknown value 'gpt'. Use suggest, ask, or one of: agy, anthropic, claude, codex, gemini, google, openai.`

- `none` keeps its own message pointing to `suggest`; base refused it only in `standing`, head refuses it in both.
- An unknown default is refused even when the plan picks `codex` or `none` for the change.
- Accepted on head: `suggest` and `ask` with a dash or hyphen reason (count 1, same as base); all seven names, each bare, with ` — reason (date)`, with ` - reason` and with `(date)` (count 2). On base the hyphen and date-only forms counted 1. En dash and `--` are accepted too.
- Spacing: `codex—理由`, `codex——理由` and `codex -reason` (no space before, or none after a hyphen) are refused with the value list; the message does not mention the space. Base ignored them silently.
- Both shipped settings templates, this repository's own settings, a settings file without the line and a missing settings file all pass `standing`.
- Existing data: head's reader, read-only, over the seven settings files found under the user's GitHub folder refused none (one fixes openai, six fix nothing).
- Evidence: captured output of the commands above.

Setup (lines 4-7): fresh `git clone` of the worktree, checked out at b7012ebee, Darwin 27.3.0. The shipped launcher `loom-code/scripts/loom-python` ran from the clone without further setup. The full package suite was not run.

Test run shared by lines 4-7: `uv run --isolated --with-requirements requirements-package-tests.lock python -m pytest -q -p no:cacheprovider` on the four tests named below. Result: `4 passed in 10.84s`. The clone stayed clean.

## 4. 結果訊息的規則寫明：合併前逐項列出沒有測試的改動程式；變更前就有的缺陷最多列三項，其餘寫出數量；沒有就不寫。
- How I tried it: ran `test_ship_station_text.py::test_before_merging_lists_untested_code_and_older_problems`, and read the rule with every file that uses it. This is an agent rule; no merge was carried out.
- What came back: the test passed. `loom-code/skills/ship/references/result-message.md:80-90` says to list "every item under "Changed code that no test runs""; "at most the three most important items under "Problems that were there before this change", then how many more the report lists, if any"; "Omit either list when its section reports nothing. The lists add no stop and no question."; and, for a merge accepted in advance, "the final report after the merge carries both lists instead".
- Contradiction check: `close-out.md` gives parts 2 to 7 in the final report, which includes part 7, and gathers them before land removes the branch. `land.md` composes the acceptance question by the same format. Both section names match headings in `acceptance-test-report.md`. With no report, `closing-review/references/acceptance.md` already requires telling the user the same items in the conversation. No contradiction found.
- Evidence: the named test and the file lines above.

## 5. 規則寫明：實作中途追加的需求經確認後，更新後的需求要單獨提交，並寫出標題格式。
- How I tried it: ran `test_build_mechanical_checks.py::test_changed_intent_is_committed_alone_under_the_confirmed_subject`; then followed `loom-code/skills/build/SKILL.md:41-48` literally in a scratch repository (step D of the script under line 6): changed the requirement, recomputed the pin with the printed pipeline, committed only the intent with the stated subject and the `needs-design:` line in the body, then committed the code.
- What came back: the test passed. The rule says "must commit the updated intent on its own, as the commit's only file" with "the subject `docs(loom): intent <change-id> confirmed`". Step D: `finalize-review --check` exit 0, and `loom-python --repair intent <intent>` exit 0.
- Contradiction check: `write-plan/references/confirm-intent.md` and the capture-intent skill give the same subject, pin pipeline and body line.
- Evidence: the named test; `try6-new.log`, steps D and D2.

## 6. 缺少這筆確認紀錄時，派出 reviewer 之前的預先檢查就會拒絕。
- How I tried it: ran `test_selection_finalize.py::test_unrecorded_reconfirmation_is_refused_before_any_execution`; then ran the shipped `loom-python --repair finalize-review <change-id> --check --input <planned-json>` in a scratch git repository whose package suite and adversarial program each write a marker file when they run. The planned input held two reviewers without verdicts, as the review procedure writes it before dispatch.
- What came back (the marker file never appeared, so no program ran in any step):

| Step | At b7012ebee | At base 48e312560 |
|---|---|---|
| A. unchanged confirmation | exit 0, input valid | exit 0 |
| B. requirement changed, committed with the code under another subject, `--check` | exit 1, `BLOCK intake.intent-version` | exit 0 (missed) |
| B2. same, without `--check` | exit 1, `BLOCK intake.intent-version` | exit 1, `finalize.verdicts` only |
| C1. printed step: confirmed text committed back | exit 0 | exit 0 |
| C2. printed steps: pin renewed, intent alone, printed subject, `needs-design:` in the body | exit 0 | exit 0 |
| E. right subject, pin not renewed | exit 1, `has an invalid intent pin` with the same recovery steps | exit 0 (missed) |

- Refusal text in step B: "the intent no longer matches confirmation commit d36a432 (confirmed 35b49e1, current bdf60ad); every Acceptance line may be affected; re-confirm the intent before closing review: after the user confirms, renew the intent's pin (recompute it with `grep -v ... | git hash-object --stdin`), then commit the updated intent alone with the subject `docs(loom): intent 2026-12-29-greeting confirmed` and its `needs-design:` line in the body; if the update is already committed under another subject, first commit the previously confirmed text back".
- `closing-review/references/reviewer-dispatch.md` runs this command before dispatch and says "Dispatch nobody until it exits 0".
- Older gap (step G): when no commit ever used the confirmation subject, a changed and re-pinned requirement passes `--check` (exit 0) at both b7012ebee and 48e312560.
- Evidence: the named test; `try6.py`, `try6-nocanon.py`, `try6-new.log` and `try6-base.log`, in the testers' temporary folder.

## 7. 修正後的步驟在兩份規則裡一致：先重跑既有案例，再攻擊修正。
- How I tried it: ran `test_adversary_protocol.py::test_cases_rerun_before_a_fix_is_attacked`, compared the two rule files, and searched all loom-code skills and agents for "attack", "re-run", "rerun" and adversary dispatch.
- What came back: the test passed. `build/references/fix.md:16-18`: "commit, re-run the existing adversarial programs and kept cases until they pass, attack the fix when the next section requires it, then run the complete package suite". `build/references/integration.md:10-13`: "on a repeat after a fix, first re-run the committed adversarial programs and kept cases until they pass, and only then attack"; its step 4 is the package suite, so the later order agrees too.
- Contradiction check: `recovery.md` sends the adversary while a case still fails, but only to update a case that no longer fits a widened scope, not to attack a fix. No file states the opposite order.
- Evidence: the named test and the file lines above.

## Re-run on 2026-12-29, at 3f5ce135e

One tester, in a fresh clone checked out at 3f5ce135e3ccaf71e56254ae8424dff796a6aafa; the clone stayed clean. The shipped launcher `loom-code/scripts/loom-python` ran from it without extra setup. The fix range b7012ebee..3f5ce135e changes `loom-code/skills/write-plan/SKILL.md` (Step 2), `loom-code/tests/test_write_plan_second_vendor.py`, and this change's report and evidence. `git diff` over `loom-code/scripts` and the build, ship and closing-review skills is empty. The full package suite was not run.

- 1: carried over — the fix changes no checker code, so comment reading is identical.
- 2: carried over — the fix changes no checker code; Step 2 does not change what `agy` means, and the reference files that define it are unchanged.
- 3: re-tested — one scratch git repository per settings value, each with a docs-only change, then `loom-python --repair standing <intent>` (the Step 2 command) and `loom-python --repair reviewer-count <change-id>`.
  - Refused by both (standing exit 1, count exit 2): `mistral`, `GPT-6`, `Gemini`, `OpenAI (2026-12-29)`, `claude/codex`, `grok`, an empty value, `suggestt`, `ASK`. Message: `BLOCK standing.second-vendor-valid: docs/loom/KICKOFF-DEFAULTS.md sets `second-vendor` to an unknown value 'mistral'. Use suggest, ask, or one of: agy, anthropic, claude, codex, gemini, google, openai.` `none` was also refused by both, with its own message naming `suggest`.
  - Accepted by both (exit 0), each with ` — reason (date)` and with ` - reason`: `suggest` and `ask` (count 1); `agy`, `anthropic`, `claude`, `codex`, `gemini`, `google`, `openai` (count 2).
  - Step 2 followed literally (stop, correct the line to a listed value, re-run):

    | Setting | Corrected to | standing before / after |
    |---|---|---|
    | `Codex — fixed` | `codex` | 1 / 0 |
    | `AGY - fixed` | `agy` | 1 / 0 |
    | `gpt — fixed` | `openai` | 1 / 0 |
    | empty | `gemini` | 1 / 0 |
    | `none — solo` | `suggest` | 1 / 0 |
    | `gpt` line, then a `Claude` line | `openai`, then `claude` | 1 / 1 after the first line, 0 after the second |

    For `gpt` and the empty value Step 2 says to ask the user; the tester chose the answer, so no agent was observed asking. After each correction was committed, `reviewer-count` exited 0. While uncommitted, it refused the unclean tree, as it does for any uncommitted file.
  - Count after a correction: a committed edit to the settings file is not a low-risk path, so it alone makes the count 2. `none` corrected to `suggest` on the change's branch gave 2, and so did an unrelated note added under an unchanged `suggest`; `suggest` corrected on the main branch first gave 1. The fix did not touch this code.
  - Test: `test_write_plan_second_vendor.py::test_unusable_default_blocks_planning_until_corrected`, `1 passed`. It guards the text of Step 2.
  - Trial script: the first version used a change containing code, where every count is 2, and wrongly expected a count from an uncommitted tree. The results above are from the corrected version. Its one remaining mismatch was the `none` to `suggest` count explained above.
- 4: carried over — `ship/references/result-message.md` and the files that use it are unchanged.
- 5: carried over — `build/SKILL.md` is unchanged.
- 6: carried over — the pre-dispatch check and its dispatch instructions are unchanged.
- 7: carried over — `build/references/fix.md` and `integration.md` are unchanged.

## Re-run on 2026-12-30, at 792211584

One tester, in a fresh `git clone` at 7922115845cb7337187b4f0c1b85663f085aa783 (Linux, run as root); the clone stayed clean. The shipped launcher `loom-code/scripts/loom-python` ran from it without extra setup. The branch had merged origin/main (#296 and #297), so the range checked is 3f5ce135e..792211584.

- What the merge changed: `git diff --stat` over `loom-code/scripts/loom_checker`, `loom-code/skills/ship`, `build/SKILL.md`, `build/references/fix.md`, `integration.md` and `recovery.md`, `write-plan/SKILL.md`, `write-plan/references/second-vendor-*`, and `closing-review/references/reviewer-dispatch.md`, `finalization.md` and `refusal.md` is empty. The merge rewrote `acceptance.md`, `fixes.md`, `acceptance-test-report.md`, `acceptance-tester.md`, and parts of `implementer.md`, `confirm-intent.md` and the capture-intent skill. Its only shipped program change is `dispatch_profile.py`, from #296. Against the previous branch tip, the files this change edits differ only in version strings, the changelog and the version pin. All loom-code manifests and READMEs read 3.141.0.
- Tests: `uv run --isolated --with-requirements requirements-package-tests.lock python -m pytest -q -p no:cacheprovider` on ten loom-code test files (`test_ship_station_text`, `test_build_mechanical_checks`, `test_adversary_protocol`, `test_selection_finalize`, `test_write_plan_second_vendor`, `test_loom_checker_standing`, `test_write_plan_station_text`, `test_engineering_quality_contract`, `test_acceptance_test_report_shape`, `test_loom_publish`): `344 passed in 234.93s`. The four tests named under 4 to 7 were also run by name: `4 passed`. The full package suite was not run.
- Trial for 5 and 6: a new scratch repository whose suite command writes a marker file, driven through `loom-python --repair finalize-review <change-id> --check --input <file>`. Each step used two inputs: the empty one `acceptance.md` prescribes for its question, and a planned one with two reviewers. The scratch repository had no acceptance report or adversarial record, so every step also listed those blocks and exited 1; the column shows whether the confirmation block was among them. The marker file never appeared.

  | Step | `BLOCK intake.intent-version` (both inputs) |
  |---|---|
  | A. confirmed intent unchanged | absent |
  | B. requirement added, pin renewed, committed with the code under another subject | present, with the recovery steps |
  | C. recovery as the message says: old text back, then the update alone under the printed subject | absent |
  | D. a further requirement added by the Build rule from the start | absent |

- 1: carried over — no checker code changed, so comment reading is identical; `test_loom_publish.py` passes.
- 2: carried over — no checker code changed, and the reference files that define `agy` are unchanged.
- 3: carried over — neither the two checks nor Step 2 of `write-plan/SKILL.md` changed; the standing and second-vendor test files pass.
- 4: re-tested — `test_before_merging_lists_untested_code_and_older_problems` passes; `ship/references/result-message.md:80-90` still states all three parts and the advance-acceptance case. Compared with the rewritten files: the template keeps both headings, "Changed code that no test runs" and "Problems that were there before this change", word for word. `acceptance.md` "After review" still adds every older defect and every untested program to the report, so the message has its source; with no report it tells the user before Ship. The tester's new rule that an older defect made worse by the change is a finding only moves such a defect out of the older list; template and tester agree on it. No contradiction found. No merge was carried out.
- 5: re-tested — `test_changed_intent_is_committed_alone_under_the_confirmed_subject` passes; `build/SKILL.md:41-48` followed literally in step D: one file in the commit, and `loom-python --repair intent <intent>` exit 0. The rewritten `confirm-intent.md` and capture-intent skill keep the same subject, pin pipeline and body line; their new text only covers sample sizes in Acceptance.
- 6: re-tested — `test_unrecorded_reconfirmation_is_refused_before_any_execution` passes, including exit 0 for the unchanged and the recovered intent; steps A to C above agree. `reviewer-dispatch.md` still says "Dispatch nobody until it exits 0". The rewritten `acceptance.md` reads only some `finalize.*` results from its own earlier call, so it does not act on this block, but that call dispatches no reviewer and the dispatch check still refuses.
- 7: re-tested — `test_cases_rerun_before_a_fix_is_attacked` passes; `build/references/fix.md:16-18` and `integration.md:10-13` still agree. The rewritten `acceptance.md` ("Send all of it to Build as one fix round, re-test") and `fixes.md` ("After the fix, §3 applies again") hand fixes to Build and state only that acceptance is re-tested afterwards, and `closing-review/SKILL.md` §2 orders no attack. A search of all loom-code skills and agents for "attack" and "re-run" found no opposite order.
- User decision: on 2026-12-30 kouko chose that the agent stops and asks when the reviewer setting is unclear, which settles the open question of the earlier report. `write-plan/SKILL.md` Step 2 already says so. The tester was told this decision and did not observe an agent asking.
