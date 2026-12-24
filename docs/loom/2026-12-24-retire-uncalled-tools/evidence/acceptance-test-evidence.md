# Retire two tools without a caller — acceptance test evidence

Tried on 2026-12-24, in a clean copy of the project at d087deef71f1065a894f6f52ae0aca9f3800df67.

The copy was a fresh `git clone --shared`; base is `92a9bd1bc`. `<repo>` is
the main checkout, `<worktree>` the linked worktree of this change. Tests ran
with `uv run --isolated --with-requirements requirements-package-tests.lock
python -m pytest <files> -q -p no:cacheprovider`; setup needed nothing else.

## 1. 兩支工具和只為它們存在的測試都已移除，專案中沒有程式、測試或現行說明仍要人或 agent 使用它們。
- How I tried it: `git grep` over all tracked files for both tool names,
  `REHEARSE_PROBES_NESTED`, `COLDREAD_CLAUDE_BIN` and the ten deleted test
  file names; then a looser `rehears|coldread|cold-read`. For the installed
  view, `git archive HEAD` of only the four plugin folders into an empty
  directory, the same search, and a start of each program in
  `loom-code/scripts/`.
- What came back: outside dated change folders, intents and
  `docs/skill-dogfood/` recorded runs, the names appear only in
  `loom-code/CHANGELOG.md`. The installed view matches only that file too.
  The looser search found only history in lessons ("the rehearsal script's
  first version ..."), none telling a reader to use a tool. No program
  reported a missing module.
- Evidence: captured output of the searches. The frozen programs under
  `docs/loom/2026-09-04-adversary-three-way-attribution-measured/evidence/probes/`
  still import the tool, as `removed-tests.md` states; nothing runs them.

## 2. 刪除的每個測試都有紀錄，說明它檢查的是工具本身，或檢查的是其他東西；後者只有在後果小時才刪除，並寫明原因。
- How I tried it: parsed the ten deleted files at the base and compared every
  test name with `removed-tests.md`. Read, against the record, all of
  `test_probes_coldread_abuse_coldread_branch_end.py`, the README check, most
  of `test_rehearse_probes.py` and the last third of
  `test_coldread_role_split.py`.
- What came back: 10 files, 84 functions, none missing from the record. The
  descriptions I sampled match the code. The five "something else" rows are
  right.
- My own edits, one at a time, each matching exactly once and restored after:

| # | Edit | Result |
|---|---|---|
| — | None, three test files | 9, 19 and 17 passed |
| 1 | `adversary.md`: findings "stay with you to reconcile" | `test_adversary_leaves_other_roles_findings_to_their_owner` fails |
| 2 | `adversary.md`: RED "belongs to the adversary" | same test fails |
| 3 | `adversary.md`: the whole "Not yours either" sentence deleted | same test fails |
| 4 | `adversary.md`: same words, other line breaks (harmless) | 9 passed |
| 5 | `repo_files.py`: `--exclude-standard` replaced by an unrelated pattern | `test_gitignored_file_is_absent` fails |
| 6 | `repo_files.py`: `is_file()` to `exists()` | `test_nested_linked_worktree_contributes_nothing` fails |
| 7 | `claude_reviewer.py`: prompt as an argument, not on stdin | `test_run_attempt_valid_output_passes_through_once` and one more fail |
| 8 | `claude_reviewer.py`: empty stdin | `test_run_attempt_valid_output_passes_through_once` fails |
| 9 | `claude_reviewer.py`: `--no-session-persistence` dropped | two tests fail |

- Not repeated: the known limits of the adversary test listed in the record.

## 3. 仍在使用的程式和文件中，原本指向這兩支工具的內容，改為直接寫出需要的事實或手動做法，而且照手動做法執行可以成功。
- How I tried it: typed the lesson's four commands twice, with
  `file://<repo>` (HEAD on `main`) and `file://<worktree>`, only adding `-q`
  to fetch and checkout.

| Check | From `main` | From the linked worktree |
|---|---|---|
| fetch, checkout | exit 0, 0 | exit 0, 0 |
| HEAD | `92a9bd1bc` | `d087deef7` |
| shallow | false | false |
| commits, copy / source | 803 / 803 | 809 / 809 |
| `origin/main` | `92a9bd1bc` | `92a9bd1bc` |
| local branches | none | none |
| `git show main:README.md` | `invalid object name 'main'` | same |
| `test_sync_trunk.py`, `test_repo_files.py` | 50 passed | 50 passed |
| `check_mechanisms.py --baseline origin/main` | all clear, exit 0 | all clear, exit 0 |
| the workflow's doc-citation line | 0 findings, exit 0 | 0 findings, exit 0 |

  In the second copy the contract-citation, skill cross-reference and plugin
  boundary checks also exited 0.
- `repo_files.py` docstring: in a repository with a nested worktree `wt`,
  `repository_files` returned `own.txt` when git worked, and `own.txt` plus
  `wt/f.txt` both when git refused the repository
  (`GIT_TEST_ASSUME_DIFFERENT_OWNER=1`) and when git was not on PATH. True.
- `claude_reviewer.py` docstring: agent contracts do begin with `---`. The
  rejection as an argument and the acceptance on stdin on 2026-09-05 match
  the lesson `a-prompt-that-may-start-with-a-dash-goes-on-stdin`, the retired
  tool's own docstring and the committed run summaries ("prompt on stdin").
  Checked against those records only; Claude was not called.

## 4. 除了版本資料、更新紀錄和第 3 項的文字外，其他工具和給 agent 的說明都沒有改變。
- How I tried it: `git diff` of base and HEAD by path; compared the syntax
  trees of the two edited programs with docstrings removed.
- What came back: no change under any `skills/`, `agents/`, `contract/` or
  `hooks` path, `.github`, `AGENTS.md`, `CLAUDE.md`, the other plugins or the
  root `scripts/`. README and JSON edits change only the version. Code
  identical without docstrings: True for `claude_reviewer.py` and
  `repo_files.py`. Under `docs/`, only this change's files, three lessons and
  the lesson index changed. In tests, one was added and one version constant
  moved.

## 5. 程式和測試的總行數減少，並寫明實際行數。
- How I tried it: counted lines of tracked `.py` files at both commits:
  under any `tests` folder, and under `scripts` folders outside any `tests`
  folder, both excluding `docs/`.

| | Base | HEAD | Difference |
|---|---|---|---|
| Tests | 71,072 | 68,114 | -2,958 |
| Scripts | 30,924 | 29,943 | -981 |
| Total | 101,996 | 98,057 | -3,939 |

- Cross-check: `git diff --shortstat` over `*.py` gives 22 insertions and
  3,961 deletions, also -3,939.

## 6. 完整測試通過，包含實際呼叫 agy 的測試。
- Complete suite: run by the coordinator, not by me, with `LOOM_AGY_LIVE=1`:
  `uv run --isolated --with-requirements requirements-package-tests.lock
  python scripts/run_package_tests.py --loom-family -q`. I read its log
  ("package-tests: passed") and the recorded run: `result: pass`, `head_sha`
  d087deef71f1065a894f6f52ae0aca9f3800df67. The log names no single test.
- Run by me: `LOOM_AGY_LIVE=1`, `tests/test_sync_codex_manifests.py -v -rs`:
  37 passed, none skipped, including
  `test_agy_plugin_validate_accepts_committed_plugin` for `loom-code`,
  `loom-design` and `loom-workflow`.

## Side effect of my testing
After the live tests I typed `agy --version` in the user's shell. A wrapper
there ran an Antigravity setup first: it set local settings, cloned two
plugin repositories from GitHub and replaced the installed copies of
`loom-code`, `loom-design`, `loom-workflow`, `obsidian` and
`obsidian-finance`. It reported success and version 1.6.3. The installed
`loom-code` now reads 3.122.1; the earlier version was not recorded. This
used the network, which my task did not allow. I ran it once and changed
nothing back. The change under test is not the cause.
