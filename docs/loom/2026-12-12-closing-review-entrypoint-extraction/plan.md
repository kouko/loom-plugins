# Conditional closing-review procedures — plan
intent: 2026-12-12-closing-review-entrypoint-extraction@f48210be
charter: 1.1

## Current State Evidence
- Forward: `loom-code/skills/closing-review/SKILL.md`, sections 2 and 5 own external dispatch and native confirmations.
- Reverse: `loom-code/skills/build/SKILL.md`, section 4 hands completed functional content to review.
- Error: `loom-code/tests/test_closing_review_recovery_rules.py`, absence differs from failure.
- Data: `loom-code/skills/closing-review/SKILL.md`, marked external gate and native mapping instructions coexist with unconditional review duties.
- Boundary: `loom-code/skills/external-review/SKILL.md`, explicit consent governs external execution; no external execution is authorized here.

## Task DAG
### Wave 1 — Preserve and extract

**W1-01 Extract conditional procedures and preserve coverage** after: none acceptance: 1, 2, 3, 4
- Files: loom-code/skills/closing-review/, loom-code/tests/test_closing_review*, loom-workflow/tests/independent-advisor/test_independent_advisor_readmes.py, docs/loom/2026-12-12-closing-review-entrypoint-extraction/evidence/
- Test: A1 positive: measured-entry; negative: relocation-credit. A2 positive: ordinary-route; boundary: unselected-reference. A3 positive: external-native-route; negative: consent-bypass. A4 positive: paired-workflow; boundary: standalone-links.
- Risk: agent-decided — preserve original obligations and gate identities; adapt existing locator tests without dropping cases. Freeze original before editing. Compare local fixture workflows; no actual external vendor execution. Preserve failed observations.

**W1-02 Synchronize release metadata** after: W1-01 acceptance: 4
- Files: loom-code/**/plugin.json, loom-workflow/**/plugin.json, loom-*/package.json, loom-*/CHANGELOG.md, loom-*/README*.md, README.md, loom-code/tests/test_write_plan_station_text.py, loom-workflow/tests/scripts/test_release_metadata.py
- Test: A4 positive: release-sync; negative: stale-release.
- Risk: agent-decided — minor loom-code release for station guidance; patch loom-workflow for its test-only consumer fix under the touched-plugin version rule. Edit Claude SSOTs, regenerate exports, update changelogs/readmes/pins; preserve loom-design. Run complete suite and independent adversary.

## Simplicity check
- none found

## Questions asked
① — consequence — 改接續這個範圍，可以嗎？ 因為你剛確認的是 critique，依 capture-intent 的需求確認規則，換成另一項變更需要重新確認。通過測試與審查後會建立待合併 PR，合併仍另等你確認。

## Risks
1. user-decided — user confirmed the scope and automatic Ready PR publication on 2026-12-12; merge remains separate. No real-data modifications, outside vendor execution or installed-cache updates.
2. agent-decided — move unchanged conditional text with directly routed flat references; retain selection, authorization, independent incumbent review, accepted-result validation and failure boundaries inline.
3. agent-decided — separately measure entry, package and actual selected-file read union; relocation alone earns no total context, token, latency or cost saving.
4. agent-decided — actual native Xcode/third-party review integrations are unavailable or unauthorized in this change; exercise decision boundaries using isolated local fixtures and disclose integration limitations.
