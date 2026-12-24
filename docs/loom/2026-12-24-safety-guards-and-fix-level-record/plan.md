# Guard two safety rules and record fix level — plan
intent: 2026-12-24-safety-guards-and-fix-level-record@b2bed666f
charter: 1.1

## Current State Evidence
- Forward: `loom-code/skills/external-review/SKILL.md:27-29` states no choice sends nothing, runs no model discovery, and a suggestion alone is not a choice.
- Reverse: `loom-code/skills/engineering-quality/references/fixing-standard.md:57` requires asking before spending money, irreversible data actions, changing Requirements or visible behaviour, leaving a bug, or rolling back.
- Error: Inverting either rule passes the existing suite because neither sentence is exercised in `loom-code/tests/test_loom_runtime_skill_commands.py` or `loom-code/tests/test_engineering_quality_contract.py`.
- Data: `loom-code/skills/build/references/fix.md:9-13` requires recording defect class and searched places, omitting the fix level from `fixing-standard.md:6-9`.
- Boundary: `loom-code/tests/test_write_plan_station_text.py` pins `loom-code` release metadata (`CURRENT_VERSION`), and `scripts/sync_codex_manifests.py --all` regenerates derived manifests.

## Task DAG

### Wave 0
**W0-01 Clarify subscription exclusion, require fix level, and add safety tests**  acceptance: 1, 2, 3, 4
- Files: loom-code/skills/engineering-quality/references/fixing-standard.md, loom-code/skills/build/references/fix.md, loom-code/tests/test_engineering_quality_contract.py
- Test: A1 positive: test_external_review_without_choice_sends_nothing; negative: test_external_review_suggestion_not_choice. A2 positive: test_fixing_standard_always_ask_excludes_subscription; negative: test_fixing_standard_irreversible_requires_ask. A3 positive: test_fix_guide_requires_fix_level_record; negative: test_fix_guide_links_three_levels. A4 positive: test_engineering_quality_contract_suite; boundary: test_no_unrelated_prose_regression.
- Risk: Minimal edits to two existing guidance files and one existing test file (`test_engineering_quality_contract.py`); agent-decided to reuse existing prose helpers without adding new checkers or files.

### Wave 1
**W1-01 Bump loom-code patch version and sync release metadata**  after: W0-01  acceptance: 4
- Files: loom-code/.claude-plugin/plugin.json, loom-code/CHANGELOG.md, loom-code/README.md, loom-code/README.ja.md, loom-code/README.zh-TW.md, README.md, loom-code/tests/test_write_plan_station_text.py
- Test: A4 positive: test_current_release_metadata_is_synchronized; negative: test_sync_codex_manifests_in_sync.
- Risk: AGENTS.md requires patch bump, CHANGELOG entry, synced manifests via `scripts/sync_codex_manifests.py --all`, README updates, and pin test before attestation; agent-decided patch bump (`3.126.2` -> `3.126.3`).

## Simplicity check
- Keep all A1/A2/A3 assertions in test_engineering_quality_contract.py and drop test_loom_runtime_skill_commands.py from W0-01 — taken

## Questions asked
- ① — what — 這樣的需求與驗收條件是否符合你的意思？確認後我就建立分支、定案並繼續往下規劃與實作。
- ① — what — 這樣修改後可以嗎？確認後我就建立分支、定案並繼續規劃與實作。

## Risks
1. Semantic assertions for `external-review/SKILL.md`, `fixing-standard.md`, and `fix.md` must fail if obligations are inverted or removed, without locking incidental prose phrasing.
2. Only `loom-code` is modified; `loom-design` and `loom-workflow` stay untouched.
