# Session start names three easily missed skills — plan
intent: 2026-12-26-session-start-names-easily-missed-skills@b40a657d
charter: 1.1

## Current State Evidence
- Forward: `loom-code/hooks/session-start` builds one `body` text; its routing paragraph names no research or architecture skill.
- Reverse: Claude Code, Codex, Antigravity and OpenCode all load that text through their hook files; `test_session_start_words.py` pins it.
- Error: `loom-code/skills/using-loom-code/SKILL.md` line 15 sends an absent intent to `write-plan`; the hook sends it to `capture-intent`.
- Data: the injected text is 648 words in an empty repository; the cap is 2639.
- Boundary: only `loom-code` may be installed; the hook cannot see which other plugins are, so conditions are stated in words.

## Task DAG

### Wave 1 — guidance

**W1-01 Name the three skills and align the router**  after: none  acceptance: 1, 2, 3
- Files: loom-code/hooks/session-start, loom-code/skills/using-loom-code/SKILL.md, loom-code/tests/test_session_start_words.py
- Test: A1 positive: reminder-names-three-uses; boundary: routine-lookup-excluded. A2 positive: design-skills-conditional; negative: unconditional-design-skill. A3 positive: router-matches-hook-entry; boundary: router-without-loom-design.
- Risk: agent-decided: extend the PR #75 routing text, whose reasons still hold; no install detection. Limit research to evidence that could change a decision, so research notes still go direct. Existing assertions are preserved.

### Wave 2 — behaviour evidence and release

**W2-01 Measure selection on unseen requests**  after: W1-01  acceptance: 2, 4, 5
- Files: docs/loom/2026-12-26-session-start-names-easily-missed-skills/evidence/requests.json, docs/loom/2026-12-26-session-start-names-easily-missed-skills/evidence/selection-results.md
- Test: A2 positive: code-only-engineering-research; negative: code-only-no-design-skill. A4 positive: target-selection-rises; negative: feature-bug-ordinary-unchanged. A5 positive: codex-results-recorded; negative: codex-feature-bug-ordinary-unchanged.
- Risk: agent-decided: a fresh agent writes requests without seeing the reminder. Compare trunk and branch hooks by first Skill call, or first SKILL.md read on Codex in a read-only sandbox. Report variance; never retry it away.

**W2-02 Release loom-code 3.129.0**  after: W1-01  acceptance: 6
- Files: loom-code/.claude-plugin/plugin.json, loom-code/.codex-plugin/plugin.json, loom-code/plugin.json, loom-code/package.json, loom-code/CHANGELOG.md, loom-code/README*.md, README.md, loom-code/tests/test_write_plan_station_text.py
- Test: A6 positive: release-metadata-synchronized; negative: stale-version-string.
- Risk: agent-decided: minor bump because station guidance changes. Edit the Claude manifest, then run `scripts/sync_codex_manifests.py --all`; CHANGELOG entry and version pin are deliverables.

## Simplicity check
- Keep the trial runner in scratch space; commit only requests and results with commands — taken
- Put new assertions only in `test_session_start_words.py` — taken

## Questions asked
1 — what — 這是你要的嗎？

## Risks
1. Selection is measured, not research quality; the intent puts quality out of scope.
2. The reminder could pull ordinary requests into Loom; W2-01 includes feature, bug and non-Loom requests as controls.
3. Trials must not edit files or raise the user's skill usage counters; Claude Code tool calls are denied by a trial-only hook; Codex runs in a read-only sandbox.
