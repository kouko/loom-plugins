# One skill-writing standard for writer and reviewer — plan
intent: 2027-01-02-skill-trigger-principle-standard@16e85ead
charter: 1.1

## Current State Evidence
- Forward: `loom-code/skills/engineering-quality/references/engineering-baseline.md` §1 and `loom-code/agents/implementer.md` send skill writers to the `docs` standard, which has no skill-writing rule.
- Reverse: `loom-code/skills/closing-review/references/lenses.md` scores `SKILL.md` with the skill lens and skill reference files with the docs lens; both consult `docs` only.
- Error: `AGENTS.md` holds the when-to-use rule, which ships to no adopting repository.
- Data: `docs/loom/memory/an-inline-rule-reaches-replies-that-a-routed-guide-never-does.md`, `docs/loom/memory/extraction-severing-cross-ref-needs-weak-model-test.md` support keeping must-follow rules inline; still current.
- Boundary: `docs/loom/research/2026-11-29-engineering-quality-skill.md` keeps one authoritative text per topic in this skill; that layout still holds on 421b9b3.

## Task DAG

Wave 0

**W0-01 Ship the skill standard and route writer and reviewer to it**  after: (none)  acceptance: 1, 2, 3, 4, 5
- Files: loom-code/skills/engineering-quality/references/skill-standard.md, loom-code/skills/engineering-quality/SKILL.md, loom-code/agents/implementer.md, loom-code/skills/closing-review/references/lenses.md, loom-code/tests/test_engineering_quality_contract.py, tests/test_loom_plugin_install_layout.py
- Test: A1 positive: skill_routed; negative: docs_unrouted. A2 positive: principle_fixed; negative: phrase_appended. A3 positive: structure_followed; boundary: rule_inline. A4 positive: breach_found; negative: fix_missing. A5 positive: clean_passes; boundary: old_text_ignored. Extend `loom-code/tests/test_engineering_quality_contract.py`.
- Risk: agent-decided — separate `skill` topic, so docs-only work skips it; breaches score in existing docs dimensions, adding no lens, dimension or gate. Existing pins preserved, coverage widens. Keeps the 2026-11-29 one-text decision.

Wave 1

**W1-01 Point AGENTS.md at the standard and release**  after: W0-01  acceptance: 6
- Files: AGENTS.md, loom-code/.claude-plugin/plugin.json, loom-code/CHANGELOG.md, loom-code/tests/test_write_plan_station_text.py, loom-code/tests/test_engineering_quality_contract.py
- Test: A6 positive: agents_points_to_standard; negative: rule_text_duplicated. Extend `loom-code/tests/test_engineering_quality_contract.py`.
- Risk: agent-decided — replaces the inline wording PR 311 added; repository-only notes stay. Minor bump 3.156.0, renumber if main takes it. Derived manifests and README version strings follow.

## Simplicity check
- One dependency clause in `engineering-quality/SKILL.md`, leaving `engineering-baseline.md` alone — taken
- Leave `implementer.md` alone too — declined: its text limits `docs` to listed cases, and a pointer not seen at the step is often missed

## Questions asked
① — what — 把「何時使用要寫成原則，不疊加觸發詞」放進 loom-code，讓所有用 loom 開發的 skill 都遵守（含抽樣驗收、不加其他規範），這是你要的嗎？
① — what — 除了「何時使用要寫成原則」，這次還要把哪些原則寫進需求？
① — what — 這次要把哪些規則寫進需求？（編號對應上面的整理，含新的第 12 條敘述順序）
① — what — 這次要把哪些規則寫進需求？（第 2 條不加，第 11 條已併入 13）
① — what — 在 loom-code 新增含六條規則的 skill 撰寫標準，寫和審查都遵守，並依上面的抽樣次數驗收，這是你要的嗎？

## Risks
1. user-decided — six rules only; the one-skill-one-job rule and five other candidates stay out.
2. The standard is prose judged by models, so a breach can still pass; only Claude Code is measured here.
3. Editing when-to-use text now costs trial runs; a host that cannot run them reports the change as unverified.
