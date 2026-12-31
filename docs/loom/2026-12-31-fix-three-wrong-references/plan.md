# Correct the wrong skill references — plan
intent: 2026-12-31-fix-three-wrong-references@2a8070c3
charter: 1.1

## Current State Evidence
- Forward: `engineering-research/references/discovery-guide.md` §5 pipes `pip-audit <pkg>` and `osv-scanner --pkg` into hidden errors; §7 requests the nonexistent `gh repo view` field `files`.
- Reverse: PR 88 (`0cfa37ef`, user-confirmed) dropped the Antigravity stop from write-plan and capture-intent; PRs 221 and 224 moved a missed old copy back into write-plan and closing-review.
- Error: The OSV API answers `{}` for a clean version, an unknown package or an unknown version, and HTTP 400 for a misspelt ecosystem (observed 2026-12-31).
- Data: `knowledge-triage.md` labels `SHAPING`, `DEFERRABLE` and `evidence_needed` appear in no other skill or agent file.
- Boundary: `design-system/SKILL.md` step 1 already routes missing evidence to `loom-design:design-research`; `validate_design_output.py` accepts extra `DESIGN.md` sections.

## Task DAG

### Wave 0 — corrections

**W0-01 Make the package safety check and starred-repo read work**  after: none  acceptance: 1, 2, 3
- Files: loom-code/skills/engineering-research/references/discovery-guide.md, loom-code/tests/engineering-research/test_package.py
- Test: A1 positive: guide-command-shows-advisory; negative: clean-version-empty-object. A2 positive: guide-command-failure-is-nonzero; negative: failure-prints-no-clean-result. A3 positive: starred-contents-command-lists-files; negative: no-nonexistent-gh-field.
- Risk: agent-decided — keep only the OSV API query: it needs no install and covers every registry; pip-audit and osv-scanner are dropped, not repaired. A misspelt package also returns `{}`, so the guide confirms the name first.

**W0-02 Remove the outdated Antigravity stop**  after: none  acceptance: 4
- Files: loom-code/skills/write-plan/references/second-vendor.md, loom-code/skills/closing-review/references/external-dispatch.md, loom-code/tests/test_review_convergence_contract.py
- Test: A4 positive: unusable-selected-vendor-is-reported; negative: no-station-bars-antigravity-hosts.
- Risk: user-decided keeps PR 88's behaviour. Keep the general failure rule in external-dispatch. `test_review_convergence_contract.py` pinned the old stop; its case narrows to the failure rule on every host.

**W0-03 Rewrite the design-system lookup guidance**  after: none  acceptance: 5, 6
- Files: loom-design/skills/design-system/references/knowledge-triage.md, loom-design/tests/interface/test_knowledge_triage.py
- Test: A5 positive: meaning-question-goes-to-design-research; negative: negated-route-rejected. A6 positive: three-kinds-still-named; negative: retired-labels-absent.
- Risk: agent-decided — replaces the July 2026 pinned vocabulary, whose readers are gone. `test_knowledge_triage.py` coverage narrows: mount, flatness and kinds stay; retired-label cases go.

### Wave 1 — release

**W1-01 Release loom-code 3.150.0 and loom-design 2.47.0**  after: W0-01, W0-02, W0-03  acceptance: 4, 6
- Files: README.md, loom-code plugin metadata, loom-code/CHANGELOG.md, loom-design plugin metadata, loom-design/CHANGELOG.md, loom-code/tests/test_write_plan_station_text.py, loom-design/tests/spec/test_capture_intent_contract.py
- Test: A4 positive: release-metadata-synchronized; negative: stale-version-fails. A6 positive: release-metadata-synchronized; negative: stale-version-fails.
- Risk: agent-decided — minor bump because station guidance changes. PR 304 also claims a loom-design version, so recheck main before landing. Metadata includes manifests and three READMEs per plugin.

## Simplicity check
- Move the three design-system routes into SKILL.md and delete knowledge-triage.md with its test — declined: the user was told no file is deleted and that this file stays.

## Questions asked
① — what — 要不要開始修正 references 裡的 3 處錯誤？
① — what — 確認照這份需求修正 3 份說明（安全檢查指令、Antigravity 詢問、視覺設計查資料），並在通過審查後自動開 PR 嗎？
① — what — 在 Antigravity 裡使用 loom 時，要保留「請其他廠商審查」的功能嗎？

## Risks
1. user-decided — keep outside review on Antigravity hosts and delete the outdated text, because the user confirmed that support in October 2026.
2. Outside review from a real Antigravity host has only simulated evidence; the acceptance test report must say so.
