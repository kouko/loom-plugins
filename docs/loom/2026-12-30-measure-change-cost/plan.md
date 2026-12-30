# Measure what each change cost — plan
intent: 2026-12-30-measure-change-cost@a50bfc1
charter: 1.1

## Current State Evidence
- Forward: `docs/loom/<change-id>/attestation.json` holds final verdicts only; no time, round, token or subagent count exists in the repository.
- Reverse: `loom-workflow/skills/skill-retro/scripts/ingest.py` reads the same logs but skips subagents and drops usage; it mines friction, not cost.
- Error: the log format is undocumented; ingest.py already skips lines it cannot read, without counting them.
- Data: one reply spans several lines repeating its usage; subagent logs carry the parent's session id and a sibling meta file with the agent type.
- Boundary: root `scripts/` holds repository tools outside every plugin, so no version bump applies. No earlier decision covers cost measurement.

## Task DAG

### Wave 0
**W0-01 Measure cost per change from session logs**  acceptance: 1, 2, 3, 5, 6, 7, 8
- Files: scripts/measure_change_cost.py (entry: measure, render, main), tests/test_measure_change_cost.py
- Test: A1 positive: stage time; negative: utility. A2 positive: split reply; negative: copied history. A3 positive: fixed window; boundary: growth. A5 positive: nine; boundary: ten. A6 positive: ranking; negative: small. A7 positive: counts; negative: unreadable. A8 positive: read-only; negative: private.
- Risk: Agent-decided: rank by input, cache write and output; list cache reads apart, since they dominate counts at a small price. Side follows the loaded plugin version before start time.

### Wave 1
**W1-01 Record the #297 comparison**  after: W0-01  acceptance: 4
- Files: docs/loom/2026-12-30-measure-change-cost/evidence/measurement.md
- Test: A4 positive: real-log run; negative: claim that cannot be reproduced.
- Risk: Agent-decided: only totals, agent names and this repository's change ids are committed. The program runs on the user's computer; logs never leave it.

## Simplicity check
- Match a subagent by branch or its dispatching session only, not by its prompt text — declined: real logs lost all 11 subagents of one change dispatched from main; the prompt now counts last
- Read the agent type from its own log and meta file only, without joining the dispatching call — taken

## Questions asked
- ① — what — 這是你要的嗎？
- ① — what — 確認上一則訊息的量測需求，這是你要的嗎？

## Risks
1. user-decided — keep the repeatable program and open a PR; merging stays a separate decision.
2. After-side runs may be too few hours after #297 merged; the output then says so and draws no conclusion.
3. The log format can change without notice; skipped lines are counted so a silent drop shows.
4. A draft was written before confirmation, then paused; the user confirmed before it continued.
