# Finalize reuses a checker-run passing package suite — plan
intent: 2026-12-07-finalize-reuse-suite-run@edcaaecb
charter: 1.1

## Current State Evidence
- Forward: `loom-code/scripts/loom_checker/command_handlers/finalize.py:310` — finalize-review always queues the declared package command and executes it, with no lookup of an earlier run.
- Reverse: `loom-code/scripts/loom_checker/attestation.py:307` — publish and land validate each execution's command digest, pass result, and declared package command.
- Error: `finalize.py` execution loop returns `finalize.package-tests` with the output tail when the suite exits nonzero.
- Data: `loom-code/scripts/loom_checker/digest.py:14` functional_content_digest excludes `publication_only_paths` from `loom-code/contract/manifest.yaml:15`.
- Boundary: `loom-code/skills/build/SKILL.md:144` — Build runs the suite itself through the shell, so no checker-owned record of that run exists.

## Task DAG

### Wave 1 — checker

**W1-01 Checker-run package suite with a reuse record**  acceptance: 1, 2, 3
- Files: `loom-code/scripts/loom_checker/command_handlers/package_tests.py`, `loom-code/scripts/loom_checker.py`, `loom-code/tests/test_suite_run_reuse.py`, `loom-code/tests/test_loom_checker_modules.py`
- Test: A1 positive: clean-pass-writes-record; negative: failing-suite-writes-none. A2 positive: rerun-replaces-record; boundary: dirty-tree-or-moved-head-writes-none. A3 positive: intact-record-verifies; negative: edited-or-handwritten-record-rejected.
- Risk: agent-decided — record lives under the git common dir keyed by functional digest, HMAC with a local key; it resists edits, not a deliberate forger holding the key.

**W1-02 finalize-review reuses a matching record**  after: W1-01  acceptance: 1, 2, 3, 4, 5
- Files: `loom-code/scripts/loom_checker/command_handlers/finalize.py`, `loom-code/tests/test_suite_run_reuse.py`, `loom-code/tests/test_loom_attestation.py`
- Test: A1 positive: names-reused-run; negative: no-record-runs. A2 positive: content-change-reruns; boundary: command-change-reruns. A3 positive: valid-record-reused; negative: forged-record-reruns. A4 positive: new-attestation-publishes; boundary: old-attestation-validates. A5 positive: walk-runs-once; negative: changed-walk-reruns.
- Risk: agent-decided — reused execution keeps today's fields plus `reused_run`; `attestation.py` untouched because its validators already accept extra fields.

### Wave 2 — station text and release

**W2-01 Station prose names the checker run and the reuse**  after: W1-02  acceptance: 1, 2
- Files: `loom-code/skills/build/SKILL.md`, `loom-code/skills/closing-review/SKILL.md`, `loom-code/skills/closing-review/README.md`, `loom-code/skills/write-plan/SKILL.md`, `loom-code/agents/implementer.md`, `loom-design/skills/capture-intent/SKILL.md`, `loom-design/skills/write-spec/SKILL.md`, `loom-code/tests/test_simplified_station_text.py`
- Test: A1 positive: build-names-checker-command; negative: no-row-says-always-reruns. A2 positive: review-says-rerun-on-change; boundary: tool-skills-carry-no-table.
- Risk: agent-decided — three station tables change together because `test_simplified_station_text.py` pins one shared row shape.

**W2-02 Release metadata**  after: W2-01  acceptance: 4
- Files: `loom-code/.claude-plugin/plugin.json`, `loom-code/CHANGELOG.md`, `loom-code/README.md`, `loom-code/README.ja.md`, `loom-code/README.zh-TW.md`, `README.md`, `loom-design/.claude-plugin/plugin.json`, `loom-design/CHANGELOG.md`
- Test: A4 positive: test_current_release_metadata_is_synchronized; boundary: loom-design capture-intent contract version pin.
- Risk: agent-decided — loom-code minor (new checker command and station guidance), loom-design patch (table wording); bump before finalize-review per AGENTS.md.

**W2-04 Build prose pin follows the rewritten step 3**  after: W2-01  acceptance: 1
- Files: `loom-code/tests/test_build_mechanical_checks.py`
- Test: A1 positive: test_suite_command_points_to_checker_marker_table; negative: its never-the-first-row denial case.
- Risk: agent-decided — W2-01 reworded step 3; only the split anchor moves, every assertion is preserved.

**W2-03 Graduate the non-hex mac probe**  after: W1-01  acceptance: 2
- Files: `loom-code/tests/test_suite_run_reuse.py`, `loom-code/scripts/loom_checker/command_handlers/package_tests.py`
- Test: A2 positive: test_finalize_executes_without_matching_run; negative: test_edited_or_handwritten_record_rejected (non-ASCII mac case).
- Risk: agent-decided — the adversary's probe caught a TypeError on a non-ASCII mac; the forged-record case carries it into the suite; preserves existing coverage.

## Simplicity check
- Drop `attestation.py` edits; validators already accept an extra `reused_run` field — taken
- Fold the record module into `command_handlers/package_tests.py`; finalize imports its lookup — taken
- Replace HMAC with a plain digest — declined: an edited record could be re-hashed, failing A3

## Questions asked
① — consequence — 「這份內容 OK 嗎？回『好』我就寫入確認並 commit」 (answered: 好)

## Risks
1. Reuse trusts the record's environment: a dependency upgraded between Build's run and finalize is not re-tested; CI remains the outside check.
2. Build now waits on the checker for the whole suite (about eight minutes in iCHEF); stations may run it in the background, unchanged from today.
3. user-decided — automatic publication authorized at decision point ①; merge stays a separate decision.
