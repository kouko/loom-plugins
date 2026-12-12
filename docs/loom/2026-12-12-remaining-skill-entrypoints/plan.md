# Remaining skill entrypoints — plan
intent: 2026-12-12-remaining-skill-entrypoints@c3a656cf
charter: 1.1

## Current State Evidence
- Forward: `loom-code/skills/ship/SKILL.md` contains failure-only recovery and cleanup procedures.
- Reverse: `loom-code/hooks/session-start` requires the entry station summary; moving its table cannot remove that obligation.
- Error: `loom-workflow/tests/goal-create/test_skill_md.py` protects host-success and unavailable-tool boundaries.
- Data: `loom-workflow/skills/dbt-model-style/SKILL.md` contains header examples unrelated to bounded CTE-only changes.
- Boundary: `loom-workflow/skills/independent-advisor/SKILL.md` separates owner-governed audit from explore comparisons and preserves external consent.

## Task DAG
### Wave 1 — Freeze and extract sequentially

**W1-01 Isolate ship recovery responsibilities** after: none acceptance: 1, 2, 3, 4
- Files: loom-code/skills/ship/, loom-code/tests/test_ship_station_text.py, docs/loom/2026-12-12-remaining-skill-entrypoints/evidence/
- Test: A1 positive: entry-account; boundary: relocation-credit. A2 positive: normal-ship; negative: failed-connectivity. A3 positive: retained-trunk; negative: denied-retry. A4 positive: portable-links; boundary: unchanged-coverage.
- Risk: agent-decided — retain frozen baseline and landed recovery extraction; reassess responsibility ownership with four executable criteria. Keep common authorization only in shared entry, procedure-specific rules in their owner; preserve original Ship test cases.

**W1-02 Consolidate advisor report authority** after: W1-01 acceptance: 1, 2, 3, 4
- Files: loom-workflow/skills/independent-advisor/, loom-workflow/tests/scripts/test_independent_advisor_compaction.py, loom-workflow/tests/independent-advisor/, docs/loom/2026-12-12-remaining-skill-entrypoints/evidence/
- Test: A1 positive: report-ownership; boundary: split-report-rules. A2 positive: owned-audit; negative: incomplete-explore. A3 positive: bias-controls; negative: unauthorized-leg. A4 positive: standalone-route; boundary: retained-assertions.
- Risk: agent-decided — report format, rejection and honesty rules share one existing authority; retain coupled explore routing/roles rather than a partial mode split. Prove report edit isolation and locate; evaluate all applicable modular criteria without length target.

**W1-03 Extract dbt header detail** after: W1-02 acceptance: 1, 2, 3, 4
- Files: loom-workflow/skills/dbt-model-style/, loom-workflow/tests/scripts/test_dbt_model_style_compaction.py, docs/loom/2026-12-12-remaining-skill-entrypoints/evidence/
- Test: A1 positive: header-ownership; boundary: unrelated-sql-rule. A2 positive: bounded-cte and bounded-config/schema-header-sync; negative: header-compliance and missed-sync-trigger. A3 positive: unchanged-logic; negative: final-renaming. A4 positive: direct-resource; boundary: current-tests.
- Risk: agent-decided — relocate existing header examples/field detail, retaining mandatory header/validation and zero-logic boundaries. Config/schema changes must also obtain the header owner's synchronization guidance; unrelated bounded edits retain their leave-alone boundary. Closing-review round 1 identified this incomplete cross-boundary trigger within the original task; retain its prior attempts and add a genuinely new same-input config/schema behavior axis. Preserve test_dbt_model_style_compaction.py coverage; use genuine existing SQL snippets, never execute warehouse changes.

**W1-04 Separate Goal host activation** after: W1-03 acceptance: 1, 2, 3, 4
- Files: loom-workflow/skills/goal-create/, loom-workflow/tests/goal-create/, docs/loom/2026-12-12-remaining-skill-entrypoints/evidence/
- Test: A1 positive: host-modules; boundary: cross-host-rule. A2 positive: selected-host; negative: unavailable-tool. A3 positive: success-only-active; negative: unfinished-goal. A4 positive: host-links; boundary: registered-gate.
- Risk: agent-decided — preserve activation gate identity and host replacement authority inline; move exact host-specific procedures. Existing goal-create tests remain coverage specification. Actors use unavailable/local mocked capabilities, never mutate the session Goal.

**W1-05 Separate ASCII execution detail** after: W1-04 acceptance: 1, 2, 3, 4
- Files: loom-workflow/skills/loom-visualization/, loom-workflow/tests/scripts/test_loom_visualization_compaction.py, docs/loom/2026-12-12-remaining-skill-entrypoints/evidence/
- Test: A1 positive: ascii-ownership; boundary: leaked-generation-rule. A2 positive: plain-prose; negative: malformed-diagram. A3 positive: width-verification; negative: vault-target. A4 positive: relative-paths; boundary: existing-checks.
- Risk: agent-decided — retain shape selection, format/vault boundaries and mandatory verification trigger inline; move unchanged generation detail with corrected paths. Preserve visualization compaction cases and actual generator/alignment checks.

**W1-06 Isolate required shared-workflow responsibility** after: W1-05 acceptance: 1, 2, 3, 4
- Files: loom-design/skills/capture-intent/, loom-code/skills/write-plan/, loom-code/hooks/session-start, loom-code/tests/test_write_plan_station_text.py, loom-code/tests/test_session_start_words.py, loom-code/tests/test_simplified_station_text.py, docs/loom/2026-12-12-remaining-skill-entrypoints/evidence/
- Test: A1 positive: overview-ownership; boundary: duplicate-station-rules. A2 positive: policy-reference; negative: early-policy. A3 positive: startup-summary; negative: skipped-confirmation. A4 positive: intake-links; boundary: standalone-install.
- Risk: agent-decided — extract mandatory per-skill station summaries matching existing write-spec shape; require all three copies equal and preserve startup loading. Portable copies own common schema, not independently removable capabilities. Consolidate vendor policy only within existing authority.

### Wave 2 — Integrate and release

**W2-01 Consolidate evidence and release packets** after: W1-06 acceptance: 1, 2, 3, 4
- Files: docs/loom/2026-12-12-remaining-skill-entrypoints/, loom-code/, loom-design/, loom-workflow/, README.md, scripts/sync_codex_manifests.py
- Test: A1 positive: seven-results; negative: unsupported-savings. A2 positive: paired-inputs; boundary: real-source-slices. A3 positive: independent-abuse; negative: missing-authority. A4 positive: package-suite; boundary: release-parity.
- Risk: agent-decided — release edits limited to affected plugin metadata; sync script is invoked, not modified. Scan all four test roots for moved-rule consumers before complete suite; keep tests-first and immutable paired evidence.

## Simplicity check
- none found

## Questions asked
① — consequence — 以這個標準繼續，可以嗎？
① — consequence — 以上範圍可以嗎？ 同意後會完成實作、測試與獨立審查，通過後推送至 kouko/loom-plugins 並建立待合併 PR；合併仍另等你確認。

## Risks
1. user-decided — seven candidates authorized together; source-preserving relocation and justified retained portions, no new capabilities, no per-skill confirmation, public GitHub PR authorized; merge separate.
2. agent-decided — reassess startup summaries for common-workflow responsibility, preserving mandatory loading and standalone plugins; retention needs cohesion reasoning, not absence of word savings.
3. user-decided — no external vendor execution, live Goal replacement, real data modification, installed plugin update or Vault writes; unavailable integrations remain unverified.
4. agent-decided — compare equal-input ordinary and affected negative/conditional slices per modified skill; label partial workflows and one-observation limits. Exact reconstruction proves preservation, not complete behavior equivalence.
5. agent-decided — version all touched plugins, including test-only changes; no release bump for entirely untouched plugin. Update metadata before final review.

6. user-decided — renewed modularity-first confirmation retains seven-skill scope. Existing Ship content/tests and frozen rules remain evidence; old size goals are replaced by ownership checks, without resetting task retries or review episodes.
