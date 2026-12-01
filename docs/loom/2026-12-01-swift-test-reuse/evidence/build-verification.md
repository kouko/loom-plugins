# Build verification

Functional target: `58df196bce654e23bdb17f7344d704936dd0e8bb`.
Branch base: `dee532d9faafae3701ceb155977d85255a059519`.

- Installed orchestrator `sync-trunk`: up to date with origin/main at the branch base. Initial sandbox FETCH_HEAD denial was resolved by authorized host execution; the successful observation replaces the earlier unsynced warning.
- Complete suite: `uv run --isolated --with-requirements requirements-package-tests.lock python scripts/run_package_tests.py --loom-family -q`, exit 0. All inventory-selected Python and shell checks completed. Pytest aggregate: 4,246 passed, 5 skipped according to existing configuration. No step was skipped by user instruction. Full local output: `/private/tmp/loom-swift-reuse-build-package.log`.
- Adversary: one program caught two variants before the fix; graduated unchanged to `loom-code/tests/test_swift_same_line_ambiguity.py` (original RED/report at b855d173). W3-01 resolved the finding; subsequent fixes preserved the program unchanged.
- Post-suite adversarial rerun: `uv run --isolated --with-requirements requirements-package-tests.lock python -m pytest loom-code/tests/test_swift_same_line_ambiguity.py -q`, exit 0, 2 passed in 1.82s. Full local output: `/private/tmp/loom-swift-reuse-build-adversarial.log`.
- Focused results and intermediate failures are preserved in task evidence. This is Build evidence, not independent acceptance or closing-review approval.

## Python suite summaries

```text
3048 passed in 129.17s
213 passed in 13.14s
53 passed in 2.59s
64 passed in 11.93s
21 passed in 0.07s
13 passed in 0.03s
13 passed in 0.03s
23 passed in 3.41s
58 passed in 3.21s
125 passed in 2.54s
250 passed, 5 skipped in 1.53s
12 passed in 0.02s
23 passed in 0.04s
2 passed in 0.01s
164 passed in 1.80s
162 passed in 1.59s
2 passed in 0.01s
```
