# Architecture exploration assessment — plan
intent: 2026-11-30-architecture-assessment@42b2d191
charter: 1.1

## Current State Evidence
- Forward: `loom-code/skills/engineering-quality/SKILL.md` Existing-code assessment already scopes by history, traces public entries/callers/tests, and requires small evidence-backed alternatives.
- Reverse: its Standards consultation section returns selected private reference topics to named consumers without inspecting projects; callers in `loom-code/tests/test_engineering_quality_contract.py` assert the public provider.
- Error: prior paired application comparison found three candidates per method, two overlapping, not superiority; mere navigation friction is not a confirmed defect.
- Data: `loom-code/skills/engineering-quality/references/code-design-standard.md` §§2–6 already owns abstraction, duplication, depth, deletion and testability rules; do not duplicate or extend these shared standards.
- Boundary: `loom-code/tests/test_engineering_quality_contract.py` and release metadata pin `loom-code/tests/test_write_plan_station_text.py` protect provider structure and release consistency; assessment remains read-only.

## Task DAG

**W1-01 Draft narrowly scoped assessment guidance and compare behavior** after: none acceptance: 1,2,3,4
- Files: `loom-code/skills/engineering-quality/SKILL.md`, `docs/loom/2026-11-30-architecture-assessment/evidence/comparison.md`
- Test: A1 positive: evidence-backed friction; negative: generic smell. A2 positive: ranked grounded alternative; negative: unproven improvement. A3 positive: untouched consultation; boundary: read-only assessment. A4 positive: matched independent cases; negative: longer-only/no meaningful improvement.
- Risk: agent-decided — edit only assessment prose, compare baseline and candidate using identical scope and source budget with independent contexts; keep actual reports and evidence limits, accept only a concrete improvement without worse grounding; otherwise retain baseline and record outcome.

**W2-01 Release only if comparison supports adoption** after: W1-01 acceptance: 5
- Files: `loom-code/.claude-plugin/plugin.json`, `loom-code/.codex-plugin/plugin.json`, `loom-code/plugin.json`, `loom-code/package.json`, `loom-code/CHANGELOG.md`, `loom-code/tests/test_write_plan_station_text.py`
- Test: A5 positive: synchronized-release-metadata-and-package-suite; boundary: unchanged-standards-and-mechanisms.
- Risk: agent-decided — if adopted, patch bump (non-station assessment guidance), new changelog entry, existing release pin rewrite and generated metadata sync; otherwise no plugin release or new mechanism.

**W2-02 Synchronize existing documentation** after: W2-01 acceptance: 5
- Files: `loom-code/skills/engineering-quality/README.md`, `loom-code/README.md`, `loom-code/README.ja.md`, `loom-code/README.zh-TW.md`, `README.md`
- Test: A5 positive: assessment-guide-and-version-sync; boundary: no-new-skill-doc.
- Risk: agent-decided — update existing guides and version strings only when release is adopted, no new README.

## Simplicity check
- none found

## Questions asked
① — what — 確認上述範圍嗎？

## Risks
1. user-decided — only the read-only existing-code assessment mode, no new Skill, gate, mandatory visualization or target-project change.
2. agent-decided — matched comparison uses source-based independent assessment, not native invocation or population-level superiority; no external CLI or private application data.
3. agent-decided — preserve failed/no-benefit comparison; if insufficient evidence, leave current Skill and its release unchanged.
