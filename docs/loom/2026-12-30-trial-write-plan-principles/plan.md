# Compare a principles version of write-plan with the current one — plan
intent: 2026-12-30-trial-write-plan-principles@cbc6aefe
charter: 1.1

## Current State Evidence
- Forward: `loom-code/skills/write-plan/SKILL.md` at 6989f1d7, 2,020 words, is the current version under test; its 25 reference files stay unchanged.
- Reverse: `loom-code/tests/test_write_plan_station_text.py` and `tests/test_skill_capability_boundaries.py` pin that file's text and routing.
- Error: `docs/loom/2026-12-23-trial-bug-fix-principles/evidence/trial-record.md` shows an uninformative first case and a clause edited after results were seen.
- Data: six merged December changes supply intent, parent commit and files modified at merge; `git diff-tree` recomputes them.
- Boundary: gates `write-plan.no-plan-without-confirmed-intent` and `write-plan.post-decision-conservative-default` must survive any rewrite.

## Task DAG

### Wave 1 — fix the measure, then measure usage

**W1-01 Protocol, scorer, principles text and rule map committed before any run**  acceptance: 2, 4
- Files: docs/loom/2026-12-30-trial-write-plan-principles/evidence/protocol.md, docs/loom/2026-12-30-trial-write-plan-principles/evidence/score.py, docs/loom/2026-12-30-trial-write-plan-principles/evidence/prepare.py, docs/loom/2026-12-30-trial-write-plan-principles/evidence/principles.md, docs/loom/2026-12-30-trial-write-plan-principles/evidence/rule-map.md
- Test: A2 positive: protocol_precedes_first_run; negative: changed_measure_detected. A4 positive: every_rule_mapped; negative: uncarried_rule_named.
- Risk: agent-decided — files modified or deleted at merge are the answer key; new files are excluded because a plan may name them differently. Other correct designs may touch other files; both versions carry this error equally.

**W1-02 Eight pilot runs and measured usage**  after: W1-01  acceptance: 1
- Files: docs/loom/2026-12-30-trial-write-plan-principles/evidence/trial-record.md, docs/loom/2026-12-30-trial-write-plan-principles/evidence/scores.json
- Test: A1 positive: every_run_listed; boundary: failed_run_listed.
- Risk: Stop here and ask the user whether to finish the 48 runs. The pilot counts towards the total.

### Wave 2 — finish the comparison

**W2-01 Remaining runs, held-out cases last**  after: W1-02  acceptance: 1
- Files: docs/loom/2026-12-30-trial-write-plan-principles/evidence/trial-record.md, docs/loom/2026-12-30-trial-write-plan-principles/evidence/scores.json, docs/loom/2026-12-30-trial-write-plan-principles/evidence/runs/*.md
- Test: A1 positive: all_runs_scored; negative: missing_run_named.
- Risk: agent-decided — blind agents judge user protection from shuffled plans. Full plan text is kept only for failed or protection-relevant runs. A missed bar ends the change without touching the skill.

### Wave 3 — adopt only when the bar is met

**W3-01 Replace the main file and release**  after: W2-01  acceptance: 3, 5, 6
- Files: loom-code/skills/write-plan/SKILL.md, loom-code/tests/test_write_plan_station_text.py, loom-code/**/plugin.json, loom-code/plugin.json, loom-code/package.json, loom-code/README*.md, loom-code/CHANGELOG.md, README.md
- Test: A3 positive: bar_met_adopts; negative: bar_missed_keeps_current. A5 positive: gates_kept; negative: unconfirmed_intent_refused. A6 positive: fewer_words; boundary: rule_count_unchanged.
- Risk: agent-decided — minor version after the latest trunk release. The tested text ships unchanged; existing write-plan tests preserve their coverage and already pass with it.

## Simplicity check
- Write the rule map before the runs instead of as a late task — taken
- Merge replacing the main file and its release into one task — taken
- Fold the preparation script into the scorer — declined: each is small and runs at a different time
- Keep only scores and failed or protection-relevant plans, not 48 plan files — taken
- Drop the case-replacement option — taken

## Questions asked
① — consequence — 開始比較「寫計畫」的原則版與現行版嗎？

## Risks
1. user-decided — measure usage with eight runs first, then ask whether to finish all 48 (2026-12-30).
2. Four runs per cell cannot detect small differences; the record states the spread and claims no significance.
3. Agents run on one model and one host, so the result may not hold on other hosts.
4. Other open changes edit loom-code. The current version under test stays pinned at 6989f1d7; adoption re-applies on the latest trunk.
