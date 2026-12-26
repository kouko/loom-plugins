# Faster package suite — plan
intent: 2026-12-26-faster-package-suite@3511019fc
charter: 1.1

## Current State Evidence
- Forward: `scripts/run_package_tests.py` `main` runs every command in sequence and stops at the first failure; idle group times were 132, 12, 21, 4 and 2 seconds.
- Reverse: CI calls the runner with `--only <group>`; `package-tests` and finalize-review run the whole family and read only its exit code.
- Error: `helpers.tree_programs` starts one `git show` per file; the change-store test makes 3,774 git calls. Two `test_delivery_stop.py` cases start 4,400 processes.
- Data: `tests/test_loom_plugin_install_layout.py` copies whole plugins, ignored `node_modules` and `__pycache__` included, while other groups delete or reinstall those folders.
- Boundary: `test_wait_nonfinite_arguments.py` allows 0.5 seconds including Python startup, so CPU load can fail it.

## Task DAG

### Wave 1 — less repeated work

**W1-01 Read program markers in one git call**  after: none  acceptance: 2
- Files: loom-code/scripts/loom_checker/helpers.py, loom-code/tests/test_tree_programs.py
- Test: A2 positive: same-programs-found; negative: many-files-few-git-calls.
- Risk: agent-decided: `tree_programs` reads blobs through one `git cat-file --batch` in bytes mode. Results stay identical, leading whitespace and quoted names included; coverage in test_adversarial_probe_cap_coverage.py and test_selection_finalize.py is preserved.

**W1-02 Check malformed pauses without restarting identical processes**  after: none  acceptance: 2
- Files: loom-code/tests/test_delivery_stop.py
- Test: A2 positive: every-malformed-pause-still-blocks; negative: valid-pause-suppresses.
- Risk: agent-decided: every payload runs `_delivery_stop` to its end with the original assertion. The first payload really runs each process; later ones reuse answers to identical `subprocess.run` calls, since the repository stays unchanged. Existing coverage preserved.

**W1-03 Copy plugins as an install delivers them**  after: none  acceptance: 2
- Files: tests/test_loom_plugin_install_layout.py
- Test: A2 positive: installed-layout-unchanged; boundary: ignored-folders-not-copied.
- Risk: agent-decided: skip `node_modules`, `__pycache__` and `.pytest_cache`, which git ignores, and `pytest-cache-files-*`, which is untracked, not ignored; no install delivers them. Existing assertions and coverage stay.

### Wave 2 — run groups together

**W2-01 Run the groups concurrently**  after: W1-03  acceptance: 3, 5
- Files: scripts/run_package_tests.py, tests/test_run_package_tests.py
- Test: A3 positive: two-failing-groups-both-listed; boundary: one-group-fails-others-finish. A5 positive: only-group-unchanged; negative: unknown-group-refused.
- Risk: agent-decided: whole mermaid group first, then the others together, bytecode writing off; `--only` unchanged. Measure the 0.5-second test under load; with a thin margin, run workflow-python last. Existing coverage preserved.

**W2-02 Measure and record**  after: W1-01, W1-02, W2-01  acceptance: 1, 2, 4
- Files: docs/loom/2026-12-26-faster-package-suite/evidence/measurements.md
- Test: A1 positive: median-of-three-alternating; boundary: idle-machine-only. A2 positive: same-test-ids; negative: missing-id. A4 positive: three-equal-runs; negative: differing-counts.
- Risk: agent-decided: compare collected test ids by script; record load before each run; revert any edit that shows no gain. Below one quarter, report the numbers and let the user decide.

**W2-03 Release loom-code 3.132.1**  after: W2-02  acceptance: 5
- Files: loom-code/**/p*.json, loom-code/*.md, README.md, loom-code/tests/test_write_plan_station_text.py
- Test: A5 positive: release-metadata-synchronized; negative: stale-version-string.
- Risk: agent-decided: patch bump. Another open branch may take the same number; sync the trunk first and take the next free one.

## Simplicity check
- Turn bytecode writing off for concurrent groups instead of guarding each copying test — taken
- Run the whole mermaid group first instead of splitting out `npm ci` — taken
- Leave the change-store test file unedited — taken
- Reuse the existing `resolve_publish_executable` stub for repeated payloads — declined: acceptance testing showed that it hides a wrong pause after the first lookup
- Decide workflow-python's place by measurement, not by waiting for a failure — taken

## Questions asked
① — what — 這是你要的嗎？

## Risks
1. user-decided — do both approaches, measure each, and keep only edits that help; a group that cannot safely overlap stays sequential.
2. Concurrent groups can expose hidden shared state as rare failures; three equal runs are required, and any single failure is investigated, never dismissed by a rerun.
3. Another session tests in a sibling worktree on this machine; timings taken under its load are invalid.
4. `loom-code/scripts/loom_checker/helpers.py` was not in the confirmed file list, only named as undetermined; the result message must mark it.
