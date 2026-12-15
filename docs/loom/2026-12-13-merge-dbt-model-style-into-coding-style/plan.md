# merge dbt-model-style content and mechanism into coding-style — plan
intent: 2026-12-13-merge-dbt-model-style-into-coding-style@2607cb1fe
charter: 1.1

## Current State Evidence
- Forward: loom-workflow/skills/dbt-model-style/SKILL.md "## After writing / editing" routes to checklists/dbt-model-self-check.md and `python <skill-dir>/scripts/validate_header.py models/`.
- Reverse: loom-code/skills/coding-style/SKILL.md "## Applicability" marks SQL rules `待 dbt 整合後補足`, and "## Boundaries" says "Neither skill edits the other".
- Error: loom-code/scripts/check-skill-crossrefs.py resolves inline markdown links against the reading file's directory, so a verbatim copy of the dbt SKILL.md body under references/ breaks its `](references/model-header.md)` link.
- Data: dbt-model-style holds SKILL.md (199 lines), checklists/dbt-model-self-check.md, references/{dotstar-passthrough.md, example-model.sql, model-header.md}, scripts/validate_header.py (326 lines); none of those names exists in coding-style.
- Boundary: scripts/check_plugin_boundaries.py rejects plugin files that path-reference another plugin's skills/ tree; tests/ trees are exempt, so a cross-plugin identity check belongs in root tests/.

## Task DAG
Wave 1 — copy, then route; W1-02 reads W1-01's files.

**W1-01 Copy dbt-model-style files into coding-style with identity guard**  after: none  acceptance: 3, 4
- Files: loom-code/skills/coding-style/references/dbt-model.md, loom-code/skills/coding-style/references/{dotstar-passthrough.md,example-model.sql,model-header.md}, loom-code/skills/coding-style/checklists/dbt-model-self-check.md, loom-code/skills/coding-style/scripts/validate_header.py, tests/test_coding_style_dbt_copy_identity.py
- Test: A3 positive: copies_match_dbt_model_style; negative: identity_check_reports_differing_file. A4 positive: existing loom-workflow/tests/scripts/test_dbt_model_style_compaction.py; boundary: copies_match_dbt_model_style.
- Risk: agent-decided — dbt SKILL.md body (frontmatter dropped) becomes references/dbt-model.md; only its one markdown link is rewritten for crossrefs, the identity test applies that single substitution; other files byte-identical.

**W1-02 Route dbt models from coding-style SKILL.md**  after: W1-01  acceptance: 1, 2
- Files: loom-code/skills/coding-style/SKILL.md, loom-code/skills/coding-style/README.md, loom-code/tests/test_coding_style_contract.py
- Test: A1 positive: skill_routes_dbt_model_to_bundled_reference_and_validator; negative: skill_no_longer_defers_sql_to_dbt_integration. A2 positive: existing validate_header run on references/example-model.sql exits 0; boundary: existing test_four_canonical_references.
- Risk: agent-decided — route by reference read plus bundled validator; description gains dbt trigger so both skills may load (accepted with intent option A); existing contract tests preserved, coverage widened.

**W1-03 Graduate copy-completeness probe into the package suite**  after: W1-02  acceptance: 3
- Files: docs/loom/2026-12-13-merge-dbt-model-style-into-coding-style/evidence/probes/test_copy_identity_new_source_file.py, tests/test_coding_style_dbt_copy_identity.py
- Test: A3 positive: copies_match_dbt_model_style; negative: identity_check_reports_source_only_file.
- Risk: agent-decided — probe caught the fixed-list guard missing source-only files; its case moves into the identity test, probe file deleted.

## Simplicity check
- Drop a branch-relative "dbt-model-style tree unchanged" test; A4 rests on the existing compaction test, the identity test and the review diff — taken
- Release metadata as a Build fix-round step instead of a planned task — taken

## Questions asked
① — what — 可以先把 dbt model style 的內容與機制合併到 coding style 裏面 但是暫時不刪除 dbt model-style skill 嗎（user request）
① — consequence — 過渡期間 dbt-model-style 保留方式：A 兩邊完整內容並存＋測試確保一致；B 只留名稱、內容指向 coding-style → user chose A
① — done — 這份 intent 是你要的嗎？ → 是

## Risks
1. A2 is behavioural (a fresh agent follows the copied rules); tests prove the files, route and validator exist and work, acceptance testing proves an agent applies them.
2. user-decided — during the transition dbt-model-style keeps its full content beside the coding-style copy, and a check keeps both copies identical (kouko, 2026-12-13, option A).
3. Token cost: a dbt request may load both skills while both exist; removed when dbt-model-style is deleted in a later change.
4. agent-decided — release loom-code 3.103.0 (minor: new dbt capability in coding-style) at Build's last fix round, before finalize-review; loom-workflow is untouched so it is not bumped; README rows drop "SQL rules deferred".
