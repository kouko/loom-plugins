# Prevent brittle data and context tests — plan
intent: 2026-12-28-prevent-brittle-data-and-context-tests@654276a6d
charter: 1.1

## Current State Evidence
- Forward: `loom-code/skills/engineering-quality/references/tests-standard.md` defines §1–§6 test rules read by implementer and reviewer.
- Reverse: `loom-code/skills/closing-review/references/lenses.md` (`| tests |` row) enumerates consulted `tests` standard rules.
- Error: `loom-code/tests/test_tests_standard_text.py` pins every rule sentence and verifies SSOT non-duplication.
- Data: `loom-code/.claude-plugin/plugin.json` is version `3.134.0`, synchronized via `scripts/sync_codex_manifests.py --all`.
- Boundary: §2 `known-good literal` applies to small fixed fixtures, distinct from growing real datasets.

## Task DAG
Wave 0: `W0-01` (rule and contract test update).
Wave 1: `W1-01` after `W0-01` (patch version bump and metadata sync).

**W0-01 Add data and context sensitivity rules to tests standard**  after: none  acceptance: 1, 2, 3
- Files: `loom-code/skills/engineering-quality/references/tests-standard.md`, `loom-code/skills/closing-review/references/lenses.md`, `loom-code/tests/test_tests_standard_text.py`
- Test: A1 positive: `test_moved_rules_stated_once_in_standard_only`; boundary: `test_moved_rules_stated_once_in_standard_only`. A2 positive: `test_standard_exists_and_lens_row_cites_it`; negative: `test_moved_rules_stated_once_in_standard_only`. A3 positive: `test_moved_rules_stated_once_in_standard_only`; negative: `test_moved_rules_stated_once_in_standard_only`.
- Risk: Restating rule details in `lenses.md` violates SSOT; agent-decided: keep `lenses.md` as a short pointer phrase only.

**W1-01 Bump loom-code patch version to 3.134.1**  after: W0-01  acceptance: 4
- Files: `loom-code/.claude-plugin/plugin.json`, `loom-code/.codex-plugin/plugin.json`, `loom-code/plugin.json`, `loom-code/package.json`, `loom-code/CHANGELOG.md`, `loom-code/README.md`, `loom-code/README.ja.md`, `loom-code/README.zh-TW.md`
- Test: A4 positive: `test_current_release_metadata_is_synchronized`; negative: `test_current_release_metadata_is_synchronized`.
- Risk: Manual edit of derived manifests causes drift; agent-decided: update `.claude-plugin/plugin.json` then run `scripts/sync_codex_manifests.py --all`.

## Simplicity check
- none found

## Questions asked
① — what — 請問你想做哪一件事？(1 直接開變更 / 2 先盤點現況 / 3 其他)
① — what — 你傾向 1 聚焦補 Data Sensitivity，還是 2 補齊 Data + Context 兩種敏感度？
① — what — 請問上述內容與預期結果確認無誤，可以開始進行嗎？

## Risks
1. Prose-pin test updates could miss SSOT duplication across sibling files; mitigated by `test_moved_rules_stated_once_in_standard_only`.
2. Root `README.md` or `loom-code/tests/test_write_plan_station_text.py` may also pin `3.134.0`; W1-01 will update them via `test_current_release_metadata_is_synchronized`.
