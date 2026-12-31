# Fewer command approval prompts — plan
intent: 2026-12-30-fewer-command-approval-prompts@8942c7983d48dcc619bb661aa69a040e0d2437a0
charter: 1.1

## Current State Evidence
- Forward: the edit-tool rule in `loom-code/agents/acceptance-tester.md` step 3 and the last trap of `adversary.md` and `implementer.md` covers writing files only, not running commands.
- Reverse: `loom-code/tests/test_agent_model_frontmatter.py::test_only_the_three_writing_roles_carry_the_edit_tool_rule` pins that rule's words in exactly those three roles.
- Error: both observed prompts matched host ask rules for changing a git remote; no loom instruction or example asks for that action.
- Data: the three files hold 2954 words together (923, 698, 1333, by `wc -w`).
- Boundary: `reviewer.md` may only read and search; it stays unchanged.

## Task DAG
Wave 0 rewrites the rule. Wave 1 compares both versions on one fixture. Wave 2 bumps release metadata, after the comparison, so a failed comparison returns to W0-01 first.

**W0-01 Extend the edit-tool rule to running commands**  after: none  acceptance: 3, 4
- Files: `loom-code/agents/acceptance-tester.md`, `loom-code/agents/adversary.md`, `loom-code/agents/implementer.md`, `loom-code/tests/test_agent_model_frontmatter.py`
- Test: A3 positive: `three-writing-roles-carry-rule`; negative: `role-without-rule-fails`. A4 positive: `total-words-at-most-2954`; boundary: `no-other-rule-dropped`.
- Risk: agent-decided: same words in all three roles, added words paid for by tightening the same files. The existing test in `test_agent_model_frontmatter.py` widens; the earlier edit-tool decision (#289) is kept.

**W1-01 Compare old and new instructions on one fixture**  after: W0-01  acceptance: 1, 2
- Files: `docs/loom/2026-12-30-fewer-command-approval-prompts/evidence/`
- Test: A1 positive: `new-half-or-less`; negative: `counter-flags-known-prompts`. A2 positive: `all-planted-defects-found`; negative: `correct-rows-not-failed`.
- Risk: agent-decided: expected verdicts and the unneeded actions are written before any run; the counter must flag both observed commands. Runs are fresh agents, three per version; no run is discarded.

**W2-01 Bump loom-code to 3.146.0**  after: W1-01  acceptance: 3
- Files: `loom-code/.claude-plugin/plugin.json`, `loom-code/CHANGELOG.md`, `loom-code/README.md`, `loom-code/README.ja.md`, `loom-code/README.zh-TW.md`, `README.md`, `loom-code/tests/test_write_plan_station_text.py`
- Test: A3 positive: `release-metadata-synced`; negative: `stale-version-rejected`.
- Risk: agent-decided minor bump because agent guidance changes; derived manifests come from `scripts/sync_codex_manifests.py --all`. The number moves up if another change merges first.

## Simplicity check
- check both A4 cases once as evidence and widen the one existing regex, with no new permanent test — taken

## Questions asked
① — what — 確認要讓 loom 的三種 agent 改用簡短、單一動作的指令，以減少核准提示嗎？
① — what — 要用哪個方案減少 loom agent 的核准提示？

## Risks
1. user-decided — reword the agent instructions instead of adding a blocking hook or changing the organisation's rules: smallest change, no safeguard loosened.
2. Three runs per version is a small sample, and counted commands are not actual prompts; the record states both limits.
3. The old version may show no approval-needing command; the report then says that part is unproven, as the intent requires.
