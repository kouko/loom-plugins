# Remaining skill entrypoints — plan
intent: 2026-12-12-remaining-skill-entrypoints@538ec2d7
charter: 1.1

## Current State Evidence
- Forward: `loom-code/skills/ship/SKILL.md` contains failure-only recovery and cleanup procedures.
- Reverse: `loom-code/hooks/session-start` requires the entry station summary; moving its table cannot remove that obligation.
- Error: `loom-workflow/tests/goal-create/test_skill_md.py` protects host-success and unavailable-tool boundaries.
- Data: `loom-workflow/skills/dbt-model-style/SKILL.md` contains header examples unrelated to bounded CTE-only changes.
- Boundary: `loom-workflow/skills/independent-advisor/SKILL.md` separates owner-governed audit from explore comparisons and preserves external consent.

## Task DAG
### Wave 1 — Freeze and extract sequentially

**W1-01 Preserve ship recovery procedures** after: none acceptance: 1, 2, 3, 4
- Files: loom-code/skills/ship/, loom-code/tests/test_ship_station_text.py, docs/loom/2026-12-12-remaining-skill-entrypoints/evidence/
- Test: A1 positive: entry-account; boundary: relocation-credit. A2 positive: normal-ship; negative: failed-connectivity. A3 positive: retained-trunk; negative: denied-retry. A4 positive: portable-links; boundary: unchanged-coverage.
- Risk: agent-decided — freeze all seven baseline packages before editing; move original recovery text, retain authority/denial/trunk-preservation inline. Preserve existing test_ship_station_text.py cases and scan cross-plugin consumers.

**W1-02 Separate advisor explore procedure** after: W1-01 acceptance: 1, 2, 3, 4
- Files: loom-workflow/skills/independent-advisor/, loom-workflow/tests/scripts/test_independent_advisor_compaction.py, loom-workflow/tests/independent-advisor/, docs/loom/2026-12-12-remaining-skill-entrypoints/evidence/
- Test: A1 positive: mode-account; boundary: full-package-growth. A2 positive: owned-audit; negative: incomplete-explore. A3 positive: bias-controls; negative: unauthorized-leg. A4 positive: standalone-route; boundary: retained-assertions.
- Risk: agent-decided — move explore-specific roles/bias controls; preserve report requirements without duplicate authorities. Keep owner selection, scope and consent inline; preserve current compaction/readme negative cases.

**W1-03 Extract dbt header detail** after: W1-02 acceptance: 1, 2, 3, 4
- Files: loom-workflow/skills/dbt-model-style/, loom-workflow/tests/scripts/test_dbt_model_style_compaction.py, docs/loom/2026-12-12-remaining-skill-entrypoints/evidence/
- Test: A1 positive: header-account; boundary: no-token-claim. A2 positive: bounded-cte; negative: header-compliance. A3 positive: unchanged-logic; negative: final-renaming. A4 positive: direct-resource; boundary: current-tests.
- Risk: agent-decided — relocate existing header examples/field detail, retaining mandatory header/validation and zero-logic boundaries. Preserve test_dbt_model_style_compaction.py coverage; use genuine existing SQL snippets, never execute warehouse changes.

**W1-04 Separate Goal host activation** after: W1-03 acceptance: 1, 2, 3, 4
- Files: loom-workflow/skills/goal-create/, loom-workflow/tests/goal-create/, docs/loom/2026-12-12-remaining-skill-entrypoints/evidence/
- Test: A1 positive: host-account; boundary: other-host-omission. A2 positive: selected-host; negative: unavailable-tool. A3 positive: success-only-active; negative: unfinished-goal. A4 positive: host-links; boundary: registered-gate.
- Risk: agent-decided — preserve activation gate identity and host replacement authority inline; move exact host-specific procedures. Existing goal-create tests remain coverage specification. Actors use unavailable/local mocked capabilities, never mutate the session Goal.

**W1-05 Separate ASCII execution detail** after: W1-04 acceptance: 1, 2, 3, 4
- Files: loom-workflow/skills/loom-visualization/, loom-workflow/tests/scripts/test_loom_visualization_compaction.py, docs/loom/2026-12-12-remaining-skill-entrypoints/evidence/
- Test: A1 positive: prose-account; boundary: loaded-ascii-cost. A2 positive: plain-prose; negative: malformed-diagram. A3 positive: width-verification; negative: vault-target. A4 positive: relative-paths; boundary: existing-checks.
- Risk: agent-decided — retain shape selection, format/vault boundaries and mandatory verification trigger inline; move unchanged generation detail with corrected paths. Preserve visualization compaction cases and actual generator/alignment checks.

**W1-06 Resolve intake overview and vendor payload** after: W1-05 acceptance: 1, 2, 3, 4
- Files: loom-design/skills/capture-intent/SKILL.md, loom-code/skills/write-plan/, loom-code/tests/test_write_plan_station_text.py, loom-code/tests/test_session_start_words.py, loom-code/tests/test_simplified_station_text.py, docs/loom/2026-12-12-remaining-skill-entrypoints/evidence/
- Test: A1 positive: retained-overview-account; boundary: forced-shrink. A2 positive: policy-reference; negative: early-policy. A3 positive: startup-summary; negative: skipped-confirmation. A4 positive: intake-links; boundary: standalone-install.
- Risk: agent-decided — retain both mandatory entry summaries; extraction adds compulsory reads without omission benefit. Move only write-plan vendor payload mechanics into existing policy authority if exact preservation remains possible; preserve all three named locator test populations.

### Wave 2 — Integrate and release

**W2-01 Consolidate evidence and release packets** after: W1-06 acceptance: 1, 2, 3, 4
- Files: docs/loom/2026-12-12-remaining-skill-entrypoints/, loom-code/, loom-design/, loom-workflow/, README.md, scripts/sync_codex_manifests.py
- Test: A1 positive: seven-results; negative: unsupported-savings. A2 positive: paired-inputs; boundary: real-source-slices. A3 positive: independent-abuse; negative: missing-authority. A4 positive: package-suite; boundary: release-parity.
- Risk: agent-decided — release edits limited to affected plugin metadata; sync script is invoked, not modified. Scan all four test roots for moved-rule consumers before complete suite; keep tests-first and immutable paired evidence.

## Simplicity check
- none found

## Questions asked
① — consequence — 以上範圍可以嗎？ 同意後會完成實作、測試與獨立審查，通過後推送至 kouko/loom-plugins 並建立待合併 PR；合併仍另等你確認。

## Risks
1. user-decided — seven candidates authorized together; source-preserving relocation and justified retained portions, no new capabilities, no per-skill confirmation, public GitHub PR authorized; merge separate.
2. agent-decided — retain startup summaries rather than change mandatory loading contracts solely for word reduction; capture-intent may remain unchanged with measured reasoning.
3. user-decided — no external vendor execution, live Goal replacement, real data modification, installed plugin update or Vault writes; unavailable integrations remain unverified.
4. agent-decided — compare equal-input ordinary and affected negative/conditional slices per modified skill; label partial workflows and one-observation limits. Exact reconstruction proves preservation, not complete behavior equivalence.
5. agent-decided — version all touched plugins, including test-only changes; no release bump for entirely untouched plugin. Update metadata before final review.
