# SessionStart continuation guidance — plan
intent: 2026-11-30-session-start-continuation-guidance@ec5ffe19
charter: 1.1

## Current State Evidence
- Forward: `loom-code/hooks/session-start` injected body routes work and defines three confirmation points but does not explicitly require same-turn action.
- Reverse: `loom-code/hooks/hooks.json`, `hooks-codex.json`, `hooks-opencode.json` register the shared hook; `agy_adapter.py` invokes it for initial context.
- Error: historical selected 0.172.0 confirmations 6/7 stopped; prior controlled synthetic comparisons never reproduced the failure; existing Stop check is post-review delivery only.
- Data: the hook renders only hookSpecificOutput.additionalContext, derives stations from manifest, and reports kickoff defaults.
- Boundary: `loom-code/tests/test_session_start_words.py` enforces 2639-word cap; adapter/loader tests exercise injection; existing delivery stop tests protect stop semantics.

## Task DAG

**W1-01 Compare short continuation prompt variants on matched cases** after: none acceptance: 3
- Files: `docs/loom/2026-11-30-session-start-continuation-guidance/evidence/behavior.md`
- Test: A3 positive: confirmed-and-explicit-execution-actual-tool-call; negative: legitimate-wait-cancel-or-completed-no-action.
- Risk: agent-decided — real isolated CLI where available, synthetic historical-shaped scenarios, matched full startup payloads and completed tool-result scoring; retain baseline ceiling, null effects, errors and limits. Select shortest non-regressing wording.

**W2-01 Add minimal shared prompt and cross-host regression checks** after: W1-01 acceptance: 1,2,4
- Files: `loom-code/hooks/session-start`, `loom-code/tests/test_session_start_words.py`, `docs/loom/2026-11-30-session-start-continuation-guidance/evidence/platforms.md`
- Test: A1 positive: rendered-continuation; negative: old-output-misses-guidance. A2 positive: preserved-human-boundaries; negative: no-hook-or-stop-change. A4 positive: canonical-output-four-adapter-paths; boundary: word-cap.
- Risk: agent-decided — one shared short paragraph, no additional mechanism or injected state; reuse existing adapter/loader tests and observe selected paragraph; distinguish structural integration from actual host invocation.

**W3-01 Synchronize release** after: W2-01 acceptance: 5
- Files: `loom-code/.claude-plugin/plugin.json`, `loom-code/.codex-plugin/plugin.json`, `loom-code/plugin.json`, `loom-code/package.json`, `loom-code/CHANGELOG.md`, `loom-code/tests/test_write_plan_station_text.py`
- Test: A5 positive: synchronized-manifest-release-pin; boundary: no-new-gate.
- Risk: agent-decided — minor bump for shared workflow guidance; changelog describes scope and bounded evidence, pin test rewrite and canonical manifest sync.

**W3-02 Synchronize documentation versions** after: W3-01 acceptance: 5
- Files: `README.md`, `loom-code/README.md`, `loom-code/README.ja.md`, `loom-code/README.zh-TW.md`
- Test: A5 positive: version-and-guide-consistency; boundary: no-new-stage.
- Risk: agent-decided — only update existing version text, no additional runtime or workflow documentation duplication.

## Simplicity check
- none found

## Questions asked
① — what — 請確認正式實作範圍。

## Risks
1. user-decided — use common SessionStart guidance only and compare prompt variants through dogfood testing; preserve existing confirmation and Stop checks.
2. agent-decided — wording-only improvement may not change model behavior, and startup context may be diluted in long sessions; neither an enforcement guarantee nor a root-cause fix.
3. agent-decided — actual host tests use synthetic data and read-only work; no private transcripts, no unauthorized calls or mutations.
