# Build verification

Date: 2026-12-07. Functional implementation: `713fc74785aaa7328a72dc6b9ad8dfdfdaa320b2`.
Adversarial evidence-only commit: `28e5956b76b5cca465bc8c4fce87706d36b21671`.
Base: `b38247ab4bbed44b4fd78351fc8e314303499f64`.

- Focused implementation checks: 38 passed; manifest synchronization and whitespace checks passed. Reader scripts were unchanged.
- `loom-python --repair sync-trunk`: up to date before adversarial checks and again before closing review; no commit added.
- Complete package command: `uv run --isolated --with-requirements requirements-package-tests.lock python scripts/run_package_tests.py --loom-family -q`.
- Observed complete command exit: 0. The code group reported 3060 passed in 163.32s; the runner continued through design, workflow, file-preview, root and shell surfaces. Some pre-existing optional tests were skipped; no failed test was reported.
- The run printed Node module-type warnings and a temporary npm dependency audit summary (2 low and 2 high). These were not suite failures and were not repaired as part of this guidance-only change.
- Adversary: 6 behavioral decision attack points, 0 succeeded, 0 executable programs committed; see `adversarial-report.md` for synthetic-observation scope and exact no-program reason. No unresolved findings.
- No executable reader behavior changed, so no new executable RED/GREEN test was introduced. Independent behavioral acceptance and fresh skill review verify the prose change.

The full command ran through the supported host escalation because isolated dependency/cache access is restricted in the sandbox. No unrelated installation settings were changed.
