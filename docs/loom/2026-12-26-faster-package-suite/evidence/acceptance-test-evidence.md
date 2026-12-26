# 縮短完整 package 測試的時間 — acceptance test evidence

Tried on 2026-12-26, in a clean copy of the project at 45679a30b.

- First run: another tester at `9917221eb`, rows 2, 3 and 5 only. Rows 1 and 4 were not judged then.
- Re-run: one tester at `45679a30b`. Old version for comparison: origin/main `b1c4343b2`, already merged into the branch.
- Fix range `9917221eb..45679a30b`: only `loom-code/tests/test_delivery_stop.py`, `plan.md` and `evidence/measurements.md`.
- Setup check: the README command ran unmodified in fresh clones of both versions and exited 0. The clones stayed clean (`git status --short` empty after every run).
- The complete command, called "the suite" below:

```sh
env -u FORCE_COLOR uv run --isolated --with-requirements requirements-package-tests.lock python scripts/run_package_tests.py --loom-family -q
```

## 1. 沒有其他測試同時執行時，新舊版本交替各跑三次，新版完整測試時間的中位數至少縮短四分之一。
- How I tried it: a script ran the suite old, new, old, new, old, new, each time after the one-minute load was at most 6 and no watched process ran. 16-CPU Mac.
- What came back:

| Order | Version | Ended | Seconds | Exit | Load before | Load after | Watched process seen |
|---|---|---|---|---|---|---|---|
| 1 | old | 21:06:55 | 176.9 | 0 | 5.98 | 13.80 | none |
| 2 | new | 21:12:31 | 105.3 | 0 | 5.81 | 32.62 | none |
| 3 | old | 21:19:36 | 199.5 | 0 | 5.93 | 14.13 | none |
| 4 | new | 21:28:01 | 159.7 | 0 | 5.80 | 80.96 | none |
| 5 | old | 22:06:37 | 182.8 | 0 | 5.99 | 33.72 | none |
| 6 | new | 22:20:33 | 130.9 | 0 | 5.87 | 33.48 | none |

  Median old 182.8 s, new 130.9 s: ratio 0.716, 28.4% shorter. The limit was 137.1 s.

- Seconds per group, new:

| Group | Run 2 | Run 4 | Run 6 |
|---|---|---|---|
| workflow-mermaid, first | 1.7 | 2.2 | 2.3 |
| design | 10.2 | 8.1 | 8.8 |
| workflow-shell | 12.4 | 11.7 | 14.7 |
| workflow-python | 34.4 | 51.1 | 37.3 |
| code | 103.0 | 156.5 | 127.5 |

- Watcher change: runs 1 to 4 watched only for processes naming `requirements-package-tests.lock`. After run 4, samples showed another project running its own pytest with parallel workers. The script was stopped while it waited for run 5, and runs 5 and 6 used a watcher for any foreign pytest. Whether that project's tests overlapped runs 1 to 4 is unknown.
- Other load: Chrome, system processes and two single-core Python jobs of the other project were seen. The two jobs overlapped runs 5 and 6.
- No run was dropped or repeated. Without run 4, the new median is at most 130.9 s whatever a replacement would take. Against the fastest old run (176.9 s) the new median is still 26.0% shorter.
- `measurements.md` reports 44% for `91aa6dba7`, before the pause-test fix and under different load.

## 2. 改動前後執行的測試項目相同，沒有刪除、略過或放寬任何檢查；為新行為增加的測試除外。
- Collected ids, first run (`--collect-only` per pytest session of `loom_family_commands`):

| Version | pytest ids | other commands | pytest sessions |
|---|---|---|---|
| origin/main `b1c4343b2` | 4343 | 17 | 19 |
| new `9917221eb` | 4355 | 17 | 19 |

  Nothing is missing in new. It adds 12 ids: 2 in `test_tree_programs`, 2 for the install layout, 8 in `test_run_package_tests`.
- Reused for `45679a30b`: the fix changes only imports and the body of one test, not its parameters or name. Repeated for the changed file: 32 ids in both versions, identical lists.
- Payload list of the pause test: identical to origin/main in the diff.
- Skips: 3 in `code` in both versions, `tests/test_sync_codex_manifests.py:593: set LOOM_AGY_LIVE=1`. The first old run also skipped 5 in `test_adversarial_probes.py:150`, `node or tests/mermaid/node_modules absent`: in a fresh clone the old order installs that folder last. The new order installs it first, so all 281 ran every time.
- Install tests: all old assertions stay. Copies leave out `node_modules`, `__pycache__`, `.pytest_cache` and `pytest-cache-files-*`; no tracked file lies in such a folder.
- First run, `test_pause_metadata_only_suppresses_valid_pauses`: loosened. A wrong pause after the first tool lookup was caught by the old test (`2 failed, 30 passed`) but not by the new one (`32 passed`).
- Re-run: one mutation at a time in `_delivery_stop`, in a clone of each version, then the whole of `test_delivery_stop.py`. Failing tests were the same in both versions every time:

| Mutation | Old | New |
|---|---|---|
| none (control) | 32 passed | 32 passed |
| any task or cron pauses, after the `gh` lookup (first tester's) | 2 failed | 2 failed |
| truthy `stop_hook_active` pauses, after the `gh` lookup | 2 failed | 2 failed |
| truthy instead of `is True`, before the lookup | 2 failed | 2 failed |
| empty `background_tasks` pauses, after `repo_root` | 2 failed | 2 failed |
| any task or cron pauses, at the authorization check | 2 failed | 2 failed |
| crons pause, at the verification check | 2 failed | 2 failed |
| any task or cron pauses, after the local observation | 2 failed | 2 failed |
| truthy flag pauses, at the final decision | 2 failed | 2 failed |
| a task with an invalid id pauses, at the final decision | 2 failed | 2 failed |
| tasks silence the written reply, codex only | 1 failed (codex) | 1 failed (codex) |
| `any()` instead of `all()` over the tasks | 1 failed (claude) | 1 failed (claude) |
| an extra git call replaces the status when tasks are present | 2 failed | 2 failed |

- Why reuse does not loosen it: an answer is reused only for the same arguments, options, folder and environment, and only after an earlier payload really ran the call. Every payload still runs `_delivery_stop` to its end with the original assertion.

## 3. 任何一組失敗時，完整測試回報失敗，並列出所有失敗的組和內容。
- How I tried it (first run): in one clone added a failing pytest test (design), a shell test with exit 7 that sorts first (workflow-shell), and a reference file with an invalid mermaid block (workflow-mermaid); ran the suite once.
- What came back: exit 1 in 118 s.
  - `workflow-mermaid: FAILED`, with `FAIL references/zz-injected.md:3 Parse error on line 2:`
  - `workflow-shell: FAILED`, with the test's stdout and stderr; the later shell tests still ran
  - `design: FAILED`, with the assertion text; 1 failed, 251 passed
  - `workflow-python: passed` (all 17 sessions) and `code: passed` (3011 passed, 3 skipped)
  - closing `Failed groups:` list with exactly those three groups, each with its failing command and exit code

## 4. 新版連續執行三次，結果一致。
- How I tried it: compared the exit codes and the summary of every session in runs 2, 4 and 6 of section 1 by script. Old runs lay between them.
- What came back: exit 0 three times; every session equal: `code` 3011 passed, 3 skipped; `design` 251 passed; `workflow-python` 53, 5, 43, 26, 15, 27, 58, 156, 281, 12, 23, 2, 160, 9, 46, 162 and 12 passed; `workflow-shell` and `workflow-mermaid` passed; 88 `PASS` lines each.
- No hidden failure: no run was repeated, the logs hold no `FAILED` line, and the locked requirements contain no plugin that repeats tests.

## 5. 只跑指定一組的方式和 CI 照常通過。
- How I tried it (re-run): `--loom-family --only <group>` in the clone at `45679a30b`, with the arguments of the CI workflows, on macOS.
- What came back:

| Arguments | Exit | Result |
|---|---|---|
| `code -v` | 0 | 3011 passed, 3 skipped |
| `design -q` | 0 | 251 passed |
| `workflow-python -v` | 0 | 17 sessions, 1090 passed |
| `workflow-shell` | 0 | passed |
| `workflow-mermaid` | 0 | passed |
| `nonsense` | 2 | `unknown Loom group 'nonsense'` |

- First run, still valid because the runner did not change: with the same injected failures, `workflow-shell` exits 7 and `design` exits 1 in old and new, with the same output apart from timings. The other `loom-code-ci` check steps exited 0 locally. The branch does not change `.github`.
- Not tried, needs the PR: the GitHub runs themselves (Linux, Python 3.11, Node 22), the 3 tests behind `LOOM_AGY_LIVE=1` with the installed agy, and the PR floor check.

## Re-run on 2026-12-26, at 45679a30b
- 1: re-tested — first judged now; six alternating runs.
- 2: re-tested — 12 mutations against both versions of the fixed test, its ids collected again; the other ids reused because the fix cannot change them.
- 3: carried over — `git diff --stat 9917221eb..45679a30b` shows neither the runner nor its tests.
- 4: re-tested — first judged now; three complete runs compared.
- 5: re-tested — all five groups run alone again; GitHub CI still waits for the PR.
