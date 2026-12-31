# Trim repeated content in write-plan's other reference files — plan
intent: 2026-12-31-trim-write-plan-references@3a412aec
charter: 1.1

## Current State Evidence
- Forward: `loom-code/skills/write-plan/references/` holds the ten files, 3,848 words by `wc -w` at c925e3bd.
- Reverse: byte-identical copies live in build, closing-review, capture-intent and write-spec; `tests/test_skill_capability_boundaries.py` and `loom-design/tests/spec/test_capture_intent_contract.py` compare them.
- Error: per-change cancellation is stated in `second-vendor-record.md` and `second-vendor-fixed.md`; "no second question" appears in ask, record and fixed.
- Data: resolver field names in the dispatch guides must equal `dispatch_profile.py` constants; `test_dispatch_profile_contract.py` checks them.
- Boundary: decisions 3ccfaa90 (work order), 73dcfbfc (reviewer names), 145757d5 (cancellation) are kept; none is replaced.

## Task DAG

### Wave 1 — one group of files per task

**W1-01 Second-vendor files**  acceptance: 2, 3, 5
- Files: loom-code/skills/write-plan/references/second-vendor*.md, loom-code/tests/test_write_plan_second_vendor.py, loom-code/tests/test_review_convergence_contract.py, loom-code/tests/test_write_plan_station_text.py, loom-code/skills/closing-review/references/external-dispatch.md, docs/loom/2026-12-31-trim-write-plan-references/evidence/rules.md
- Test: A2 positive: every_rule_placed; negative: dropped_rule_named. A3 positive: consent_first; negative: agent_never_selects. A5 positive: steps_in_use_order; negative: no_forward_jump.
- Risk: agent-decided — keep the five files because each setting loads only its own. Existing consent and cancellation tests keep their coverage unchanged.

**W1-02 Dispatch guides and their copies**  after: W1-01  acceptance: 2, 4, 5
- Files: loom-code/skills/*/references/dispatch-*.md, loom-code/tests/test_dispatch_profile_contract.py, docs/loom/2026-12-31-trim-write-plan-references/evidence/rules.md
- Test: A2 positive: every_rule_placed; negative: dropped_rule_named. A4 positive: copies_identical; negative: changed_copy_detected. A5 positive: steps_in_use_order; negative: no_forward_jump.
- Risk: agent-decided — field lists stay in the guide, not in script help, because an agent needs them before it can call the script. The documented-values test keeps its coverage.

**W1-03 Host tool guides, station summary and their copies**  after: W1-02  acceptance: 2, 4, 5
- Files: loom-code/skills/*/references/antigravity-tools.md, loom-code/skills/*/references/opencode-tools.md, loom-code/skills/write-plan/references/station-summary.md, loom-design/skills/*/references/station-summary.md, loom-code/tests/test_agy_tool_mapping.py, loom-code/tests/test_simplified_station_text.py, loom-design/tests/spec/*.py, docs/loom/2026-12-31-trim-write-plan-references/evidence/rules.md
- Test: A2 positive: every_rule_placed; negative: dropped_rule_named. A4 positive: copies_identical; negative: changed_copy_detected. A5 positive: steps_in_use_order; negative: no_forward_jump.
- Risk: agent-decided — summary keeps station, artifact and who decides; checker ids stay with each station and `--list-rules`. Tests needing removed cells narrow, with the reason in the rules file.

### Wave 2 — release

**W2-01 Versions of both plugins**  after: W1-03  acceptance: 1, 6
- Files: loom-code/**/plugin.json, loom-design/**/plugin.json, loom-*/package.json, loom-*/README*.md, loom-*/CHANGELOG.md, README.md, loom-code/tests/test_write_plan_station_text.py, loom-design/tests/spec/test_capture_intent_contract.py
- Test: A1 positive: ten_file_total_falls_1200; boundary: total_just_short_refused. A6 positive: rule_count_equal; negative: no_new_mechanism.
- Risk: agent-decided — minor versions, numbered after the latest trunk release at that moment because other changes to loom-code are open.

## Simplicity check
- One rule record with a section per group instead of three files — taken
- Check the word total once, after all groups land — taken

## Questions asked
① — consequence — 照這兩份需求開始，同時做「刪重複」和「改成原則」嗎？

## Risks
1. user-decided — runs beside the principles change; each pull request is merged only after the user is asked (2026-12-31).
2. Shorter text may still change what an agent does; reviewers compare every rule with its old wording.
