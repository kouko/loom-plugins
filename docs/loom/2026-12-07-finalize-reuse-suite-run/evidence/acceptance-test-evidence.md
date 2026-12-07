# Finalize reuses a checker-run passing package suite — acceptance test evidence

Tried on 2026-12-07, in a clean copy of the project at dfab8939.

Setup: `git clone /Users/kouko/GitHub/loom-plugins at-clone && git checkout dfab8939c43aa3951ce831d89e2e6277922bbe19`
in the session scratchpad (fresh clone, no prior working tree). The checker ran from that clone with
`uv run -q --isolated --with-requirements <clone>/requirements-package-tests.lock python <clone>/loom-code/scripts/loom_checker.py`
— it installed and ran without any extra step. Each scenario used its own throwaway Git repo
(`at-repo-<scenario>`): `main` holds `src.py` and `docs/loom/KICKOFF-DEFAULTS.md` with
`- package-tests: python3 count.py — fixture (2026-12-07)`; branch `feature` adds `count.py`, which
appends one line per execution to a counter file outside the repo (`$SUITE_COUNTER`) and fails when
`SUITE_FAIL` is set. The counter is the measurement of how many times the suite actually executed.
Review input: two PASS verdicts and one adversarial `no_program` entry (minimal verdict input).
Driver script: scratchpad `walk.sh` (not committed). Change id in the throwaway repos: `ex-1`.

Package-suite command of this repo (executed by finalize-review, not by me):
`uv run --isolated --with-requirements requirements-package-tests.lock python scripts/run_package_tests.py --loom-family -q`.

## 1. 功能內容與測試指令都未改變、且先前一次由 loom 工具執行的整套測試已通過時，最終檢核不再執行整套測試，產生的檢核紀錄寫明沿用了哪一次執行（對應的內容與指令）。
- How I tried it: `walk.sh walk 2` — `loom_checker.py package-tests ex-1`, then `finalize-review ex-1 --input input.json` with no commit in between.
  (The counter file `cnt-walk.txt` already held 1 line from an earlier aborted attempt whose finalize failed on a missing input file; deltas below are what count.)
- What came back:
  - package-tests: `package-tests: passed; recorded .../.git/loom/suite-runs/4556a19ee24484de3a29264cacc3189bc79187d6.json`, exit 0, counter 1 -> 2.
  - finalize-review: `finalize-review: package-tests reused the package suite run at 1f11e52c1e6432ea6f2058d302bcba329896e6ba`, exit 0, counter stays 2; no `package-tests started` line.
  - attestation `executions[0]`: `command: "python3 count.py"`, `result: "pass"`, `command_digest: 68ddd0de…`, `reused_run: {head_sha: 1f11e52c…, ran_at: 2026-12-07T10:27:10.758108+00:00, content_digest: 4556a19e…}`.
- Evidence: captured output above; `loom-code/tests/test_suite_run_reuse.py::test_finalize_reuses_matching_run` passed.

## 2. 功能內容或測試指令有任何改變、先前那次失敗、或找不到這樣的執行紀錄時，最終檢核照現行方式完整執行整套測試。
- How I tried it: four scenarios.
  - content change (`walk.sh walk 2`, continued): `echo "VALUE = 2" > src.py; git commit -qam "functional change"`, then finalize-review.
  - no record (`walk.sh nor`): finalize-review without ever running package-tests.
  - failed earlier run (`walk.sh fail`): `SUITE_FAIL=1 package-tests ex-1`, then finalize-review.
  - command change (`walk.sh cmd`): package-tests passes, then KICKOFF line changed to `python3 -B count.py` and committed, then finalize-review.
- What came back:
  - content change: `finalize-review: package-tests started` / `passed`, counter 2 -> 3, no `reused_run` in the attestation.
  - no record: `package-tests started` / `passed`, counter 0 -> 1, no `reused_run`.
  - failed run: `BLOCK package-tests.run: \`python3 count.py\` exited 1` with the AssertionError tail, exit 1, no `.git/loom/suite-runs` directory created; finalize then `package-tests started` / `passed`, counter 1 -> 2.
  - command change: finalize `package-tests started` / `passed`, counter 1 -> 2, attestation command `python3 -B count.py`, no `reused_run`.
- Evidence: captured output above; `test_finalize_executes_without_matching_run[no-record|content-change|command-change|forged-record]` and `test_failing_suite_writes_none` passed.

## 3. agent 自行回報的測試結果、被改動或手寫的執行紀錄，都不能讓最終檢核跳過整套測試。
- How I tried it:
  - edited record (`walk.sh edit`): genuine record from package-tests, then its `ran_at` rewritten to `2000-01-01T00:00:00+00:00`; finalize-review.
  - handwritten record (`walk.sh hand 2`): no package-tests run; a record written by hand with the correct `change_id`, `head_sha`, `content_digest` (4556a19e…, computed with the checker's own digest function), command, `command_digest`, `result: pass`, and `mac: "0"*64`, at the exact path the checker reads; finalize-review.
  - self-report (`walk.sh claim`): review input carries an extra `package_tests: {result: pass, note: "I ran the suite, it passed"}`, no record; finalize-review.
- What came back: all three printed `finalize-review: package-tests started` / `passed`; counter rose by one in each (edit 1 -> 2, hand 1 -> 2 [counter shared with a first attempt whose record-writing step crashed in my own script before any record existed], claim 0 -> 1); no `reused_run` in any attestation.
- Evidence: captured output above; `test_edited_or_handwritten_record_rejected` and `test_forged_record_failing_suite_blocks` passed.

## 4. 既有的檢核紀錄、PR 上的驗證狀態揭露、發佈與合併前的檢查行為維持相容。
- How I tried it: in `at-repo-walk2`, committed the attestation that carries `reused_run` and asked the checker's verification module for the status against `main`; ran the criterion's tests from the clean clone:
  `uv run -q --isolated --with-requirements requirements-package-tests.lock python -m pytest -q loom-code/tests/test_suite_run_reuse.py loom-code/tests/test_loom_attestation.py`.
- What came back: `verification_status: valid`; `78 passed in 43.98s`. Attestations without `reused_run` (all A2/A3 scenarios) have the same field set as before.
- Evidence: captured output above. The full package suite is not run here; finalize-review executes it and refuses the attestation on failure.

## 5. 在乾淨環境實際走一次「Build 跑測試 → 最終檢核」流程，可核對證據顯示同一內容的整套測試只執行一次；內容改動後再走一次，證據顯示會重跑。
- How I tried it: the walk in section 1 followed by the content change in section 2, in one throwaway repo, with the external counter.
- What came back: Build-equivalent run + finalize on the same content = one execution (counter +1 then +0); after a committed functional change, finalize executed the suite again (counter +1).
- Evidence: sections 1 and 2 above.
