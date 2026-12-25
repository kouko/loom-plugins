# Default to parallel dispatch for independent subagent work — plan
intent: 2026-12-25-parallel-subagent-dispatch-default@7972c2893
charter: 1.1

## Current State Evidence
- Forward: `loom-code/skills/build/references/implementation.md:20-23` marks concurrent implementer dispatch as `optional` instead of checking for independent work first.
- Reverse: `loom-code/skills/closing-review/references/acceptance.md:7-14` instructs dispatching a single `acceptance-tester` without splitting independent Acceptance lines.
- Error: `loom-code/skills/closing-review/references/reviewer-dispatch.md:6-10` does not instruct dispatching all `data.reviewer_floor` distinct reviewers in parallel in the same turn.
- Data: Real `ekotoba` session (2026-12-23..25, 367 Agent calls) required 8 explicit user prompts before splitting independent work across subagents.
- Boundary: `loom-code/.claude-plugin/plugin.json` is at `3.126.3`; `AGENTS.md` requires a patch bump (`3.126.3` -> `3.126.4`), synced manifests, READMEs, CHANGELOG, and pin test.

## Task DAG

### Wave 0
**W0-01 Default to parallel dispatch in Build, acceptance, and reviewer-dispatch**  acceptance: 1, 2, 3, 4
- Files: loom-code/skills/build/references/implementation.md, loom-code/skills/closing-review/references/acceptance.md, loom-code/skills/closing-review/references/reviewer-dispatch.md, loom-code/tests/test_engineering_quality_contract.py
- Test: A1 positive: test_parallel_dispatch_defaults_and_boundaries; negative: test_parallel_dispatch_defaults_and_boundaries. A2 positive: test_parallel_dispatch_defaults_and_boundaries; negative: test_parallel_dispatch_defaults_and_boundaries. A3 positive: test_parallel_dispatch_defaults_and_boundaries; boundary: test_parallel_dispatch_defaults_and_boundaries. A4 positive: test_runtime_contracts_do_not_reference_private_standards; boundary: test_external_review_without_choice_sends_nothing.
- Risk: Minimal guidance edits to three existing files and one focused test in `test_engineering_quality_contract.py`; agent-decided to keep fresh-context, single canonical report, and overlap/dependency sequentiality intact.

### Wave 1
**W1-01 Bump loom-code patch version and sync release metadata**  after: W0-01  acceptance: 4
- Files: loom-code/.claude-plugin/plugin.json, loom-code/CHANGELOG.md, loom-code/README.md, loom-code/README.ja.md, loom-code/README.zh-TW.md, README.md, loom-code/tests/test_write_plan_station_text.py
- Test: A4 positive: test_current_release_metadata_is_synchronized; boundary: test_all_eligible_codex_manifests_in_sync.
- Risk: AGENTS.md requires patch bump (`3.126.3` -> `3.126.4`), `scripts/sync_codex_manifests.py --all`, README updates, CHANGELOG entry, and pin test.

## Simplicity check
- none found

## Questions asked
- ① — what — 這樣的需求與驗收條件是否符合你的意思？確認後我就建立分支、定案並繼續規劃與實作。

## Risks
1. Guidance must never tell agents to run overlapping file edits or producer/consumer tasks in parallel, and must preserve fresh-context independence and canonical `acceptance-test-report.md`.
2. Only `loom-code` and root `README.md` are modified; `loom-design` and `loom-workflow` stay untouched.
