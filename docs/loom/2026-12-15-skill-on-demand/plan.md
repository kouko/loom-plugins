# Skill on demand — plan
intent: 2026-12-15-skill-on-demand@6ea58d5112
spec: docs/loom/2026-12-15-skill-on-demand/spec.md@c0d3b3b99
charter: 1.1

## Task DAG

Wave 1 — independent public-source transport and workflow decisions.

**W1-01 Constrained temporary reader**  after: none  acceptance: 5, 7
- Files: loom-workflow/skills/skill-on-demand/scripts/read_source.py (CLI entry), loom-workflow/tests/skill-on-demand/test_reader.py
- Test: A5 positive: pinned-read; negative: arbitrary-url. A7 positive: inert-template; boundary: cancellation-cleanup. Detect leaked credentials and residual files.
- Risk: agent-decided — REQ-5, REQ-7 local fixed origins only, no redirects or external authority. No free text queries.

**W1-02 Selection and delivery contract**  after: none  acceptance: 1, 2, 3, 4, 6
- Files: loom-workflow/skills/skill-on-demand/SKILL.md, loom-workflow/skills/skill-on-demand/references/catalog.md, loom-workflow/skills/using-loom-workflow/SKILL.md, loom-workflow/tests/skill-on-demand/test_selection.py
- Test: A1 positive: origins; negative: aliases. A2 positive: editable; negative: stale. A3 positive: local; negative: quoted. A4 positive: partial; negative: missing-machine. A6 positive: gap; negative: offline. Detect unsafe routing and lost source attribution.
- Risk: agent-decided — REQ-6 use public vocabulary and pinned upstream entries. Separate missing evidence from missing methods.

Wave 2 — integrate the reader and package.

**W2-01 Integration and portable instructions**  after: W1-01, W1-02  acceptance: 6, 7
- Files: loom-workflow/skills/skill-on-demand/SKILL.md, loom-workflow/skills/skill-on-demand/references/catalog.md, loom-workflow/tests/skill-on-demand/test_integration.py, tests/test_loom_skill_description_catalog.py
- Test: A6 positive: catalog-query; negative: private-input. A7 positive: copied-package; negative: absent-source. Detect drift between examples and supported inputs.
- Risk: agent-decided — REQ-7 exercise installed layout with synthetic responses, no real project data.

**W3-01 Release loom-workflow 5.35.0**  after: W2-01  acceptance: 3
- Files: loom-workflow/.claude-plugin/plugin.json, derived manifests via scripts/sync_codex_manifests.py, loom-workflow/CHANGELOG.md, loom-workflow/README.md, loom-workflow/README.ja.md, loom-workflow/README.zh-TW.md, README.md, loom-workflow/tests/scripts/test_release_metadata.py
- Test: A3 positive: synchronized-release; negative: stale-pin. Rewrite existing pin to 5.35.0 and include CHANGELOG entry.
- Risk: agent-decided — REQ-3 synchronize release surfaces after final integration.

Wave 4 — integration failures exposed by the package inventory.

**W4-01 Navigation and inventory**  after: W3-01  acceptance: 3
- Files: loom-workflow/skills/skill-on-demand/README.md, loom-workflow/README*.md, README.md, loom-workflow/tests/scripts/test_skill_count.py, loom-code/tests/test_opencode_loader.py
- Test: A3 positive: visible-tool; negative: missing-guide. Existing navigation, loader and count checks caught the missing entry.
- Risk: agent-decided — REQ-3 keep the tool outside lifecycle routing.

**W4-02 Count the shipped skill and release loom-code 3.102.2**  after: W4-01  acceptance: 3
- Files: docs/loom/evidence/mechanisms.yaml, loom-code/scripts/check_mechanisms.py (entry), loom-code/tests/test_check_mechanisms.py, loom-code/CHANGELOG.md, loom-code/.claude-plugin/plugin.json and generated manifests, loom-code/README*.md, README.md, loom-code/tests/test_write_plan_station_text.py
- Test: A3 positive: registered-tool; negative: next-unbudgeted-tool. Adjust the 3.102.2 release pin and CHANGELOG entry in step with the checker.
- Risk: agent-decided — REQ-3 count discoverable tools independently of the lifecycle manifest. Keep the next unregistered tool blocked.

**W5-01 Graduate two probe tests**  after: W4-02  acceptance: 5, 7
- Files: docs/loom/2026-12-15-skill-on-demand/evidence/probes/test_short_response.py, docs/loom/2026-12-15-skill-on-demand/evidence/probes/test_cleanup_signal.py, `loom-workflow/tests/skill-on-demand/test_adversarial_short_response.py`, `loom-workflow/tests/skill-on-demand/test_adversarial_cleanup_signal.py`
- Test: A5 positive: complete-read; negative: short-body. A7 positive: clean-exit; boundary: signal-at-unlink. Preserve the two cases that caught actual defects.
- Risk: agent-decided — REQ-5 and REQ-7 keep both cases in the standard workflow suite.

## Simplicity check
- Merge routing with integration — declined: copied-package checks exercise a separate trust boundary after both independent inputs exist.
- Local instructions without a bounded reader — declined: temporary file cleanup and destination restrictions must be testable.
- No persistent store or new service — taken

## Questions asked
① — what — Loom 的 capture-intent 要先釐清會改變權限的需求。首版找到 Skill 後，要能直接做到哪一步？
① — what — 什麼情況可以開始向外查找 Skill？
① — what — 你同意以上首版範圍嗎？
② — behaviour — 這樣的使用體驗符合你的預期嗎？

## Risks
1. Only bundled local policy approves origins before retrieval. A directory link or redirect cannot expand them. Leave rejected destinations unverified without contacting them.
2. Automatic search can reveal a topic. Use finite generic terms and enforce offline precedence. Treat all fetched content as data.
3. Test cooperative cancellation separately from process death. Report cleanup failures without broad deletion.
