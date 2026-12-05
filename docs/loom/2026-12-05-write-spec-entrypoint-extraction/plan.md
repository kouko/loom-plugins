# Conditional write-spec instructions — plan
intent: 2026-12-05-write-spec-entrypoint-extraction@774a96718
charter: 1.1

## Current State Evidence
- Forward: `loom-design/skills/write-spec/SKILL.md`, intake leads to spec authoring, product confirmation and conditional review.
- Reverse: `loom-design/skills/capture-intent/SKILL.md`, needs-design selects write-spec; `loom-code/skills/write-plan/SKILL.md` consumes the resulting spec.
- Error: `loom-design/tests/spec/test_write_spec_contract.py`, existing pins protect confirmation, acceptance mapping, consent, branch safety and handoff.
- Data: `loom-design/skills/write-spec/`, five tracked files contain 5,142 whitespace words; entry contains 3,122.
- Boundary: `loom-design/skills/write-spec/references/ui-flows.md`, four variants and confirmation policy must remain available without another plugin's internal files.

## Task DAG
### Wave 1 — Establish and preserve behavior

**W1-01 Freeze package and execute representative baseline** after: none acceptance: 1, 2, 3, 4
- Files: docs/loom/2026-12-05-write-spec-entrypoint-extraction/evidence/
- Test: A1 positive: frozen-account; negative: relocation-credit. A2 positive: engineering-product-spec; boundary: carried-details. A3 positive: confirmation-correction; negative: premature-handoff. A4 positive: isolated-bundle; boundary: evidence-limits.
- Risk: agent-decided — freeze Git-pinned originals and three representative tasks before any candidate edit; retain real-input provenance and raw results. User confirmed task-success criteria, not exact output/tool identity. No installed cache or real project writes.

**W1-02 Consolidate isolated candidate and verify protections** after: W1-01 acceptance: 1, 2, 3, 4
- Files: loom-design/skills/write-spec/, loom-design/tests/spec/test_write_spec_contract.py, loom-design/tests/spec/test_adversarial_write_spec_no_reask_unpinned_sentences.py, docs/loom/2026-12-05-write-spec-entrypoint-extraction/evidence/
- Test: A1 positive: package-account; negative: moved-only. A2 positive: selected-route; boundary: cross-route. A3 positive: confirmation-gates; negative: missing-consent. A4 positive: task-success-dogfood; boundary: standalone-links.
- Risk: agent-decided — preserve every case in both named test modules, adapt ownership without weakening coverage. Select detailed moves only after baseline; keep authority/stop/handoff visible. Apply isolated candidate only after package, outcome and invariant checks pass; no new runtime mechanism.

**W1-03 Synchronize loom-design release packet** after: W1-02 acceptance: 4
- Files: loom-design/.claude-plugin/plugin.json, loom-design/.codex-plugin/plugin.json, loom-design/plugin.json, loom-design/package.json, loom-design/CHANGELOG.md, loom-design/README*.md, README.md, loom-design/tests/spec/test_capture_intent_contract.py
- Test: A4 positive: synchronized-release; negative: stale-version.
- Risk: agent-decided — use next available minor release for station guidance; edit Claude SSOT, regenerate exports and update CHANGELOG, all displayed versions and existing version pin. Preserve other plugins and historical entries.

## Simplicity check
- none found

## Questions asked
① — consequence — 以上範圍可以嗎？同意後會完成實作、測試與審查，通過後推送並建立待合併 PR；合併另等你確認。

## Risks
1. user-decided — go confirms the restated scope and automatic non-forced publication; merge remains separate. No external-vendor review, real specification writes or installed cache updates are authorized.
2. user-decided — evaluate task success and protection boundaries, not identical wording, output length or tool calls; retain negative results and disclose every carried-over or unverified claim.
3. agent-decided — account for all five original files and every added resource; moving prose alone saves no package words. Require applicable package reduction before application; no token, cost or latency claim.
4. agent-decided — new references must be directly routed, flat and portable. Preserve both registered gate identities and their executable coverage; no cross-plugin internal or development-record runtime citations.
5. agent-decided — baseline and candidate use three tasks: engineering exemption; product read-back with carried details and correction; high-risk product confirmation/consent before review. Add exploratory real-input dogfood beyond these known cases.
6. agent-decided — this is internal guidance, needs-design no, with no carried product behavior details or new irreversible user-data operation. Retain the existing confirmed intent; no additional spec is needed.
