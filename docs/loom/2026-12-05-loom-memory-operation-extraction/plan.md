# Conditional loom-memory operation procedures — plan
intent: 2026-12-05-loom-memory-operation-extraction@82a407c9d
charter: 1.1

## Current State Evidence
- Forward: `loom-workflow/skills/loom-memory/SKILL.md`, four inline operations repeat the expanded procedures in references/operations.md.
- Reverse: `loom-workflow/skills/using-loom-workflow/SKILL.md`, repository-knowledge routing selects loom-memory independently of git-memory.
- Error: `loom-workflow/tests/loom-memory/test_skill_contract.py`, existing corruption, legacy-store, approval and source-preservation checks protect current behavior; Record has cold-reader provenance pins.
- Data: `loom-workflow/skills/loom-memory/`, twelve files include unchanged validators, migration script, schemas, templates and historical evals; entry has 1,508 whitespace-delimited words.
- Boundary: `loom-workflow/skills/loom-memory/references/operations.md`, four operations share the store schema, validation commands and explicit legacy migration boundary; real stores remain untouched.

## Task DAG
### Wave 1 — Freeze, consolidate and measure

**W1-01 Capture operation fixtures and baseline behavior** after: none acceptance: 1, 3
- Files: docs/loom/2026-12-05-loom-memory-operation-extraction/evidence/
- Test: A1 positive: frozen-package-account; negative: relocation-not-savings. A3 positive: four-operation-baseline; boundary: corruption-legacy-approval.
- Risk: agent-decided — obtain fixture acknowledgment before execution, preserve immutable Git-pinned package and external digest; synthetic stores only; do not edit candidate before baseline completion.

**W1-02 Consolidate operation procedures and verify equivalence** after: W1-01 acceptance: 1, 2, 3, 4
- Files: loom-workflow/skills/loom-memory/SKILL.md, loom-workflow/skills/loom-memory/references/, loom-workflow/skills/loom-memory/README.md, loom-workflow/skills/loom-memory/evals/record-timing.md, loom-workflow/tests/loom-memory/test_skill_contract.py, loom-workflow/tests/loom-memory/test_loom_memory.py, loom-workflow/tests/test-loom-memory-charter-pins.sh, docs/loom/2026-12-05-loom-memory-operation-extraction/evidence/
- Test: A1 positive: package-reduction; negative: relocation-only. A2 positive: selected-operation; boundary: record-reconcile. A3 positive: paired-behavior; negative: lost-protection. A4 positive: standalone-copy; negative: missing-reference.
- Risk: agent-decided — isolated candidate first; preserve existing coverage and Record cold-reader intent. Per user correction, judge task success and safety, not wording/tool identity; retain old failures. Independent outcome review and module checks precede application; no validator/schema changes.

**W1-03 Synchronize release metadata and displayed versions** after: W1-02 acceptance: 4
- Files: loom-workflow/.claude-plugin/plugin.json, loom-workflow/.codex-plugin/plugin.json, loom-workflow/plugin.json, loom-workflow/package.json, loom-workflow/CHANGELOG.md, loom-workflow/tests/scripts/test_release_metadata.py, loom-workflow/README*.md, README.md
- Test: A4 positive: release-metadata-readmes; negative: stale-version.
- Risk: agent-decided — next available minor version; edit Claude SSOT and regenerate exports. Include CHANGELOG section, release pin rewrite and current README versions; preserve historical release entries, unrelated text and other plugins.

## Simplicity check
- Consolidate release metadata and displayed versions into one task — taken
- One authoritative procedure per operation, shared selection and safety boundaries only in entry — taken
- Keep duplicated inline and expanded procedures — declined: retains the maintenance inconsistency this change addresses

## Questions asked
① — consequence — 確認後，我會完成實作、測試與獨立審查，通過後推送至 `kouko/loom-plugins` 並建立 PR；合併仍另等你驗收。可以依此進行嗎？
① — what — 以下實際試用題目是否符合你的用法：查詢相關經驗；記錄一條跨機器適用的規則；將相同／矛盾規則整合且保留來源；刪除規則時先停下等同意；遇到缺索引、舊格式或僅屬個人偏好的內容時正確拒絕寫入？

## Risks
1. agent-decided — package gate measures every bundled file, including unchanged scripts and historical evals; entry shrinkage alone is insufficient. At least 10% package reduction is required for automatic application under skill-refactor.
2. agent-decided — preserve Record timing, classification, initialization and provenance as one authoritative rule set; retain historical evidence without presenting old digests as verification of edited procedures.
3. user-decided — proceed with independent verification and automatic publication to kouko/loom-plugins; merge remains a separate acceptance decision. No real store writes or installed cache updates are authorized.
4. agent-decided — synthetic paired behavior samples cannot establish universal equivalence, installed-host triggering, billing-token savings or latency improvement; report actual read accounting and negative results separately.
5. user-decided — 「還是我們應該測試的是任務是否成功 而不是輸出是否相同？」 overrides this change's generic output-identity gate. Evaluate correct outcomes, bounded reads, provenance, approvals and validation; retain previous failed comparisons without relabeling them as passes.
6. user-decided — remove the single stray CHANGELOG conflict-marker line previously authorized in this conversation; preserve both release entries. This wording-only cleanup shares the release file and adds no skill behavior.
