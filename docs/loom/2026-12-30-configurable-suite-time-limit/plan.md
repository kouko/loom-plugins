# Let a project set the test time limit — plan
intent: 2026-12-30-configurable-suite-time-limit@b774dd8e505b7f879c78fc59d3596ecf89cc8777
charter: 1.1

## Current State Evidence
- Forward: `loom_checker/probes.py` read `LOOM_PROBE_RUN_TIMEOUT` (600 by default) at import; `command_handlers/package_tests.py` and `command_handlers/finalize.py` passed that constant to `subprocess.run`.
- Reverse: only those two commands and `loom-code/tests/test_abuse_failed_program_swap.py` used the variable; no document named it except the roadmap.
- Error: both commands printed the bare `TimeoutExpired` text, which names no way to raise the limit.
- Data: `helpers.kickoff_defaults` already parses one `- <key>: <value> — <reason> (<date>)` line per key; keys are declared in `contract/manifest.yaml`.
- Boundary: `subprocess` raises `OverflowError` for a very large timeout, so the accepted value needs an upper bound.

## Task DAG
Wave 0 adds the setting and its messages with tests and guidance; Wave 1 bumps release metadata. Both were drafted before confirmation, in commit `52e7493`, and match the confirmed intent; the loom-design part of Wave 1 was added after the complete suite found its template copy stale.

**W0-01 Read test-timeout and explain a time-limit stop**  after: none  acceptance: 1, 2, 3, 4, 5, 6
- Files: `loom-code/scripts/loom_checker/`, `loom-code/scripts/loom_checker.py`, `loom-code/contract/manifest.yaml`, `loom-code/contract/templates/KICKOFF-DEFAULTS.md`, `loom-code/skills/build/references/integration.md`, `loom-code/tests/test_declared_test_timeout.py`, `loom-code/tests/test_abuse_failed_program_swap.py`, `docs/loom/ROADMAP.md`
- Test: A1 positive: `declared-limit-stops`; boundary: `adversarial-timeout`. A2 positive: `default-600`; boundary: `no-line`. A3 positive: `hint-shown`; negative: `invalid-hint`. A4 positive: `1500-accepted`; negative: `invalid-blocks`. A5 positive: `variable-ignored`; negative: `no-reference`. A6 positive: `key-declared`; boundary: `template-default`.
- Risk: agent-decided: invalid values block, never fall back; range 1 to 999999. `test_abuse_failed_program_swap.py` keeps its cases, now set through the project line. No earlier decision about the variable was found.

**W1-01 Bump loom-code to 3.141.0 and loom-design to 2.43.1**  after: W0-01  acceptance: 6
- Files: `loom-code/.claude-plugin/plugin.json`, `loom-code/CHANGELOG.md`, `loom-code/README.md`, `loom-code/README.ja.md`, `loom-code/README.zh-TW.md`, `README.md`, `loom-code/tests/test_write_plan_station_text.py`, `loom-design/`
- Test: A6 positive: `release-metadata-synced`; negative: `stale-version-rejected`.
- Risk: agent-decided minor bump because a contract key is added, and loom-design patch bump because its required template copy changes; derived manifests come from `scripts/sync_codex_manifests.py --all`.

## Simplicity check
- validate the limit inside the existing `subprocess.run` handler of `package_tests.py` — declined: progress would say the suite started when it never did

## Questions asked
① — what — 確認這份需求嗎？舊的環境變數要移除還是保留？

## Risks
1. user-decided — remove `LOOM_PROBE_RUN_TIMEOUT`: the limit then has one source that travels with the project; anyone using the variable must write the line instead.
