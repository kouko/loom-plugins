# Independent skill procedures — plan
intent: 2026-12-14-skill-capability-boundaries@0469bec0
charter: 1.1

## Current State Evidence
- Forward: loom-code/skills/external-review/SKILL.md:125 selects tools before execution.
- Reverse: loom-workflow/skills/independent-advisor/references/report-contract.md:87 depends on the entry's explore procedure.
- Error: loom-workflow/skills/handoff/SKILL.md:130 classifies unsafe and advisory mismatches.
- Data: loom-code/skills/coding-style/SKILL.md:81 and :106 repeat formatter choices.
- Boundary: loom-code/skills/write-plan/SKILL.md:128 loads a plugin-level result guide.

## Task DAG
### Wave 1 — Independent procedure boundaries

**W1-01 Isolate external-review procedures** after: none acceptance: 1, 2, 3
- Files: loom-code/skills/external-review/, loom-code/tests/, directly affected consumers of external-review rules
- Test: A1 positive: external-review-owner; negative: misplaced-rule. A2 positive: edit-add-remove; negative: residual-reference. A3 positive: tool-selection; negative: refused-execution. Reuse test_external_review.py, cover untested independent changes.
- Risk: agent-decided — Keep executor consent common and isolate selection and evidence per tool without altering runner API. Preserve test_external_review.py coverage.

**W1-02 Isolate handoff procedures** after: none acceptance: 1, 2, 3
- Files: loom-workflow/skills/handoff/, loom-workflow/tests/, directly affected consumers of handoff rules
- Test: A1 positive: handoff-owner; negative: misplaced-rule. A2 positive: edit-add-remove; negative: residual-reference. A3 positive: resume-tiers; negative: unverified-resume. Reuse test_handoff_skill_md.py, cover untested independent changes.
- Risk: agent-decided — Keep tier semantics in schema to avoid conflicting interpretations between writing and resuming. Preserve test_handoff_skill_md.py coverage.

**W1-03 Isolate coding-style procedures** after: none acceptance: 1, 2, 3
- Files: loom-code/skills/coding-style/, loom-code/tests/, directly affected consumers of coding-style rules
- Test: A1 positive: coding-style-owner; negative: misplaced-rule. A2 positive: edit-add-remove; negative: residual-reference. A3 positive: formatter-selection; negative: absent-tool. Reuse test_coding_style_contract.py, cover untested independent changes.
- Risk: agent-decided — Move formatter instructions with each language so changes cannot leave stale self-checks. Include using-loom-code routing. Preserve test_coding_style_contract.py coverage.

**W1-04 Isolate git-memory procedures** after: none acceptance: 1, 2, 3
- Files: loom-workflow/skills/git-memory/, loom-workflow/tests/, directly affected consumers of git-memory rules
- Test: A1 positive: git-memory-owner; negative: misplaced-rule. A2 positive: edit-add-remove; negative: residual-reference. A3 positive: caller-owned-pr; negative: privacy-refusal. Reuse test_loom_delegation.py, cover untested independent changes.
- Risk: agent-decided — Retain common privacy requirements and place each composition rule with its carrier to avoid double footers. Preserve test_loom_delegation.py coverage.

**W1-05 Isolate loom-herdr procedures** after: none acceptance: 1, 2, 3
- Files: loom-workflow/skills/loom-herdr/, loom-workflow/tests/, directly affected consumers of loom-herdr rules
- Test: A1 positive: loom-herdr-owner; negative: misplaced-rule. A2 positive: edit-add-remove; negative: residual-reference. A3 positive: selected-session; negative: wrong-pane. Reuse test_skill_md.py, cover untested independent changes.
- Risk: agent-decided — Separate operations because inspecting a tab cannot inherit conversation permissions. Preserve test_skill_md.py coverage.

**W1-06 Isolate write-plan procedures** after: none acceptance: 1, 2, 3
- Files: loom-code/skills/write-plan/, loom-code/tests/, directly affected consumers of write-plan rules
- Test: A1 positive: write-plan-owner; negative: misplaced-rule. A2 positive: edit-add-remove; negative: residual-reference. A3 positive: vendor-suggest; negative: missing-lint. Reuse test_write_plan_station_text.py, cover untested independent changes.
- Risk: agent-decided — Localize required guidance with parity checks and separate unrelated defaults. Keep plugin executables shared. Preserve test_write_plan_station_text.py coverage.

**W1-07 Isolate independent-advisor procedures** after: W1-01 acceptance: 1, 2, 3
- Files: loom-workflow/skills/independent-advisor/, loom-workflow/tests/, directly affected consumers of independent-advisor rules
- Test: A1 positive: independent-advisor-owner; negative: misplaced-rule. A2 positive: edit-add-remove; negative: residual-reference. A3 positive: blind-comparison; negative: missing-packet. Reuse test_independent_advisor_readmes.py, cover untested independent changes.
- Risk: agent-decided — Preserve external-review public handoff and shared consent. Isolate comparison rules because audits prohibit proposers. Preserve test_independent_advisor_readmes.py coverage.

### Wave 2 — Integration

**W2-01 Verify portable ownership across all seven skills** after: W1-01, W1-02, W1-03, W1-04, W1-05, W1-06, W1-07 acceptance: 2, 4, 5
- Files: tests/test_skill_capability_boundaries.py, directly affected cross-plugin checks, docs/loom/2026-12-14-skill-capability-boundaries/evidence/
- Test: A2 positive: real-mutations; negative: leaked-rule. A4 positive: isolated-copy; negative: dangling-link. A5 positive: public-entry; negative: private-link-and-copy-drift. Extend flatness coverage for dependencies and ownership.
- Risk: agent-decided — use one shared test harness for identical mutation operations. Exercise actual routes in temporary copies, preserve test_skill_folder_flatness.py and cross-consent checks.

**W2-02 Synchronize affected releases** after: W2-01 acceptance: 4
- Files: README.md, loom-code/ release metadata, loom-workflow/ release metadata, both CHANGELOG and localized README sets, loom-code/tests/test_write_plan_station_text.py, loom-workflow/tests/scripts/test_release_metadata.py
- Test: A4 positive: synchronized-versions; negative: stale-pin. Reuse metadata tests.
- Risk: agent-decided — minor versions for changed station guidance, regenerate manifests from Claude metadata and preserve both pin tests.

## Simplicity check
- none found

## Questions asked
① — what — 確認以上目標與授權嗎？
① — what — 確認按修訂後的目標執行，並於審查通過後自動開立 PR，合併另行確認嗎？

## Risks
1. user-decided — keep seven skills self-contained with public collaboration only, shared plugin tools and checked copies. Publication authorized, merge separate.
2. agent-decided — protect authorization and privacy using paired local fixtures against 2f26540f9 and independent negative checks. No live external calls or mutations of existing sessions.
