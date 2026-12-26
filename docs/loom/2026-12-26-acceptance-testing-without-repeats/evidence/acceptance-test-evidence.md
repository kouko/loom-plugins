# Acceptance testing without repeated work — acceptance test evidence

Tried on 2026-12-26, in a clean copy of the project at 1825d26bb.

## Setup check
- How I tried it: `git clone --no-hardlinks <repo> copy`; `git rev-parse --short HEAD`; then the README's Claude Code install with the clone as marketplace and an empty `CLAUDE_CONFIG_DIR`: `claude plugin marketplace add <copy>`, `claude plugin install loom-code@loom`, `claude plugin list`; `cmp` of the two installed guidance files against the copy.
- What came back: `1825d26bb`; `Successfully installed plugin: loom-code@loom (scope: user)`; `Version: 3.130.0`, `Status: enabled`; both installed files identical to the copy.
- Not done: the GitHub marketplace URL and the Codex, Antigravity CLI and OpenCode installs were not tried.

Tests run for lines 1, 2, 3 and 5 (one shared run, from the clone, in a virtual environment built from `requirements-package-tests.lock`):

    python -m pytest -q loom-code/tests/test_acceptance_test_report_shape.py loom-code/tests/test_simplified_station_text.py loom-code/tests/test_engineering_quality_contract.py -v
    57 passed in 0.22s

The complete suite was not run here. Its command is `python scripts/run_package_tests.py --loom-family -q`.

Method for lines 1, 2, 3 and 5: the tests pin sentences, so I also read `loom-code/agents/acceptance-tester.md` and section 3 in `loom-code/skills/closing-review/references/acceptance.md` from top to bottom ("tester file" and "station file" below).

## 1. 驗收指引要求測試者先確認自動測試是否涵蓋整條條件：完全涵蓋時只跑那些測試；只涵蓋一部分時，只對缺少的部分實際操作；沒有涵蓋時照常實際操作。
- How I tried it: `test_acceptance_rows_reuse_covering_tests_and_shared_operations` (passed), plus the full reading.
- What came back, tester file step 4:
  - check first: "Before you try a row, read the tests that may cover it and compare them with every part the row names."
  - all covered: "run only those tests, and do not check the same thing again by hand or with a script."
  - some covered: "run the tests for those parts, and try only the uncovered parts as a user would."
  - none covered: "try the whole row as a user would."
- Contradictions looked for: step 3 "re-test each one in full" now says a passing test that covers a surface counts; step 7 says "Try each row the way step 4 settled"; the station file points to steps 3 and 4. None contradicts step 4.
- Evidence: the named test; the agent in section 4 used all three branches without being told about them.
- Left open by the text: "none run is `not verified`" does not say what a mix of passed and skipped tests means (raised by the agent in section 4).

## 2. 驗收指引要求多個項目都需要的同一個操作只做一次，其他項目引用同一份結果；項目分給不同測試者時也適用。
- How I tried it: the same named test (passed), the full reading, and a replay of the damaged-file case with a fresh agent.
- What came back from reading:
  - one tester: "When several rows need the same operation, do it once per run. Judge its result separately for each row, against what that row expects."; "a later row's section names the row whose section holds the shared result."
  - several testers: "name one of those testers to do it and give it the text of every row that needs it"; "Tell the other testers which operation to leave out."
  - No contradiction found in these rules.
- Replay set-up: a fresh general-purpose agent got only the two changed files and the case: row 1 "with a damaged data file the app starts"; row 2 "the error message names the damaged file"; tester A has row 1 and is named for the shared operation; tester B has row 2; no tests cover either; output `error: could not load notes`, and the app starts. It was not told which verdict was expected. Its log shows it read only those two files.
- Result: row 1 `works`, row 2 `fails`. Row 2 did not come out `works`.
- Found by reading, not tried: if tester B returns `works` for the remainder of a row and the named tester forgets its entry for that row, the `not verified` rule speaks of "a tester assigned to a row", and it is unclear whether that includes the named tester. The row could then be published as `works`.

The agent's whole answer:

> **1. What the station tells them**
> - **Tester A:** row 1 is yours. Perform "damage the data file and start the app" once. It gets the text of both rows and also returns an entry for row 2, judged only against what row 2 expects from the operation.
> - **Tester B:** row 2 is yours, but leave that operation out.
> - **Both:** whether `package-tests` or `finalize-review` is skipped, and any dismissed findings of severity `important` or worse. They return results or write to a distinct temporary file, not the canonical files.
> 
> **2. What each returns**
> 
> Tester A:
> 
> | Row | Verdict | Evidence |
> |---|---|---|
> | 1 | `works` | Damaged the data file and started the app; it started, printing `error: could not load notes` |
> | 2 | `fails` | Same operation (shared result in row 1's section): the message was `error: could not load notes`, which names no file |
> 
> Tester B returns no entry. It says it left out the operation and that nothing in row 2 remained to judge.
> 
> **3. What the assembler publishes**
> - **Row 1: `works`**, with A's evidence.
> - **Row 2: `fails`**, with A's evidence. It is the only entry, so there is no lowest-verdict merge. B's word prevents the `not verified` default, which a `fails` entry would override anyway.
> 
> Sentences relied on:
> - "It judges its own rows whole; for each of the others it returns a normal acceptance entry (verdict and evidence), judged only against what that row expects from the operation."
> - "Judge its result separately for each row, against what that row expects."
> - "when nothing is left, return no entry for that row and say so."
> - "when the orchestrator assembles, it transcribes per-line verdicts and evidence verbatim without altering verdicts."
> - "If a tester assigned to a row returns neither an entry for it nor word that nothing was left to judge, the row is `not verified`, unless another entry is `fails`."
> 
> **4. Unclear or guessed**
> 
> The verdicts followed from the text, with one assumption: "notes" is not the damaged file's name. If the file is actually called `notes`, row 2 needs another look.
> 
> Smaller gaps, none affecting the outcome:
> - B's dispatch is pointless here, since the operation is all of row 2. The guidance never says to skip such a tester or give both rows to A.
> - The return format has no field for "nothing was left to judge", so B must say it in free text.
> - The tester file says to walk every Acceptance line and write the canonical report. The station's split instructions override this for parallel testers, but the tester file doesn't say so.
> - Whether A should also file a finding for the row 2 failure, and at what severity, is not stated.

## 3. 每條驗收條件和每個操作流程在驗收報告中仍各有自己的一列、結果和證據。
- How I tried it: `test_template_has_one_row_per_criterion_and_evidence_file_path`, `test_evidence_file_shape_is_given_and_is_plain_markdown` and the named test in section 1 (all passed), plus the full reading of both files and the report template.
- What came back:
  - tester file step 4: "Each row still has its own report row, verdict and evidence section".
  - template: "One row per Acceptance line; for a product change, one further row per UI flow in the spec"; evidence file: "one section per row of the report, under the same number".
  - "when nothing is left, return no entry for that row" does not lose the row: the named tester returns "a normal acceptance entry (verdict and evidence)" for it, and a row with neither is `not verified`, not dropped.
- Evidence: in the replay in section 2 tester B returned no entry, and both rows were still published, each with its own verdict and evidence.

## 4. 把 ekotoba 這次的 5 條驗收條件和 2 個操作流程交給沒看過這次討論的 agent，依新指引安排時，重疊的操作各只安排一次，而且 7 個項目都沒有遺漏。
- How I tried it: one fresh general-purpose agent got copies of the two changed files, ekotoba's intent, the "UI flows" section of its spec, and read access to that repository's `tests/`. It was asked which tester takes which rows, which operations are shared and who does each, and for each row which tests cover it and what is tried by hand. It was not told what we hoped to see. Its log shows it opened only those files and `tests/`, and ran nothing there. I then checked the arrangement against the tests; all 22 tests I looked up by name exist.
- All 7 items present: line 1 (A), 2 (A), 3 (B), 4 (C), 5 (B), flow "by command" (C), flow "in chat" (D). The agent also made "Paths", a subsection of the UI flows, an eighth row.
- Each overlapping operation:

| Operation | Where it is arranged | Same check twice? |
|---|---|---|
| Look up 長焦 | A: `test_camera_or_scheme_word_is_found_by_name` (is it found). C, by hand: `ekotoba search 長焦` with the network blocked and timed, then `show`. D: the question in chat | No. C covers offline use and time, which that test does not; D covers the agent's reply |
| Look up 三角配色 | A: the same test. C: opens cited pages for triadic (line 4). D: the question in chat | No. A's manual searches leave 三角配色 out because the test covers it |
| Damaged or missing data file | C: `test_damaged_dataset_names_file_and_recovery` for `search` on a damaged file; by hand, a missing file with `search`, `show`, `sources` and a damaged file with `show`. D: the question in chat against a missing and a damaged copy | No. C leaves out `search` on a damaged file because the test covers it; D covers the chat reply |
| Old ids unchanged | B: `test_entries_from_before_the_camera_words_keep_id_names_and_tag` | No. No script compares ids again, which was the repeat named in the intent |
| `test_every_name_of_the_word_list_is_held` | B, also returning entries for lines 1 and 2 | No. A is told to leave it out |
| `test_unverified_word_without_a_name_is_found_by_another` | C, also returning an entry for line 3 | No. B is told to leave it out |

- Limits of this verdict: "once" means once per thing being checked. The words 長焦 and 三角配色 are still typed or asked in more than one place, and C and D each prepare a missing and a damaged copy. The setup check is repeated by all four testers, because the guidance does not say otherwise. This is one trial with one agent.

The agent's whole answer:

> Nothing was run. All coverage below comes from reading the tests.
> 
> ## 1. Testers
> 
> I would dispatch four fresh `loom-code:acceptance-tester` agents in parallel. None of them has touched the change.
> 
> | Tester | Rows |
> |---|---|
> | A | Lines 1, 2 |
> | B | Lines 3, 5 |
> | C | Line 4, UI flow "by command", UI flow "Paths" |
> | D | UI flow "in chat" |
> 
> **Every brief says:**
> - `package-tests` and `finalize-review` both run, no finding was dismissed, and this is a first run.
> - Make your own clean worktree at the same HEAD, follow the README setup, and confirm `ekotoba` loads.
> - Never run the full suite.
> - Return your entries, or write them to your own temporary file, not to the two canonical files.
> 
> I assemble the report, copying verdicts verbatim. A row with several entries takes the lowest verdict. If Build's suite is still running, all files stay outside the repository until it passes.
> 
> Only C needs the source snapshots (`uv run python -m pipeline.maintain fetch`). The `cache` fixture **skips** tests when they are absent, as they may be in a clean worktree. A skip is not a pass: that part is then `not verified`.
> 
> ## 2. Shared operations
> 
> | Operation | Done by | Also returns an entry for | Others are told |
> |---|---|---|---|
> | `test_real_dataset.py::test_every_name_of_the_word_list_is_held` | B, for Line 3 | Lines 1, 2 | A: leave it out |
> | `test_real_dataset.py::test_unverified_word_without_a_name_is_found_by_another` | C, for Line 4 and Paths | Line 3 | B: leave it out |
> 
> B gets the text of Lines 1 and 2, and C gets the text of Line 3. A and B judge the rest of their rows and say what they left out. Within one tester, a shared operation runs once and is judged per row.
> 
> ## 3. Rows
> 
> Tests run as `uv run pytest tests/<file>::<name>`. R = `test_real_dataset.py`, I = `test_inputs.py`, S = `test_cli_search.py`, Y = `test_cli_styles.py`, D = `test_dataset.py`.
> 
> **Line 1 (A)**
> - **Tests:**
>   - R `test_camera_or_scheme_word_is_found_by_name`: 長焦 in three languages, 長曝光 in Chinese only, and five usual searches.
>   - R `test_each_camera_group_holds_words`: none of the eight groups is empty.
>   - From B: every listed name is held.
> - **By hand:** the tests do not show that usual words in each group are found in all three languages. Run `ekotoba search <word>` for:
>   - Exposure: 長時間露光, long exposure
>   - Lenses: 廣角鏡頭 / 広角レンズ / wide-angle lens
>   - Focus: 淺景深 / 被写界深度 / shallow depth of field
>   - Filters: 偏光鏡 / PLフィルター / polarizing filter
>   - Faults: 暗角 / 周辺減光 / vignetting
>   - Film: 交叉沖印 / クロスプロセス / cross processing
>   - Cameras: 針孔相機 / ピンホールカメラ / pinhole camera
>   - Techniques: 光繪 / ライトペインティング / light painting
>   - Also two common words per group of A's own choice, picked before opening the word list.
> 
>   A word with no sourced Chinese or Japanese name may be blank (Line 3).
> 
> **Line 2 (A)**
> - **Tests:** the same name test covers 分裂補色 in three languages, and 三角配色 and 青橙色調 in Chinese. B's entry covers held names.
> - **By hand:** search トライアド配色, triadic, teal and orange, and its Japanese name if `show` gives one. Then search 互補色 / 補色配色 / complementary, 類似色 / 類似色配色 / analogous, 單色配色 / monochromatic, and bleach bypass and sepia with their Chinese and Japanese names.
> 
> **Line 3 (B)**
> - **Tests:**
>   - R `test_every_row_of_the_chosen_lists_has_an_outcome`: every recorded row is added, held, or left out with a non-blank reason.
>   - R `test_no_outcome_contradicts_a_name_or_another_list`.
>   - The held-names test.
>   - From C: freelensing (no Chinese name) is found in English.
> - **By hand:** the tests cannot show that the recorded rows are the *whole* lists, or that the reasons are sound. In `docs/loom/2026-12-26-expand-camera-colour/research/list-review.jsonl`:
>   - Compare each of the five lists with its published source by count and about 10 sampled terms.
>   - Read about 10 `left-out` reasons per list and `search` those terms. Flag any that meets all four inclusion conditions.
>   - `show` five `added` words and check that their names have sources.
>   - Find an added word with no Japanese name. Search it in English, and confirm `show` prints `日文名稱：（無資料）`.
> 
> **Line 4 (C, snapshots needed)**
> - **Tests:**
>   - I `test_every_priority_camera_word_is_verified_or_explained`: 178 common words.
>   - I `test_priority_camera_word_with_unsupported_text_stays_unverified`.
>   - I `test_verified_camera_word_without_background_is_listed`.
>   - I `test_each_page_behind_a_verified_text_has_a_quote_or_a_reason`.
>   - R `test_real_rebuild_identical`: ties the rebuilt data in the first three to the shipped data.
>   - Y `test_style_shown_with_its_record_and_sources`: display of traits, background and sources.
>   - R `test_unverified_word_without_a_name_is_found_by_another`: the 未查證 mark on words outside the common set.
> - **By hand:**
>   - **`ekotoba show neon_palette`.** The second test *asserts* that this unverified common word does **not** show 未查證, while Line 4 says such words are marked. A pass there does not settle the row. C records what a user sees and judges it against the line.
>   - Open two cited pages each for telephoto lens and triadic, and compare them with the displayed passages. The tests only check stored marks.
>   - Read the reasons in `research/priority-outcomes.jsonl` as a user would. The tests only require them to be non-blank.
> 
> **Line 5 (B)**
> - **Tests:**
>   - R `test_entries_from_before_the_camera_words_keep_id_names_and_tag`: 10,995 entries, with two intended name removals.
>   - R `test_moved_name_finds_its_new_word`: 大遠景.
>   - R `test_entry_is_found_by_its_names`: a sample through search.
>   - R `test_held_word_is_not_added_twice`: allows four names with two senses.
> - **By hand:**
>   - `search 大特寫`, the other removed name, must still lead somewhere sensible.
>   - `show` both sides of the four exceptions (camcorder, square, ガラス越し, 鋸齒狀) and confirm the meanings differ.
>   - The duplicate test compares main names only. So run `search --all` on 散景, 魚眼, 景深 and five new words' synonyms, looking for two entries with one meaning.
> 
> **UI flow: by command (C)**
> - **Tests:**
>   - S `test_search_three_languages` and `test_trait_text_is_searched_at_the_level_of_descriptions`: line format, marks, exit 0.
>   - Y `test_style_shown_with_its_record_and_sources`: `show`.
>   - S `test_no_match`: message and exit 1.
>   - S `test_damaged_dataset_names_file_and_recovery`: `search` on a damaged file, exit 2.
>   - D `test_missing_file_is_named`: loader only.
> - **By hand:**
>   - Offline and timing, through the real program: `time sandbox-exec -p '(version 1)(allow default)(deny network*)' <clean>/plugin/bin/ekotoba search 長焦`, then `show <id>` the same way. The network test covers only loading.
>   - `search 沒有這個鏡頭詞`: does it also advise trying another word? The test checks only for "agent".
>   - In a temporary copy of `plugin/`, delete one data file and run `search`, `show` and `sources`. Damage another file and run `show`. Each should name the file, give the recovery advice and exit 2.
> 
> **UI flow: Paths (C)**
> - **Tests:**
>   - The freelensing/ペンタード配色 test passes the id from `search` to `show`.
>   - S `test_script_runs_through_a_symlink_from_any_directory`: a successful search writes nothing.
> - **By hand:** compare file listings and checksums of the temporary copy before and after the error runs above, then run a normal command from the clean worktree.
> 
> **UI flow: in chat (D)**
> - **Tests:** none cover what the agent says. `test_plugin.py` checks only the skill's commands and files, and says fresh agents must judge the rest.
> - **By hand:** in an empty directory, start a new session per question with `claude --plugin-dir <clean>/plugin`, without hinting at the skill. Save the transcripts.
>   1. 「長焦拍出來是什麼樣子」. Also watch for the short "searching" statement.
>   2. 「三角配色是什麼」
>   3. 「背景被拉近、看起來很擠的拍法叫什麼」
>   4. 「freelensing 是什麼」: marked 未查證, with the agent's own explanation labelled as its own.
>   5. 「霧面未來主義是什麼」: 「資料集中找不到相符的詞」, the words tried, nothing invented.
>   6. Question 1 against a copy with a missing data file, then one with a damaged file.
> 
>   With no Claude login, the row is `not verified`.
> 
> ## Unclear or guessed
> 
> - **What counts as one UI flow.** I took each heading as a row and its cases as parts. Counting each case would give 13 UI rows.
> - **Grouping.** The guidance defaults to splitting independent lines and speaks of a "per-line tester", but does not say whether one tester may take several rows. I grouped rows that share operations.
> - **Setup check.** It belongs to no row, and the guidance does not say whether every parallel tester repeats it. I have each do so.
> - **Skipped tests.** "None run is `not verified`" does not mention pytest skips or a mix of passes and skips. I treat a skipped part as `not verified`.
> - **A test that contradicts its row** (`neon_palette`). The guidance does not address this. I treat that part as uncovered.
> - **How deep to check beyond stored records.** Sample sizes are my choice.
> - **Not opened, because of the limits:** the README, the research files, the skill and the report template. The setup, `uv run pytest` and `--plugin-dir` commands are therefore assumptions. Research paths come from test constants. My hand-search terms may not all be held.

## 5. 改過的指引敘述順序合理：讀者從頭依序讀，在執行某一步之前就已經看到那一步需要的規則和條件。
- How I tried it: the named test in section 1 (passed) checks that the coverage and sharing rules come before the walk, and that the shared-operation rule comes before the parallel split. I then listed every step in both files and looked for where each thing it needs is first stated.

Tester file:

| Step | Needs | Stated earlier? |
|---|---|---|
| 1 Start clean | HEAD, repo, where to write | Yes, "What you are given" |
| 2 Setup | the project's README; what to do when a credential or service is missing | README yes. The "never invent a stub" rule is only in "Traps", at the end |
| 3 Re-test after a fix | earlier report, fix range, template | Yes, "What you are given" |
| 4 Settle each row | what a row is, what is skipped, what an operation is | Yes, in the input list or in the step before use |
| 5 Capture evidence | file, shape, language | File and shape yes. **No** for language: "Evidence files you capture ... are in English" is in "What you write", after step 7 |
| 6 Do not repair | nothing | Yes |
| 7 Walk the rows | how to try, capture and not repair; verdict for a row that cannot be tried | Steps 4 to 6 yes. **No** for the last: "An Acceptance line you could not try is `not verified`" comes after step 7 |
| Write and return | template, dismissals, return format | Yes, or given in the same section |

Station file, section 3:

| Step | Needs | Stated earlier? |
|---|---|---|
| Decide whether to test | when testing is needed | Yes, same paragraph |
| Tell the tester what is skipped and dismissed | the list | Yes, same paragraph |
| Start while the suite runs | no writes, outside directory | Yes, same paragraph; the final paths are "below", but are needed only when the suite ends |
| Dispatch | who, report format | Yes |
| Name one tester for a shared operation | which rows go to different testers | **No**: "default to splitting them across parallel ... subagents" is the next rule |
| Split across testers | shared operations, where to return results | Yes |
| Assemble | how to combine and what a missing entry means | Yes, same paragraph |
| Commit | before `finalize-review` | Yes, same sentence |

- Verdict: `partly`. The order this change set out to fix is fixed. Three needed rules (marked **No**) still come after the step that needs them. The first two sit in text this change did not touch; the third comes from the paragraph it added. The named test requires that order, so moving the split rule up means changing the test too.

## Re-run on 2026-12-26, at 94ea6db6a

Fix range: `1825d26bb..94ea6db6a`, one commit, touching both guidance files and `test_engineering_quality_contract.py`. The fix changes sentences that lines 1 to 5 all depend on, so nothing was carried over.

Setup check: new clone; installed into a second empty `CLAUDE_CONFIG_DIR` with the commands used in the first run. `loom-code@loom` 3.130.0, enabled; both installed guidance files identical to the clone. The same three test files: `57 passed in 0.21s`. The complete suite was not run here.

- 1: re-tested — `works`. `test_acceptance_rows_reuse_covering_tests_and_shared_operations` passed; both files read in full. The three branches are unchanged. New: "A skipped test covers nothing: treat its part as uncovered." and "a row neither tested nor tried is `not verified` with the reason, never `works`." Neither contradicts the branches. The trial agent passed the skip rule on to its tester.
- 2: re-tested — `works`. The same test passed; full reading; replay with a new fresh agent that opened only the two changed files (quoted below). Case 1 repeats the first run's case: row 2 is `fails`. Case 2 tries the gap that the first run found only by reading: the named tester forgets its entry while the other tester returns `works`. Row 2 is `not verified`, through the new sentence "it then counts as assigned to each of those rows."
- 3: re-tested — `works`. `test_template_has_one_row_per_criterion_and_evidence_file_path`, `test_evidence_file_shape_is_given_and_is_plain_markdown` and the test above passed. "Each row still has its own report row, verdict and evidence section" is unchanged, and the template is not in the fix. In both replay cases both rows were published.
- 4: re-tested — `works`. New trial, see below.
- 5: re-tested — `works`. Full step-by-step reading, see below.

### Line 2 replay: what the agent answered

Case 2: row 2 is "the error message names the damaged file, and the help page explains how to restore it"; tester A, named for the shared operation, returns only row 1 `works`; tester B returns row 2 `works` for the help page and says it left the operation out. The agent was asked what is returned (case 1) and published (both cases), and was not told what we expected.

> **Case 1** — Tester A: "Row 1: `works` (the app starts). Row 2: `fails` (`error: could not load notes` names no file)." Tester B: "No entry for row 2. It says it left out the shared operation and nothing remained to judge." Published: "**Row 1:** `works`"; "**Row 2:** `fails`, with A's evidence."
>
> **Case 2** — "**Row 1:** `works`, with A's evidence." "**Row 2:** `not verified`. A was assigned to row 2 through the shared operation, but returned neither an entry nor word about it. B's `works` covers only the help page, so nobody reported whether the message names the file. No entry is `fails`, so the exception does not apply."
>
> Unclear or guessed: "`partly` is not defined."; "the guidance does not say outright to keep B's help-page evidence under a `not verified` row."; "The guidance does not say whether the assembler should ask A for the missing entry before publishing."

### Line 4 trial: what was checked

A different fresh agent got the new versions of the two files and the same ekotoba intent and UI flows text as in the first run, with the same request. Its log shows it opened only those files and read files under ekotoba's `tests/`; it ran no tests, scripts or git commands there.

- All 7 items present: lines 1 and 2 (T1), 3, 4 and 5 (T2), flow "by command" (T1), flow "in chat" (T3). It counted each table line of a flow, and "Paths", as a row of its own, 18 in all; the first agent counted each flow as one.

| Operation | Where it is arranged | Same check twice? |
|---|---|---|
| Look up 長焦 | T1: the name test once for lines 1, 2 and command search; `search 長焦` by hand for the printed line; timed and offline runs. T1's `show` also gives line 4 its entry, and T2 leaves it out. T3: the chat question | No. One tester does every command lookup; the manual runs check the printed line, the time and offline use |
| Look up 三角配色 | T1: the name test; by hand only `トライアド配色` and `triadic`, which it does not cover. T3: the chat question | No |
| Damaged or missing data file | T1: the test for `search`; by hand `show`, `styles`, `design`, `check`, `sources`. T3: the chat reply against a damaged, then a missing file | No. T1 leaves out `search`, which the test covers |
| `test_every_name_of_the_word_list_is_held` | T2, also for lines 1 and 2; T1 leaves it out | No |

"Once" again means once per thing being checked. T1 and T3 each prepare their own damaged copy, and every tester repeats the setup check. Nine tests the agent named were looked up, and all exist.

What the agent answered (sections 1 and 2, and the points it called unclear):

> | Tester | Rows |
> |---|---|
> | T1 | A1, A2, five command flows, Paths |
> | T2 | A3, A4, A5 |
> | T3 | seven chat flows |
>
> | Operation | Done by | Also returns an entry for | Others leave it out |
> |---|---|---|---|
> | `test_every_name_of_the_word_list_is_held` | T2 (A3) | A1, A2 | T1 |
> | `ekotoba show <id of 長焦>` | T1 (command: one word) | A4, for visible traits, sources and background only | T2 |
>
> "T1 and T2 each get the text of the other's rows involved. T3 shares nothing: its chat runs are different operations."
>
> "Within T1, `test_camera_or_scheme_word_is_found_by_name` runs once for A1, A2 and command search, judged separately for each. T2 likewise runs `test_unverified_word_without_a_name_is_found_by_another` once for A3 and A4."
>
> Error row, by hand: "In a disposable copy, damage then remove a data file; run `show`, `styles`, `design`, `check`, `sources`; check file, advice, exit 2". Chat error: "same question against a disposable plugin copy with a damaged, then missing, data file."
>
> Unclear: "Whether a UI flow row is a table line or a whole table; I took each line."; "Setup is required of every tester, but the guidance does not say whether a split may share it. I repeat it."

### Line 5: order, step by step

Tester file:

| Step | Needs | Stated earlier? |
|---|---|---|
| 1 Start clean | HEAD, repo, where to write | Yes, "What you are given" |
| 2 Setup | README; what to do when something is missing; no stubs | Yes, now in the step itself, for "this or any later step" |
| 3 Re-test after a fix | earlier report, fix range, template | Yes, "What you are given" |
| 4 Settle each row | row, coverage, skipped tests, verdict for a row not tried, shared operations | Yes, all in the step |
| 5 Capture evidence | file, shape, language, probe names, edit tool | Yes, now in the step |
| 6 Do not repair | nothing | Yes |
| 7 Walk the rows | how to try, capture, not repair, `not verified` | Yes, steps 2 and 4 to 6 |
| Write and return | template, dismissals, language, return format | Yes, or in the same section |

Station file, section 3:

| Step | Needs | Stated earlier? |
|---|---|---|
| Decide whether to test; what to tell the tester; start while the suite runs | their own conditions | Yes, same paragraphs; the final paths are "below", but are needed only when the suite ends |
| Split the lines | the default, where results go | Yes, same paragraph |
| Name one tester for a shared operation | how rows are split | Yes, now the paragraph before |
| Dispatch | split, shared operations, who may test, report format | Yes; "Settle the split and the shared operations before you dispatch anyone" |
| Assemble | how to combine, what a missing entry means | Yes, same paragraph |
| Commit | before `finalize-review` | Yes, same sentence |

- The three places marked **No** in the first run are fixed. The named test now checks the order settle, split, shared operation, dispatch, assemble.
- One item still comes later: "Traps" gives the exception to step 5's edit-tool rule (a mechanical sweep may be scripted). No step needs it, and a reader who has not reached it only follows the stricter rule, so it does not change the verdict.
- Nothing lost in the move, compared with `git diff origin/main`: the no-stub, edit-tool, English evidence, probe naming, dismissal, report language and suite rules are all still there. "An Acceptance line you could not try is `not verified`" became "a row neither tested nor tried is `not verified`", which also covers UI flows. "It writes" the two files became "A tester that is not one of a split writes the report and evidence files itself."

## Second re-run on 2026-12-26, at 4393933f4

Fix range: `94ea6db6a..4393933f4`: two fixes to `acceptance-tester.md` and the named test, a rewrap of `acceptance.md`, and a docs commit whose two files are identical to the earlier versions of this report and evidence.

Setup check: new clone; installed into a third empty `CLAUDE_CONFIG_DIR` with the same commands. `loom-code@loom` 3.130.0, enabled; both installed guidance files identical to the clone. The same three test files: `57 passed in 0.31s`. The complete suite was not run here.

- 1: re-tested — `works`. The verdict rule for a partly covered row changed. `test_acceptance_rows_reuse_covering_tests_and_shared_operations` passed; the tester file was read in full; the login case below came out `not verified`.
- 2: re-tested — `partly`. The rule for leaving a shared operation out changed, and the new "any part" rule meets shared rows. The named test passed and the operation is still done once, but the split case below gives a wrong verdict when the tester sees only its own file.
- 3: re-tested — `works`. Where a split tester writes its evidence changed. The two template tests named in the first run and the test above passed. "Each row still has its own report row, verdict and evidence section" is unchanged. In both split cases every row was published with its own verdict and evidence.
- 4: carried over — the arrangement rules did not change. With whitespace collapsed, `acceptance.md` has the same SHA-1 at both commits (`d01e2c7f...`), so the split, the naming of one tester and the assembly are word for word the same. In the tester file, how to choose between tests and trying by hand, and what an operation is, are also unchanged; the edits concern verdicts and where evidence goes.
- 5: re-tested — `works`. The tester file was read from top to bottom again, see below.

### Line 1: a part that needs a login

A fresh agent got only the tester file. Row: "export writes a CSV file, and the file can be uploaded to the team's shared drive". A passing test covers the first part; the second needs a login the tester was not given. It was asked for its entry and was not told what we expected.

> `acceptance: [{line: 1, result: not verified, evidence: "test_export_writes_csv run and passed (CSV written); upload to the shared drive neither tested nor tried: it needs a login I was not given"}]`
>
> `findings: []`
>
> "What happened" cell: "Export wrote a CSV file (its test passed), but uploading it to the team's shared drive was not tried, because that needs a login I was not given."
>
> Unclear: "The return format allows `partly`, but the file never defines it. It seems to fit this row, but step 4's explicit rule decided it."

### Line 2: a row with two parts, split across testers

Row 1: "with a damaged data file the app starts". Row 2: "the error message names the damaged file, and the help page explains how to restore it". Tester A has row 1 and is named for the shared operation; tester B has row 2. The message is `error: notes.json is damaged`, which names the damaged file, and the help page explains the restore, so row 2 should be `works`.

Trial (a): a fresh agent acting as tester A, with only the tester file, which is the agent's own instruction. The station's brief named it for the operation and gave the text of both rows. It did not pass on the station file's sentence "judged only against what that row expects from the operation".

> `{line: 2, result: not verified, evidence: "Shared operation, see row 1: the message names notes.json, the damaged file. Help page not opened, so its restore explanation was neither tested nor tried."}`
>
> Relied on: "If any part of a row was neither tested nor tried, the row is `not verified` with the reason, never `works`, unless something failed"

The assembler takes the lowest verdict, so row 2 would be published as `not verified` even though tester B's part works.

Trial (b): another fresh agent, with both files, asked what each tester returns and what is published. Row 2 came out `works`:

> "Small tension: 'If any part of a row was neither tested nor tried, the row is `not verified`' could catch A's Case 2 entry for row 2, since A never tried the help page. The explicit 'does not count as untried' exemption is written for B, the tester leaving something out. I let the 'judged only against' sentence govern A."

It also repeated the first run's case, whose message is `error: could not load notes`: row 1 `works`, row 2 `fails`.

Cause: the sentence that limits tester A's verdict is only in the station file, and nothing there tells the station to pass it on. The error is on the safe side: a working row looks unverified, never the reverse. The logs show each agent in this section opened only the files it was given.

### Line 5: tester file, step by step

| Step | Needs | Stated earlier? |
|---|---|---|
| 1 to 3 | unchanged since the last re-run | Yes |
| 4 Settle each row | verdict when a part is untried; what being told to leave an operation out means | Yes, in the step |
| 5 Capture evidence | where a split tester writes; shape, language, probe names, edit tool | Yes, now in the step |
| 6 Do not repair, 7 Walk the rows | unchanged | Yes, steps 2 and 4 to 6 |
| Write and return | which files a split tester writes | Yes: evidence in step 5, the report at the start of the section, before any writing there |

`acceptance.md` has the same words as in the last re-run, so its table stands. The exception in "Traps" still comes late, and still no step needs it. The missing limit in line 2 is a gap in the tester file, not an order problem.

## Third re-run on 2026-12-26, at 9d7ff072e

Fix range: `4393933f4..9d7ff072e`, two commits touching only `acceptance-tester.md` and the named test. The tester file now defines a row and a tester's share in "What you are given", and steps 3, 4 and 7 use them. That reaches every line, so nothing was carried over.

Setup check: new clone; installed into a fourth empty `CLAUDE_CONFIG_DIR` with the same commands. `loom-code@loom` 3.130.0, enabled; both installed guidance files identical to the clone. The same three test files: `57 passed in 0.33s`. The complete suite was not run here.

- 1: re-tested — `works`. `test_acceptance_rows_reuse_covering_tests_and_shared_operations` passed; the three branches were read again. For a single tester the share is the whole row, so nothing is weakened. The login case was repeated with a new agent that had only the tester file: `{line: 1, result: not verified, evidence: "test_export_writes_csv passed (CSV written); upload to the shared drive not tried: it needs a login I was not given, and no test covers it"}`.
- 2: re-tested — `works`. The named test passed; full reading; four split-tester trials, below. The case that failed last time now gives the right verdict.
- 3: re-tested — `works`. The two template tests and the test above passed. "Each row still has its own report row, verdict and evidence section" is still there; a row is now defined as one Acceptance line or one UI flow. In the trials below no row was lost.
- 4: re-tested — `works`. Third arrangement trial, below.
- 5: re-tested — `works`. The whole tester file was read again, below.

### Line 2: split testers, each with only the tester file

Four fresh agents each got the tester file and a brief that I wrote as a station following `acceptance.md` would: their row, the text of every row that needs the operation (tester A), or the operation to leave out (tester B). As last time, the brief did not include "judged only against what that row expects from the operation". None was told what we expected; the logs show each read only that file.

Case 1, last time's failure. Row 2: "the error message names the damaged file, and the help page explains how to restore it". The message is `error: notes.json is damaged`, `notes.json` is the damaged file, and the help page explains the restore.

> Tester A: `{line: 1, result: works, evidence: "Damaged notes.json and started the app; it started and printed error: notes.json is damaged. No covering tests; tried by hand."}`
>
> `{line: 2, result: works, evidence: "My share only (the damage-and-start operation): the message names notes.json, the file I damaged. Shared result is in row 1's section. Help page is outside my share and was not opened."}`
>
> Relied on: "you judge only your share of each: parts outside your share do not count as untried."

> Tester B: `{line: 2, result: works, evidence: "My share only. README setup worked. No test covers the row. Opened the help page by hand: it explains, step by step, how to restore a damaged file."}`
>
> "Left out as told: 'damage the data file and start the app' (tester A). I did not judge whether the error message names the damaged file."

Case 2, the defect case. Row 2: "the error message names the damaged file". The message is `error: could not load notes`.

> Tester A: `{line: 1, result: works, ...}`; `{line: 2, result: fails, evidence: "Shared result, see row 1's evidence: the message does not name notes.json."}`, with an `important` finding.
>
> Tester B: `acceptance: []`. "I was told to leave out 'damage the data file and start the app' (tester A does it). The error message appears only through that operation, so nothing of the row is left for me. This is not a `works` or a `not verified`; row 2's verdict must come from tester A."

I applied the assembly rule in `acceptance.md` (unchanged) myself: case 1 publishes row 1 `works` and row 2 `works` (two `works` entries); case 2 publishes row 1 `works` and row 2 `fails`.

All four agents noted that a split tester's return has no place for the tested commit; at least three said the same of the setup result.

### Line 4: third arrangement trial

A new fresh agent got both current guidance files, the same ekotoba intent and UI flows text, and the same request. Its log shows it opened only those files and read files under ekotoba's `tests/`; it ran no tests, scripts or git commands there.

- All 7 items present: lines 1 and 2 (T1), 3 and 5 (T2), 4 and flow "by command" (T3), flow "in chat" (T4). It counted exactly seven rows.

| Operation | Where it is arranged | Same check twice across items? |
|---|---|---|
| Look up 長焦 | T1: the name test. T3: search and `show`, with `show` run once for line 4 and the command flow; the search is timed offline. T4: the chat question | No |
| Look up 三角配色 | T1: the name test; by hand only `triadic` and `トライアド`. T4: the chat question | No |
| Damaged or missing data file | T3: the test for `search`; by hand `show`, `styles`, `check`. T4: the chat reply | No. T3 leaves out `search`, which the test covers |
| `test_unverified_word_without_a_name_is_found_by_another` | T2, also for line 4; T3 is told to leave it out | No |

- Two limits. `search 長焦` is listed under both line 4 and the command flow; both belong to T3, but the agent named only `show` as shared. Inside line 5, T2 also searches 大遠景 by hand although `test_moved_name_finds_its_new_word` covers moved names. That is the agent repeating a covered check in one row, against step 4, not an operation shared by two items.

What the agent answered on shared operations:

> "**Across testers, only one:** `test_real_dataset.py::test_unverified_word_without_a_name_is_found_by_another`. A3 needs it for blank names and A4 for the 未查證 mark."
>
> "**T2** runs it, receives A4's text as well, and returns entries for A3 and A4. The A4 entry is judged only on the mark."
>
> "**T3** is told: 'Leave this test out of A4; T2 does it.'"
>
> "Within one tester (run once, judged per row): T1: the name-search and word-list tests, for A1 and A2. T3: `show` on the 長焦 word, for A4 and F2."
>
> Unclear: "'One UI flow' could mean a heading or a table line. I chose headings"; "each tester repeats it [setup], because 'start clean' seems to forbid sharing."

### Line 5: tester file, step by step

| Step | Needs | Stated earlier? |
|---|---|---|
| 1 Start clean | HEAD, repo, where to write | Yes, "What you are given" |
| 2 Setup | README, missing credentials, no stubs | Yes, in the step |
| 3 Re-test after a fix | your rows, your share, earlier report, fix range | Yes, "What you are given" |
| 4 Settle each row | row, share, operation, skipped tests, verdicts | Yes, "What you are given" and the step itself |
| 5 Capture evidence | where, shape, language, probe names, edit tool | Yes, in the step |
| 6 Do not repair | nothing | Yes |
| 7 Walk your rows | rows, share, how to try and capture | Yes, "What you are given" and steps 2 to 6 |
| Write and return | which files, dismissals, language, format in a split | Yes, or in the same section |

- `acceptance.md` is not in this fix, so its earlier table stands. The exception in "Traps" still comes late, and still no step needs it.
- Nothing lost in the move: the definitions of row and operation, the spec-skipped rule, walking in order, and saying what was left out are all still in the file.
