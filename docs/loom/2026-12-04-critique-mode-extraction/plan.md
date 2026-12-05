# Conditional critique mode procedures — plan
intent: 2026-12-04-critique-mode-extraction@f146db0d
charter: 1.1

## Current State Evidence
- Forward: `loom-workflow/skills/critique/SKILL.md`, Choosing the mode selects proposal or complexity before either full inline procedure.
- Reverse: `loom-design/skills/capture-intent/SKILL.md`, complexity check calls critique; `loom-workflow/skills/using-loom-workflow/SKILL.md` routes proposal judgment here.
- Error: `loom-workflow/tests/scripts/test_critique_compaction.py`, current checks assume inline mode headings; historical extraction evidence warns against deriving preservation checks only from shortened text.
- Data: `loom-workflow/skills/critique/SKILL.md`, 2,297 whitespace-delimited words; four bundled mindset references serve complexity mode.
- Boundary: `loom-workflow/skills/critique/`, preserve frontmatter, mode semantics and mindset content; existing research audit remains in the original worktree.

## Task DAG
### Wave 1 — Extract and verify, then release

**W1-01 Extract the two mode procedures with evidence** after: none acceptance: 1, 2, 3, 4
- Files: loom-workflow/skills/critique/SKILL.md, loom-workflow/skills/critique/references/proposal.md, loom-workflow/skills/critique/references/complexity.md, loom-workflow/tests/scripts/test_critique_compaction.py, loom-workflow/tests/critique/, docs/loom/2026-12-04-critique-mode-extraction/evidence/
- Test: A1 positive: accounted-loads; negative: relocated-is-not-total-saving. A2 positive: single-mode; boundary: multi-item-order. A3 positive: baseline-equivalence; negative: missing-rule. A4 positive: isolated-package; negative: dangling-route.
- Risk: agent-decided — preserve baseline before editing, retain shared routing, move procedures verbatim except location-dependent references; preserve existing test coverage, add executable change/add/remove/locate checks and fresh behavioral evidence, not after-only phrase pins.

**W1-02 Synchronize release metadata** after: W1-01 acceptance: 4
- Files: loom-workflow/.claude-plugin/plugin.json, loom-workflow/.codex-plugin/plugin.json, loom-workflow/plugin.json, loom-workflow/package.json, loom-workflow/CHANGELOG.md, loom-workflow/tests/scripts/test_release_metadata.py
- Test: A4 positive: release-metadata; negative: stale-version.
- Risk: agent-decided — station guidance changes require a minor version; edit Claude SSOT and regenerate exports with scripts/sync_codex_manifests.py --all; preserve other plugin versions.

**W1-03 Synchronize displayed release versions** after: W1-02 acceptance: 4
- Files: loom-workflow/README.md, loom-workflow/README.ja.md, loom-workflow/README.zh-TW.md, README.md
- Test: A4 positive: readme-version; negative: mismatched-release.
- Risk: agent-decided — change only current loom-workflow version strings; preserve prior release history and unrelated text.

## Simplicity check
- none found

## Questions asked
① — what — 這是否符合你的意思？

## Risks
1. agent-decided — evaluate conditional loading, not whole-package reduction; preserve all mode rules, with entrypoint/package/observed-read accounting reported separately.
2. agent-decided — fresh baseline/candidate tasks must exercise proposal, complexity and their combination; do not claim exact prose identity or general model-quality improvement.
3. agent-decided — keep previous cross-skill audit local; publish only bounded critique source/evidence, not private session transcripts or the raw session index.
4. agent-decided — baseline and candidate behavior require separate contexts; reference paths and the four-mindset selector must remain valid after adding mode files.
