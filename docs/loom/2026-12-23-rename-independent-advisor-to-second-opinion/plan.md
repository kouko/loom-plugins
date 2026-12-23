# Rename the independent-advisor skill to second-opinion — plan
intent: 2026-12-23-rename-independent-advisor-to-second-opinion@d9257ddee
charter: 1.1

## Current State Evidence
- Forward: `loom-workflow/skills/independent-advisor/SKILL.md` frontmatter `name:` and folder name define what a user or agent invokes.
- Reverse: `using-loom-workflow/SKILL.md`, `critique` READMEs, `external-review/README.md`, `loom-code/contract/manifest.yaml` and root and plugin READMEs name or link the skill.
- Error: `test_contract_manifest.py`, `test_skill_count.py` and `tests/test_skill_capability_boundaries.py` pin the old name and fail on a partial rename.
- Data: `loom-workflow/.claude-plugin/plugin.json` keywords and `docs/loom/evidence/mechanisms.yaml` list the old name; the sync script keeps the Codex `longDescription` verbatim, so it needs a hand edit.
- Boundary: CHANGELOG entries, `docs/skill-dogfood`, dated `docs/loom` records and research keep the old name; one memory entry cites a live test path.

## Task DAG

### Wave 1 — rename and release

**W1-01 Rename the skill everywhere it is live and release both plugins**  acceptance: 1, 2, 3, 4, 5
- Files: loom-workflow/skills/**, loom-workflow/tests/**, loom-workflow release files and READMEs, loom-code/contract/manifest.yaml, loom-code/skills/external-review/README.md, loom-code tests and release files, tests/test_skill_capability_boundaries.py, README.md with docs/loom/evidence/mechanisms.yaml and docs/loom/memory/a-green-package-suite-does-not-cover-ci-only-check-steps.md
- Test: A1 positive: new_name_listed; negative: old_name_absent. A2 positive: other_model_opinion; boundary: named_outside_agent. A3 positive: plain_review_elsewhere; negative: opinion_without_other_model. A4 positive: contract_tokens_kept; negative: body_diff_name_only. A5 positive: links_resolve; negative: live_old_name.
- Risk: agent-decided — one atomic task, since cross-plugin pins fail on a partial rename. `test_independent_advisor_*.py` are renamed with coverage preserved. Description stays unless selection trials misfire. Minor versions: loom-workflow 5.42.0, loom-code 3.120.0.

## Simplicity check
- none found

## Questions asked
① — what — 這樣可以嗎？

## Risks
1. user-decided — no alias for the old name, so calling `independent-advisor` fails after the update (2026-12-23).
2. "Second opinion" is a common phrase, so the skill may be selected for plain reviews; fresh-agent selection trials in acceptance testing cover this.
3. Updating only one of the two plugins leaves a stale name in one README or manifest list; no runtime call uses the name across plugins.
