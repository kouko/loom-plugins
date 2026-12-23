# Put git-memory in execution order and split conditional rules — plan
intent: 2026-12-23-restructure-git-memory@234786a62
charter: 1.1

## Current State Evidence
- Forward: `loom-workflow/skills/git-memory/SKILL.md` "Compose at each git boundary" routes commits and PRs; "Privacy gate" comes after the merge and squash sections.
- Reverse: `loom-code/skills/ship/references/draft.md` and `loom-code/skills/ship/references/land.md` invoke the skill by name only; no outside file cites its procedures except tests.
- Error: `loom-workflow/skills/git-memory/protocols/compose-pr.md` puts an example and skip list between Steps 5 and 6, and diagram choice after drafting.
- Data: words at 7ba620399: `loom-workflow/skills/git-memory/SKILL.md` 1533, `loom-workflow/skills/git-memory/protocols/compose-pr.md` 1718, `loom-workflow/skills/git-memory/standards/memory-conventions.md` 1075; six runtime guides total 6628.
- Boundary: `loom-workflow/tests/git-memory/test_loom_delegation.py` allows each routed procedure to be named once, in the entry table only; scripts, recall and the judge spec stay unchanged.

## Task DAG

### Wave 1 — guides

**W1-01 Reorder the entry and split conditional procedures**  after: none  acceptance: 1, 2, 3, 4, 5, 6
- Files: loom-workflow/skills/git-memory/SKILL.md, loom-workflow/skills/git-memory/protocols/compose-commit.md, loom-workflow/skills/git-memory/protocols/compose-pr.md, loom-workflow/skills/git-memory/protocols/non-loom-pr.md, loom-workflow/tests/
- Test: A1 positive: gate-after-compose; negative: gate-after-verify. A2 positive: routine-entry-only; negative: verify-inline. A3 positive: loom-route; negative: conventions-forced. A4 positive: carriers-kept; boundary: verify-on-demand. A5 positive: gate-text-equal; negative: exception-widened. A6 positive: words-fewer; negative: rule-lost.
- Risk: agent-decided: `non-loom-pr.md` holds layout and merge checks. Privacy copies stay. Repoint `test-git-memory-raw-footer-mandate.sh`, `test-git-memory-carrier-doctrine.sh`, `test_git_memory_compaction.py`, `test_compose_commit.py`, `test_compose_pr.py`; coverage preserved.

### Wave 2 — release

**W2-01 Release loom-workflow 5.41.0**  after: W1-01  acceptance: 6
- Files: loom-workflow/.claude-plugin/plugin.json, loom-workflow/CHANGELOG.md, loom-workflow/README.md, loom-workflow/README.ja.md, loom-workflow/README.zh-TW.md, README.md, loom-workflow/tests/scripts/test_release_metadata.py, derived manifests
- Test: A6 positive: release-metadata-synchronized; negative: stale-version-rejected.
- Risk: agent-decided: minor bump because skill guidance changes; derived manifests come from `scripts/sync_codex_manifests.py --all`.

## Simplicity check
- One new file for non-Loom layout and merge checks instead of two — taken
- Put non-Loom rules in the trailer conventions — declined: memory-bearing commits would load PR layout rules
- Drop the repeated privacy steps — declined: the user limited the privacy gate to moving

## Questions asked
① — what — 這是你要的嗎？

## Risks
1. A moved rule can be lost. Every removed sentence must map to a surviving sentence; reviewers and acceptance testing check this against 7ba620399.
2. An agent may not open a split file. Acceptance testing runs Loom, non-Loom and routine-commit cases with fresh agents.
3. user-decided — total words must fall, so moving text alone is insufficient; duplicates of the squash caveat, placement rules and skip list are deleted.
4. Close-out: when confirming at ①, the user wrote 「是，pr開完沒問題就直接幫我合併」, a request to carry this change through its merge.
