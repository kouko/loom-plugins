# Research notes state the conclusion first and list numbered sources — plan
intent: 2027-01-01-research-note-sources@a09be565
charter: 1.1

## Current State Evidence
- Forward: `loom-design/skills/design-research/templates/research.md` and `loom-code/skills/engineering-research/templates/research.md` define the note; each `SKILL.md` has the retain and read-back rules.
- Reverse: `loom-code/skills/engineering-research/references/evaluation-selection.md` line 77 names the `Evidence` section; no script parses research notes.
- Error: both skills already return an explicitly unsaved draft when saving is refused; that rule stays.
- Data: both package tests pin the same six flat metadata keys; they stay unchanged.
- Boundary: `loom-code/tests/engineering-research/test_package.py` forbids naming engineering-research inside loom-design skills; decisions 781fc1cb, fb9223ba and 11b962b7 (separate skills, evidence conditions, records) are kept.

## Task DAG

### Wave 1 — note format

**W1-01 Shared note format in both research skills**  acceptance: 1, 2, 3, 4, 5, 6, 7
- Files: loom-design/skills/design-research/templates/research.md, loom-design/skills/design-research/SKILL.md, loom-code/skills/engineering-research/templates/research.md, loom-code/skills/engineering-research/SKILL.md, loom-code/skills/engineering-research/references/evaluation-selection.md, loom-design/tests/test_design_research_package.py, loom-code/tests/engineering-research/test_package.py
- Test: A1 positive: section_order; negative: no_evidence_section. A2 positive: mixed_sources; boundary: no_evidence. A3 positive: numbers_match; negative: orphan_number. A4 positive: claim_supported; negative: unsupported. A5 positive: sources_kept; boundary: others_untouched. A6 positive: commit_resolves; boundary: uncommitted_edit. A7 positive: rules_kept; negative: rule_lost.
- Risk: agent-decided — the Sources section is byte-identical in both templates and one test compares them, because neither plugin may read the other. Package tests keep their coverage. A2 to A7 behaviour is proven by acceptance runs.

**W1-02 Search languages for design research and a language on every external source**  after: W1-01  acceptance: 8, 9
- Files: loom-design/skills/design-research/SKILL.md, loom-design/skills/design-research/templates/research.md, loom-code/skills/engineering-research/templates/research.md, loom-code/tests/engineering-research/test_package.py
- Test: A8 positive: three_language_queries; boundary: no_query_for_local_only. A9 positive: language_listed; negative: language_missing.
- Risk: agent-decided — the rule text is written again in design-research because neither plugin may read the other; decision 361ef5d2 (search languages) is kept for engineering-research. A8 is proven by acceptance runs.

### Wave 2 — release

**W2-01 Versions of both plugins**  after: W1-02  acceptance: 1
- Files: loom-code/**/plugin.json, loom-design/**/plugin.json, loom-*/package.json, loom-*/README*.md, loom-*/CHANGELOG.md, README.md, loom-code/tests/test_write_plan_station_text.py, loom-design/tests/spec/test_capture_intent_contract.py
- Test: A1 positive: release_metadata_synchronized; negative: stale_version_detected.
- Risk: agent-decided — minor versions because skill guidance changes; numbered after the latest trunk release because another open change also edits loom-design.

## Simplicity check
- none found

## Questions asked
① — consequence — 確認照這份需求，修改兩個研究 skill 的筆記格式嗎？（先寫結論、來源分三組並編號、原始碼附 git 版本；驗收六份筆記，每份抽查三個引用）
① — consequence — 確認在這次修改加入 design-research 的英、日、法文查詢規則嗎？（外部資料是否也標明語言，請一併選擇）

## Risks
1. user-decided — both research skills change together, source code always carries its git version, and the change merges without another question once everything passes (2027-01-01).
2. Longer templates may make short notes longer; groups without sources take one line with the reason.
3. user-decided — design-research searches in English, Japanese and French by default and every external source names its language; added on 2027-01-01 after Build had started. W1-01 stays valid; acceptance restarts on the final content.
