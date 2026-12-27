# 完整測試在任何時間點取消都立刻停止並列出失敗 — acceptance test evidence

Tried on 2026-12-27, in a clean copy of the project at 74a2db3137cd8188c25733412930224922d6a32c.

Setup, shared by all rows:

- Two fresh `git clone --no-hardlinks` copies in a temporary folder: the tested commit, and the base `3f3053c86` for comparison. macOS, Python 3.12.11, pytest 9.1.1 with xdist 3.8.0, already installed; no dependency was installed. The runner started and worked in the clean copy.
- Small fixture repository run with `--loom-family`: fake `npm` that succeeds, fake `node` that exits 3 (a known failure in the first phase), one design test that fails, `test-a.sh` (either runs for 60 s with a child process, or exits 7), and `test-b.sh`, which leaves a file if it runs. The `code` and `workflow-python` groups are empty.
- Fixed-point cancels: a driver loaded the unmodified script file as `__main__`, with a call in front of each statement of the run and stop functions. At the chosen statement that call sent a real signal to its own process with `os.kill`. No sleep decides when a signal arrives. The same driver ran base and tested commit.
- Plain-command cancels: the script was started normally with no driver, and signalled from outside when fixture files showed the state.
- "Processes left" checks the recorded process ids of `test-a.sh` and its child after the runner ended.

Named tests: `python3 -m pytest tests/test_run_package_tests.py -v -p no:cacheprovider` in the clean copy: `35 passed in 30.24s`. The complete suite was not run here; its command is `python3 scripts/run_package_tests.py --loom-family`.

## 1. 第二次取消發生在停止過程剛開始時，完整測試仍提早停止，不留下執行中的測試，列出已知的失敗，並回報失敗。
- How I tried it: SIGINT while `test-a.sh` ran and the design group had just failed, then SIGTERM at three points of the stop. Also the plain command with SIGINT+SIGINT and SIGTERM+SIGINT, the second sent once `test-a.sh` had received the stop.
- What came back:

| Second cancel arrives | Base | Tested commit |
|---|---|---|
| first step of the stop | still running after 15 s, no list; I killed it, and 2 test processes were left | exit 130 after 0.9 s, full list, none left |
| handler just entered | exit 143, full list, none left | exit 143, full list, none left |
| inside the stop, before the tests are signalled | exit 130, full list, none left | exit 130, full list, none left |
| plain command, INT+INT | exit 130, full list, none left | exit 130, full list, none left |
| plain command, TERM+INT | exit 143, full list, none left | exit 143, full list, none left |

List of the tested commit in the first case (paths shortened):

```text
SENT SIGINT before _run_every_group: heading, failures, text = future.result() (hit 4)
SENT SIGTERM before stop_once: commands.stop() (hit 1)
Failed groups:
- workflow-mermaid
    node loom-workflow/tests/mermaid/validate_mermaid.mjs (exit 3)
- design
    python3 -m pytest loom-design/tests -q (exit 1)
- workflow-shell
    bash .../test-a.sh (interrupted: exit 0)
    bash .../test-b.sh (not run: interrupted)
```

- Evidence: output above, and `test_second_signal_does_not_break_the_stop`, `test_interrupted_full_run_leaves_no_test_process[2]` and `[15]`, all passed.
- Sweep on the tested commit: one cancel, or a second cancel where the point is only reached after a first, before every statement reached once the handlers are installed. With the long test: 48 points, 0 bad. With short tests: 35 points, 0 bad. "Good" means it ended by itself, had a nonzero exit, listed all three failing groups and left no process.
- Sweep correction: the first attempt showed 8 bad points because my driver sent no first cancel for points only reachable after one. I stopped it, corrected the driver and ran the whole sweep again; the figures are from that run.

## 2. 各組正要開始時取消，完整測試提早停止，列出已知的失敗，並回報失敗。
- How I tried it: SIGTERM directly after the 1st, 2nd and 5th of the five groups was submitted.
- What came back:

| Cancel right after | Base | Tested commit |
|---|---|---|
| group 1 (first phase) | exit 143, no list | exit 143 after 0.3 s, all 3 groups that have commands listed |
| group 2 (first of the second phase) | exit 143, only `workflow-mermaid` listed | exit 143 after 0.3 s, all 3 listed |
| group 5 (last) | exit 143, only `workflow-mermaid` listed | exit 143 after 0.4 s, all 3 listed |

`test-b.sh` never ran and no process was left. Commands not started read `(not run: interrupted)`. The sweep in section 1 also covers groups 3 and 4.
- Evidence: `test_signal_while_groups_are_submitted_lists_every_group` for `workflow-mermaid`, `code` and `workflow-shell`, passed.
- Limit: I did not try a cancel before the runner installs its signal handling, when no test has started and no failure is known.

## 3. 各組都跑完、正要列出失敗時取消，失敗清單仍完整，並回報失敗。
- How I tried it: short tests, SIGTERM just before the list is printed; and SIGINT inside the printing function just before it writes.
- What came back: base: exit 143 and exit 130, no list in either. Tested commit: exit 1 in both, with the same three entries as a run with no cancel (`validate_mermaid.mjs (exit 3)`, `test-a.sh (exit 7)`, design `(exit 1)`).
- Evidence: `test_signal_after_every_group_ended_keeps_the_result[failure]` and `[no-failure]` (stays exit 0 when nothing failed), passed.

## 4. 執行程式的說明寫明：Mermaid 套件安裝失敗時，會略過需要它的兩個檢查。
- How I tried it: read the description at the top of `scripts/run_package_tests.py` on both commits, and ran the test for the behaviour.
- What came back: tested commit: "Every group runs to its end whatever fails, except that the two Mermaid validators are skipped when the `npm ci` they need fails." Base had only "Every group runs to its end whatever fails".
- Evidence: `test_full_run_finishes_every_group_and_lists_each_failure` (npm absent, neither validator runs, the other groups finish), passed.

## 5. 完整 package 測試和 CI 通過，既有測試沒有刪除或放寬。
- How I tried it: collected all pytest ids on both commits with each commit's own runner inventory, compared the other commands, and compared the functions of the one changed test file.
- What came back:

```text
pytest ids: base 4355 head 4362
removed: none
other commands: base 17 head 17 identical: True
functions gone from tests/test_run_package_tests.py : none
existing functions whose code differs: ['test_interrupted_full_run_leaves_no_test_process']
```

- The 7 added ids are all in `tests/test_run_package_tests.py`. In the one existing function that differs, the diff moves the shell script text, the `mv` stand-in and the "still running" check into shared names; their content and every assertion, including the 5 s limit, are unchanged. The only files changed outside `docs/` are the runner and this test file.
- Complete package suite, added by the orchestrator after the tester finished: `loom-python --repair package-tests 2026-12-27-package-suite-double-cancel` at 74a2db313 printed `package-tests: passed`, exit 0.
- Pending: GitHub CI (no result seen).
