# Cancel the package suite cleanly at any moment — plan
intent: 2026-12-27-package-suite-double-cancel@a3d6da992
charter: 1.1

## Current State Evidence
- Forward: `scripts/run_package_tests.py` `_run_every_group` raises `SystemExit` from its signal handler and ignores further signals only once the `except` block runs.
- Reverse: `package-tests`, finalize-review and people call the complete run; CI uses `--only`, which never reaches this code.
- Error: a second signal before that block skips `commands.stop()`; a signal during submission leaves `pending` empty; one during the closing list loses it.
- Data: failures reach `failed` only through `report`, so a group missing from `pending` is never listed.
- Boundary: children started while SIGINT is ignored inherit that; a flag in the handler avoids changing the disposition early.

## Task DAG

### Wave 1

**W1-01 Stop once and always list the known failures**  after: none  acceptance: 1, 2, 3, 4, 5
- Files: scripts/run_package_tests.py (entry: `main`), tests/test_run_package_tests.py
- Test: A1 positive: second-signal-in-cleanup; negative: single-signal-unchanged. A2 positive: signal-during-submission; boundary: last-group-submitted. A3 positive: signal-before-list; negative: no-failure-exit-0. A4 positive: docstring-names-exception; negative: npm-failure-skips-validators. A5 positive: existing-cases; negative: one-group-fails.
- Risk: agent-decided: the handler never raises; it sets the flag once and stops commands, then the normal path reports. The error path sets the flag before stopping, else a signal deadlocks. tests/test_run_package_tests.py coverage preserved.

## Simplicity check
- Let the handler stop the commands without raising, so the normal path collects and lists every failure — taken
- Record each group's failures separately for the cancel path — declined: unnecessary once the handler does not raise

## Questions asked
① — what — 要選 A 還是 B？

## Risks
1. user-decided — leave the `loom-code` changelog and version alone; the missing sentence describes only this repository's own runner.
2. user-decided — use the outside review's approach: remember that stopping has begun and ignore later cancels. Its handler raised; the plan review showed that raising still loses failures at two moments.
3. Timing-based tests would be flaky; every new case places its signal at a fixed point in the code, never by sleeping.
