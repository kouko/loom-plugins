# 讓完整測試的時間上限可以由專案設定 — acceptance test evidence

Tried on 2026-12-30, in a clean copy of the project at 4b27450a.

The first pass ran at ef27e1d0 and line 6 failed. The branch then moved to 0203bf75 (template copy fixed) and 4b27450a (main merged, which also changed the finalization code). Every line was run again at 4b27450a. The sections below give those final results; the last section records the earlier passes.

Setup: a fresh clone; `package-tests` and `finalize-review` run from the clone's own checker in small throwaway Git repositories. Each has a real suite command (`python3 suite.py <seconds>`, which writes a marker file when it starts and then sleeps) and, where named, a real adversarial program that sleeps. "suite_ran" below is that marker. Linux only; macOS was not tried.

Install check: following the README, `claude plugin marketplace add <clone>` and `claude plugin install loom-code@loom` in an empty configuration directory reported loom-code 3.142.0, enabled. The installed copy's `package-tests` stopped a 30-second suite at a 3-second limit (exit 1, 3.3s).

## 1. 專案設定寫了 `test-timeout`（1 到 999999 的整數）時，Build 結尾的完整測試、結案時的完整測試和對抗測試程式都以該秒數為上限。
- How I tried it: `- test-timeout: 3 — short (2026-12-30)` with 30-second programs, then with 1-second programs; `900` with 620-second programs; the bounds `1` and `999999`.
- What came back:

```
limit 3, suite 30s:              package-tests    exit=1 elapsed=3.3s suite_ran=yes
limit 3, suite 30s:              finalize-review  exit=1 elapsed=5.3s suite_ran=yes  (BLOCK finalize.package-tests, 3 seconds)
limit 3, adversarial 30s:        finalize-review  exit=1 elapsed=5.1s                (BLOCK finalize.adversarial, 3 seconds)
limit 3, both 1s:                package-tests exit=0; finalize-review exit=0, attestation written
limit 900, suite 620s:           package-tests    exit=0 elapsed=620.4s
limit 900, adversarial 620s:     finalize-review  exit=0 elapsed=622.5s, attestation written
limit 1 and limit 999999, 0s:    package-tests exit=0; finalize-review exit=0
```

- Evidence: output above; `loom-code/tests/test_declared_test_timeout.py` passes, including the case where a wrapped suite's child must stop too.
- Limit: a suite longer than 600 seconds under a raised limit was run through `package-tests`, not through the suite step of `finalize-review`. That step was seen obeying the 3-second limit.

## 2. 專案沒有寫這個設定時，上限仍是 600 秒。
- How I tried it: no `test-timeout` line; 660-second programs, run in real time.
- What came back:

```
suite 660s:        package-tests    exit=1 elapsed=600.4s
suite 660s:        finalize-review  exit=1 elapsed=602.4s  (BLOCK finalize.package-tests)
adversarial 660s:  finalize-review  exit=1 elapsed=602.2s  (BLOCK finalize.adversarial)
each: "was stopped at the time limit of 600 seconds"
```

- Evidence: output above; `test_default_and_declared_values`.

## 3. 測試超過上限時，訊息寫出目前的上限秒數，以及要在哪個檔案寫哪一行來調整。
- How I tried it: read the message of every stop in lines 1 and 2, then followed it: a 4-second suite under limit 3, the line changed to 8, committed, run again.
- What came back:

```
BLOCK package-tests.run: `python3 suite.py 4` was stopped at the time limit of 3 seconds; to raise the limit, set `- test-timeout: <seconds> — <reason> (<date>)` in docs/loom/KICKOFF-DEFAULTS.md
after the edit: package-tests exit=0 elapsed=4.3s; finalize-review exit=0
```

- Evidence: output above; `test_suite_over_declared_limit_fails_and_says_how_to_raise_it`. For comparison, base 6a7385d printed only "execution failed: Command '['python3', 'suite.py', '30']' timed out after 3 seconds".

## 4. 設定值不是 1 到 999999 的整數時，測試不會開始，訊息指出錯誤的值和正確寫法。
- How I tried it: 12 values, each through `package-tests`, `finalize-review` and `finalize-review --check`: `ten`, `0`, `-5`, `1.5`, blank, `1000000`, `0600`, `600s`, full-width `１２`, `1,500`, `+5`, `<seconds>`. Also two `test-timeout` lines (`5` and `6`) through `package-tests`.
- What came back: 36 of 36 runs exit=1 with suite_ran=no, and no adversarial program left its marker. For example:

```
BLOCK package-tests.timeout: test-timeout in docs/loom/KICKOFF-DEFAULTS.md is `ten`; it must be a whole number of seconds from 1 to 999999, written as `- test-timeout: <seconds> — <reason> (<date>)`
BLOCK finalize.test-timeout: test-timeout in docs/loom/KICKOFF-DEFAULTS.md is `1000000`; it must be ...
BLOCK package-tests.timeout: docs/loom/KICKOFF-DEFAULTS.md holds 2 test-timeout lines (`5`, `6`); keep only one, ...
```

  A blank value followed by a reason is shown as `— why (2026-12-30)`.
- Evidence: output above; `test_invalid_limit_stops_before_the_suite_starts`, `test_early_input_check_reports_an_invalid_limit`.

## 5. 設定 `LOOM_PROBE_RUN_TIMEOUT` 不再影響上限，程式與現行文件中不再有這個變數（歷史紀錄與更新紀錄除外）。
- How I tried it: ran with the variable set, then `git grep -n "LOOM_PROBE_RUN_TIMEOUT\|PROBE_RUN_TIMEOUT"` over the whole repository.
- What came back:

```
variable=1, no line, 3s suite and 3s adversarial:  package-tests exit=0; finalize-review exit=0
variable=100, line 3, 30s suite:                   package-tests exit=1 at 3 seconds
variable=garbage, no line:                         package-tests exit=0
```

  The search found the name only in this change's intent and plan, the changelog, the roadmap's "Done" table (which says it is removed), and `test_environment_variable_no_longer_sets_the_limit`, which sets it to prove it is ignored. No program or current guidance reads or names it. On base 6a7385d the same variable set to 3 did stop a suite at 3 seconds.
- Evidence: output above.

## 6. 設定的專案範本和說明列出這個設定的寫法、預設值與適用範圍。
- How I tried it: read both project templates, the contract manifest, `package-tests --help`, `finalize-review --help` and Build's integration guidance; checked that the template's literal line is accepted; ran the template-copy, manifest, grammar and release-metadata tests.
- What came back: both templates hold the same line:

```
- test-timeout: 600 — seconds one test command may run: the complete suite and each adversarial program; this is the default, raise it for a slow suite (<date>)
```

  The manifest declares `<seconds>`, default `600`, range 1 to 999999, and the scope. Both help texts and the Build guidance give the setting and its default. The template's literal line reads as 600.
- Evidence: `tests/test_contract_template_copies.py`, `loom-code/tests/test_contract_manifest.py`, `loom-code/tests/test_kickoff_defaults_grammar.py`, `tests/test_sync_codex_manifests.py`, `loom-design/tests/spec/test_capture_intent_contract.py`, `loom-code/tests/test_write_plan_station_text.py`. Together with `loom-code/tests/test_declared_test_timeout.py`, `loom-code/tests/test_abuse_failed_program_swap.py` and `loom-code/tests/test_suite_run_reuse.py`: 192 passed, 3 skipped. The skipped tests are not used as evidence for any line.

## Earlier passes on 2026-12-30, before 4b27450a
- At ef27e1d0, lines 1 to 5 worked: the same trials gave the same results, and six related test files passed (174 passed).
- At ef27e1d0, line 6 failed. loom-design's copy of the project template, the one `capture-intent` copies into a project, had no `test-timeout` line:

```
FAILED tests/test_contract_template_copies.py::test_copy_matches_original[loom-design/skills/capture-intent/templates/KICKOFF-DEFAULTS.md-loom-code/contract/templates/KICKOFF-DEFAULTS.md]
1 failed, 72 passed, 3 skipped
```

- At 0203bf75, which added that line, the same test passed (110 passed, 3 skipped in the files run).

## Re-run on 2026-12-30, at 4b27450a
- 1: re-tested — the trials in section 1.
- 2: re-tested — the 600-second runs in section 2, in real time.
- 3: re-tested — the messages and the followed hint in section 3.
- 4: re-tested — all 12 values through all three commands.
- 5: re-tested — the three variable values and the search.
- 6: re-tested — both templates, every description and the tests in section 6.
