# Engineering quality integration — plan
intent: 2026-11-29-engineering-quality-integration@4d0d19d4
charter: 1.1

## Current State Evidence
- Forward: `loom-code/references/engineering-baseline.md` §5 and `loom-code/skills/closing-review/references/lenses.md` direct-read three quality standards.
- Reverse: `loom-code/agents/implementer.md` baseline and `loom-code/skills/write-plan/SKILL.md` Task size depend on current shared paths.
- Error: `docs/loom/2026-11-29-engineering-quality-prototype/evidence/host-pilot.md` records blocked missing provider/reference, OpenCode retry, and Claude authentication limit.
- Data: `loom-code/references/engineering-baseline.md`, `tests-standard.md`, `code-design-standard.md`, `docs-standard.md` hold the current shared obligations.
- Boundary: `loom-code/references/antigravity-tools.md` Load a skill and `opencode-tools.md` Load a skill specify different public entry mechanisms; installed integration remains unverified.

## Task DAG

**W1-01 Create the single quality provider** after: none acceptance: 1
- Files: `loom-code/skills/engineering-quality/SKILL.md` (entry), `loom-code/references/engineering-baseline.md` → `loom-code/skills/engineering-quality/references/engineering-baseline.md`, `loom-code/references/tests-standard.md` → `loom-code/skills/engineering-quality/references/tests-standard.md`, `loom-code/references/code-design-standard.md` → `loom-code/skills/engineering-quality/references/code-design-standard.md`, `loom-code/references/docs-standard.md` → `loom-code/skills/engineering-quality/references/docs-standard.md`, `loom-code/tests/test_engineering_quality_contract.py`
- Test: A1 positive: four-canonical-references; boundary: no-root-duplicate.
- Risk: agent-decided — adopt bounded prototype with baseline topic, preserve original standard text and references; distinguish process discipline from station orchestration, no duplicate definitions.

**W2-01 Migrate all runtime quality readers** after: W1-01 acceptance: 2,5
- Files: `loom-code/agents/implementer.md`, `loom-code/agents/reviewer.md`, `loom-code/agents/adversary.md`, `loom-code/skills/write-plan/SKILL.md`, `loom-code/skills/build/SKILL.md`, `loom-code/skills/closing-review/references/lenses.md`, `loom-code/skills/closing-review/references/adversarial.md`, `loom-code/tests/test_engineering_quality_contract.py`
- Test: A2 positive: named-role-load; negative: private-file-dependency. A5 positive: explicitly-incomplete-read; negative: claimed-review-pass.
- Risk: agent-decided — each reader names provider and applicable topic/section; preserve TDD, review dimensions and probe behavior; public entry resolution via host mapping, not another skill's internal paths.

**W2-02 Preserve existing standard regression checks** after: W2-01 acceptance: 1,2,5,6
- Files: `loom-code/tests/test_code_design_standard_text.py`, `loom-code/tests/test_docs_standard_text.py`, `loom-code/tests/test_tests_standard_text.py`, `loom-code/tests/test_prose_pin_rule_text.py`, `tests/test_loom_plugin_install_layout.py`, `loom-code/tests/local/test-code-team-coexistence.sh`, `loom-code/PRODUCT-SPEC.md`
- Test: A1 positive: existing-rule-pins; negative: dropped-obligation. A2 positive: migrated-reader-pins; negative: stale-path. A5 positive: preserved-mutation-coverage; negative: false-pass. A6 positive: clean-install-paths; boundary: isolated-plugin.
- Risk: agent-decided — retain all existing behavioral/prose-pin mutations, migrate asserted access surface only; no replacing tests with weaker presence checks; coexisting local test remains local.

**W3-01 Register, route and document the public skill** after: W2-02 acceptance: 2,3,6
- Files: `loom-code/contract/manifest.yaml`, `loom-code/tests/test_contract_manifest.py`, `loom-code/skills/using-loom-code/SKILL.md`, `loom-code/skills/engineering-quality/README.md`, `tests/test_loom_skill_description_catalog.py`, `loom-code/skills/using-loom-code/README.md`, `loom-code/skills/closing-review/SKILL.md`, `loom-code/skills/engineering-quality/SKILL.md`
- Test: A2 positive: registered-provider; negative: missing-public-name. A3 positive: assessment-route; negative: ordinary-build-route. A6 positive: manifest-ownership; boundary: nonstation.
- Risk: agent-decided — one nonstation capability, no new gate; route explicit existing-code assessment and consultation separately from engineering research and closing-review. Include the named provider bundle in existing authorized outside-review packets for applicable lenses; restricted Claude tools cannot read installed references outside the review root. No new access grant or permanent duplicate.

**W3-02 Admit the counted nonstation capability** after: W3-01 acceptance: 6
- Files: `docs/loom/evidence/mechanisms.yaml`, `loom-code/scripts/check_mechanisms.py` (entry), `loom-code/tests/test_check_mechanisms.py`
- Test: A6 positive: counted-capability-29; negative: excess-30.
- Risk: agent-decided — measured baseline count 28; admit exactly one skill and its contract registration; declare both release exceptions, preserve all other budgets and gates.

**W3-03 Synchronize release metadata** after: W3-02 acceptance: 6
- Files: `loom-code/.claude-plugin/plugin.json`, `loom-code/.codex-plugin/plugin.json`, `loom-code/plugin.json`, `loom-code/package.json`, `loom-code/CHANGELOG.md`, `loom-code/tests/test_write_plan_station_text.py`
- Test: A6 positive: synchronized-version; negative: version-drift.
- Risk: agent-decided — minor bump for new capability/contract guidance; derive manifests from Claude SSOT; update release pin and changelog with skill/tool budget exceptions before review.

**W3-04 Update existing public indexes** after: W3-03 acceptance: 6
- Files: `README.md`, `loom-code/README.md`, `loom-code/README.zh-TW.md`, `loom-code/README.ja.md`
- Test: A6 positive: current-navigation-and-version; boundary: link-and-count-parity.
- Risk: agent-decided — update only skill inventory, version and description of this capability; preserve other documentation.

**W3-05 Preserve executable inventory checks** after: W3-04 acceptance: 6
- Files: `docs/loom/2026-09-27-prose-pin-stock-cleanup/evidence/probes/classify-test-files.py`, `loom-code/tests/test_opencode_loader.py`
- Test: A6 positive: named-structure-class; negative: unexpected-command.
- Risk: agent-decided — complete suite found the new structural test unclassified and the intentional second user-invocable command outside the exact old inventory. Maintain both existing checks, not a waiver.

**W4-01 Validate actual packaged host integration** after: W3-05 acceptance: 2,3,4,5,6
- Files: `docs/loom/2026-11-29-engineering-quality-integration/evidence/host-compatibility.md`, `docs/loom/2026-11-29-engineering-quality-integration/evidence/host-event-excerpts.md`
- Test: A2 positive: actual-reader; negative: private-path. A3 positive: direct-health-check; negative: edit. A4 positive: four-host-role-matrix; boundary: missing-auth. A5 positive: blocked-dependency; negative: false-success. A6 positive: package-suite; boundary: release-hold.
- Risk: agent-decided — test candidate plugin in isolated hosts with public/synthetic fixtures; retain actual event and child identities; missing authentication or other unverified host blocks release, not implementation.

## Simplicity check
- Keep W1 mechanical canonical ownership; W4 owns actual consultation/assessment behavior rather than adding duplicate prose tests — taken

## Questions asked
① — what — 確認後，我會進行規劃、完整整合與跨平台驗證，通過後建立待合併 PR；合併和更新已安裝 Plugin 仍另行確認。

## Risks
1. user-decided — one integration, four standards incl engineering baseline, all supported platforms verified before release; remaining execution-context references stay outside this change.
2. agent-decided — no direct private-file fallback or permanent duplicate copy; an unavailable provider remains an unverified quality obligation, not a new independent gate.
3. agent-decided — Claude currently logged out; complete independent work, retain unavailable state until user login permits actual verification.
4. agent-decided — public or synthetic test fixtures only; do not transmit private project data. No installed copies changed before release authorization.
