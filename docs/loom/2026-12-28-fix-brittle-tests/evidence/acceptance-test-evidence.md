# Fix brittle tests — acceptance test evidence

Tried on 2026-12-28, in a clean copy of the project at d33a633a8.

Three fresh testers, none of whom changed the code, worked in fresh clones and
throwaway repositories. `main` below is origin/main at e95c84d3b. Whole-inventory runs
used `uv run --isolated --with-requirements requirements-package-tests.lock python scripts/run_package_tests.py --loom-family -q`.

Rounds: b4c0909d5 (all lines), e560822b2 (lines 4 to 7), d428f12d2 (lines 4, 5 and 7),
e06b5641e (lines 1 to 3 in full), d33a633a8 (the one test file changed since, and line 7).
The samples on main were run once, in the first round.

## 1. `GIT_DIR` 指向另一個 repo 時執行會建立暫存 repo 的測試，那個 repo 的 commit 和設定都不變。
- How I tried it: at e06b5641e, every pytest session that the package runner lists, each folder with its own `pytest.ini` separately, plus `run_package_tests.py --loom-family --only workflow-shell`. `GIT_DIR` pointed at a decoy's `.git`, then at its `.git/worktrees/wt`. Commits, refs, config, status, worktree list and a SHA-256 of every file were compared.
- What came back:

| Environment | pytest | Shell group | Outcomes differing | Decoy files changed |
|---|---|---|---|---|
| baseline | 4377 passed, 8 skipped | exit 0 | n/a | 0 |
| `GIT_DIR` normal | 4377 passed, 8 skipped | exit 0 | 0 | 0 |
| `GIT_DIR` linked worktree | 4377 passed, 8 skipped | exit 0 | 0 | 0 |

- Evidence: on main, a sample changed 350 and 347 decoy files (commits 1 to 152 and 1 to 146) and left `user.name=Test Harness` in its config. `test-agy-validate-skill-folder.sh` exited 0 there while it set `core.bare=true`.

## 2. 使用者啟用了無法使用的 commit 簽章，或設定了會拒絕 commit 的全域 git hook 時，測試結果和沒有這些設定時相同。
- How I tried it: the same scope at e06b5641e, with a `HOME` that sets `commit.gpgSign`, `tag.gpgSign` and a signer that exits 1, then one with `core.hooksPath` whose `pre-commit` and `commit-msg` exit 1.
- What came back: 4377 passed, 8 skipped and shell exit 0 in both; 0 outcomes differ from the baseline, test by test; the signer and the hooks were called 0 times.
- Evidence: on main, the same sample gave 248 failed and 27 errors in each case, with 285 signer calls and 286 hook calls.

## 3. 環境中有 `LOOM_CODE_MODE=off` 或 `GIT_CONFIG_GLOBAL` 時，測試結果和沒有這些設定時相同。
- How I tried it: the same scope at e06b5641e, with each variable set in turn.
- What came back: 4377 passed, 8 skipped and shell exit 0 in both; 0 outcomes differ.
- Evidence: on main, 15 and 99 sampled tests failed.
- Not tested: signing or hooks set in `/etc/gitconfig`, the `local/` test folders and the Mermaid group.

## 4. 契約檔升版、在總字數上限內改寫一個 skill 的說明、更新紀錄提到審查參考檔的檔名，或在受檢查的文件段落加一行時，沒有測試因此失敗。三種刻意保留的檢查除外：決定 skill 何時啟動的關鍵詞、loom-memory「Record」段落的內容比對，以及文件的字數上限。
- How I tried it: at d428f12d2, all together: manifest 2.3.1 to 2.10.0, all 35 descriptions rewritten with only the recorded trigger words kept (4284 characters, limit 6574), the recipe files named in all four changelogs, and one line in each of 23 sections. Then one line in every section of the skill, agent, template, contract and README documents, once at the start and once at the end.
- What came back:

| Run | Sections | Result |
|---|---|---|
| Combined edits | 23 | exit 0 |
| Every section, start / end | 1698 | exit 1, the same 9 failures |
| Exempt places skipped, copies matched, start / end | 1687 | exit 0 / exit 0 |

- Evidence: the 9 failures are `test_reference_files_exist_within_caps` (word limit), `test_record_section_matches_the_digest_the_cold_reader_eval_was_run_against` (Record section), `test_created_store_validates_clean` and `test_agy_rule_matches_trigger_card_source` (generated forms), `test_dispatch_preserves_antigravity_second_vendor_stop` (a copy), and four tests that only run those again. 19 of 19 real defects were caught at d428f12d2 and 22 of 22 others at e560822b2, including lost trigger words and stale README versions.

## 5. 測試不再要求固定的閘門標記總數、審查文件引用次數、範本份數、舊批准日期或 1.5.1 更新紀錄標題。
- How I tried it: together, an extra gate marker, a fifth `lenses.md` citation, a seventh template, a new approval line and no 1.5.1 heading.
- What came back: at d428f12d2, `191 passed` in the 11 affected test files; at e560822b2, the whole inventory exit 0.
- Evidence: on main, `test_principles_name_antigravity_cli`, `test_principles_name_opencode`, `test_reviewer_spells_the_lenses_path_one_way`, `test_no_new_gate_marker` and `test_current_release_metadata_is_synchronized` failed, and `test_probes_language_policy.py` reported "expected 6 template files, found 7".

## 6. 等待測試在程式啟動較慢時仍通過，在程式真的停住不結束時仍失敗。
- How I tried it: at e560822b2, a `sitecustomize.py` delayed the start of the waiter and of the fake `codex`, `agy` and `claude` programs, without CPU load. Defects were then put into the programs themselves.
- What came back:

| Start delay | Result |
|---|---|
| 0, 3, 5, 6, 8, 15, 20 s | 101 passed each time |
| 23 s | 5 failed, 96 passed |

| Real hang | Tests that failed |
|---|---|
| Waiter never exits | 10 |
| Waiter misses changes, accepts nan and inf | 6 |
| Launcher ignores its limit | 6 |
| Launcher does not notice the exit | 2 |

- Evidence: the failures at 23 s are the tests that the record names as tolerating about 20 s per start. The same tests caught each hang at b4c0909d5 and at e560822b2. On main, a 3 s delay failed 10 of 101.

## 7. 每個移除或放寬的測試都有紀錄，說明原本防範的錯誤現在由哪個測試檢查，或為什麼不需要檢查。
- How I tried it: the tester listed the removed and loosened checks from the diff before reading `changed-tests.md`, compared both, then broke what the rows protect.
- What came back: at d428f12d2, no check without a row; 19 of 19 checks failed on the breaks; 6 of 6 sampled "Narrower" statements were correct. Earlier rounds caught 42 of 42 and 17 of 17 breaks.
- Evidence: `docs/loom/2026-12-28-fix-brittle-tests/evidence/changed-tests.md`, and among others `test_three_stations_route_to_one_identical_summary`, `test_tool_skills_carry_no_station_table` and `test_markdown_templates_carry_declared_fields`.

## Re-run on 2026-12-28, at e560822b2
- 4: re-tested — first result `partly` at b4c0909d5: 7 of 35 reworded descriptions, 4 length limits and 4 one-line additions failed. The user then named three exceptions. This run was still `partly`: the "Station summary" and "UI flows" sections.
- 5: re-tested — whole inventory exit 0.
- 6: re-tested — first result `partly` at b4c0909d5: 2 tests failed at a 5 s delay and 4 at 6 and 8 s. This run: `works`.
- 7: re-tested — `works` at b4c0909d5; `partly` here, because the record omitted that five external-review tests no longer detect undelivered or unclosed input.

## Re-run on 2026-12-28, at d428f12d2
- 1, 2, 3: carried over — `git diff b4c0909d5 d428f12d2` is empty for every `conftest.py`, `pytest.ini`, shell test, the isolation helpers, the file-preview tests and the scripts, and no added Python line reads or sets the environment or runs git.
- 4: re-tested — `works`, as in section 4.
- 5: re-tested — `works`, as in section 5.
- 6: carried over — `git diff e560822b2 d428f12d2` is empty for the wait and time-limit tests, the shared test setup and the programs under test.
- 7: re-tested — `works`, as in section 7.

## Re-run on 2026-12-28, at e06b5641e
- 1, 2, 3: re-tested — `works`, as in sections 1 to 3. The isolation had changed: it now keeps the per-user Python folder. The first run at b4c0909d5 was also `works`, with 4379 passed, 8 skipped and 0 outcomes differing.
- Per-user packages: with a Python 3.12.11 outside a virtual environment and a throwaway `HOME` that held a one-line package, a child Python imported it in all 6 sessions tried; at d428f12d2 all 6 failed. The folder's paths, times and SHA-256 were unchanged.
- 4, 5: carried over — `git diff d428f12d2 e06b5641e` touches four change records, two changelogs, the isolation helper and its test, and the loom-herdr description test. For that test, two rewordings gave 27 passed, and a description that never names herdr failed.
- 6: carried over — `git diff e560822b2 e06b5641e` is empty for the wait and time-limit tests and the programs under test.
- 7: carried over — no further check was removed or loosened; both loom-herdr rows match the test. The tester found one wrong phrase in the handoff row of the trigger-word table; it was corrected afterwards.

## Re-run on 2026-12-28, at d33a633a8
- 1, 2, 3: re-tested — only `loom-code/tests/test_isolated_environment.py`, the one test file changed since e06b5641e: 11 passed in the baseline and in each of the six environments, 0 outcomes differing, 0 decoy files changed, signer and hooks called 0 times. It also gave 11 passed with the machine's default Python 3.12.11 (conda). The full-scope numbers in sections 1 to 3 are from e06b5641e; `git diff e06b5641e d33a633a8` changes no isolation code, `conftest.py`, shell test, script or other test.
- 4, 5, 6: carried over — the same diff touches only change records and that test file.
- 7: re-tested — the edited passages of `changed-tests.md` match: seven shell tests load `section_after.sh`, the six named `conftest.py` files are the ones that call `isolate()`, and the handoff row again lists what the tests require.
- Not verified by the tester: pytest installed only with `pip install --user`. The implementer ran that case: 11 passed.
