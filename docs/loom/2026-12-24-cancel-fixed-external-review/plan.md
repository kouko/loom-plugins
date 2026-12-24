# Allow per-change cancellation of fixed external review — plan
intent: 2026-12-24-cancel-fixed-external-review@c229a71d1
charter: 1.1

## Current State Evidence
- Forward: `loom-code/scripts/loom_checker/reviewers.py:selected_outside_family` reads `plan.md` Risks, then `intent` Constraints, then falls back to `docs/loom/KICKOFF-DEFAULTS.md` fixed vendor.
- Reverse: `loom-code/scripts/loom_checker/attestation.py` and `command_handlers/finalize.py` call `selected_outside_family` and `required_reviewer_count` to require an outside verdict.
- Error: `loom-code/scripts/loom_checker/reviewers.py:outside_composition_problems` rejects finalization with `selected outside vendor has no reviewer verdict` when fixed default has no outside verdict.
- Data: `selection-confirmed` regex in `reviewers.py:192` only accepts `claude|codex|gemini`, so cancellation cannot stop fallback to `KICKOFF-DEFAULTS.md`.
- Boundary: `loom-code/tests/test_loom_attestation.py:274-455` tests plan/intent precedence, fenced blocks, HTML comments, and reviewer floor for `selected_outside_family`.

## Task DAG

### Wave 0
**W0-01 Support selection-confirmed: none in selected_outside_family**  acceptance: 1, 2, 4, 5
- Files: loom-code/scripts/loom_checker/reviewers.py, loom-code/tests/test_loom_attestation.py
- Test: A1 positive: test_fixed_default_cancelled_by_none; negative: test_fenced_or_commented_none_ignored. A2 positive: test_fixed_default_without_cancel_requires_outside; negative: test_fixed_default_missing_verdict_rejected. A4 positive: test_reselection_after_none_restores_vendor; boundary: test_plan_selection_overrides_intent_none. A5 positive: test_loom_attestation_suite; boundary: test_reviewer_count_drops_when_cancelled.
- Risk: Modifies `selected_outside_family` covered by `loom-code/tests/test_loom_attestation.py`; preserves all existing cases. Agent-decided: reuse `selection-confirmed: none` instead of adding a new field.

### Wave 1
**W1-01 Document per-change cancellation and closing-review reporting**  after: W0-01  acceptance: 3, 5
- Files: loom-code/skills/write-plan/references/second-vendor-record.md, loom-code/skills/write-plan/references/second-vendor-fixed.md, loom-code/skills/closing-review/SKILL.md, loom-design/skills/capture-intent/SKILL.md, loom-code/tests/test_write_plan_station_text.py
- Test: A3 positive: test_cancel_docs_require_user_instruction_and_handoff_report; negative: test_cancel_docs_forbid_agent_self_skip. A5 positive: test_write_plan_station_text_suite; boundary: test_contract_citations_and_flatness.
- Risk: Touches `loom-code` and `loom-design` skill text; agent-decided to extend existing `selection-confirmed` guidance rather than adding new reference files.

### Wave 2
**W2-01 Bump loom-code and loom-design patch versions and sync release metadata**  after: W1-01  acceptance: 5
- Files: loom-code/.claude-plugin/plugin.json, loom-code/CHANGELOG.md, loom-design/.claude-plugin/plugin.json, loom-design/CHANGELOG.md, README.md, loom-code/tests/test_write_plan_station_text.py, loom-design/tests/spec/test_capture_intent_contract.py
- Test: A5 positive: test_current_release_metadata_is_synchronized; negative: test_sync_codex_manifests_in_sync.
- Risk: AGENTS.md requires patch bump, CHANGELOG entries, synced manifests via `scripts/sync_codex_manifests.py --all`, README updates, and pin tests before closing-review attestation; agent-decided patch bump.

## Simplicity check
- Document cancellation only in closing-review/SKILL.md and drop external-dispatch.md from W1-01 — taken

## Questions asked
- ① — what — 這樣的需求與驗收條件是否符合你的意思？確認後我就建立分支、定案並繼續往下規劃與實作。

## Risks
1. Extending `selected_outside_family` must not weaken fixed-vendor enforcement when `selection-confirmed: none` is absent, fenced, or commented; covered by `loom-code/tests/test_loom_attestation.py`.
2. Agent must never write `selection-confirmed: none` without explicit user cancellation, and must surface cancellation in the closing-review handoff report.
