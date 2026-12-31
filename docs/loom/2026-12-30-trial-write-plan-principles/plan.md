# Compare a principles version of write-plan with the current one — plan
intent: 2026-12-30-trial-write-plan-principles@d3e5871f
charter: 1.1

## Current State Evidence
- Forward: write-plan at 6989f1d7 holds 10,932 words; the main file and four judgement references hold 5,283 of them.
- Reverse: `test_ship_risk_section_agent_decided_door.py` compares ship's copy of the five classes; `test_write_plan_shape_text.py` pins one sentence of the interview file.
- Error: eight pilot runs showed 73.2% against 72.5% recall and no usage gain, so the goal became easier maintenance.
- Data: `evidence/comparison/fixture/` is a small tool; `runs.py` gives each run 120 user tasks outside version control.
- Boundary: the four write-plan gates keep their ids and protections; the tests on them pass with the new text.

## Task DAG

### Wave 1 — fix the measure

**W1-01 Principles text, rule map and measure committed before any run**  acceptance: 2, 4
- Files: docs/loom/2026-12-30-trial-write-plan-principles/evidence/version-y/*.md, docs/loom/2026-12-30-trial-write-plan-principles/evidence/comparison/**
- Test: A2 positive: measure_precedes_first_run; negative: changed_measure_detected. A4 positive: every_rule_mapped; negative: dropped_rule_named.
- Risk: agent-decided — a fixed reply script stands in for the user, so both versions get the same answers. A reply may not fit a message; both versions carry this equally.

### Wave 2 — compare

**W2-01 Confirmation runs, then plan runs unless protections got worse**  after: W1-01  acceptance: 1
- Files: docs/loom/2026-12-30-trial-write-plan-principles/evidence/trial-record.md, docs/loom/2026-12-30-trial-write-plan-principles/evidence/comparison/results/*
- Test: A1 positive: every_run_listed; negative: missing_run_named.
- Risk: agent-decided — two blind judges, counted strictly and loosely. A stop after the first group ends the comparison and changes no skill file.

### Wave 3 — adopt only when the bar is met

**W3-01 Replace the five files and release**  after: W2-01  acceptance: 3, 5, 6, 7
- Files: loom-code/skills/write-plan/**, loom-code/skills/ship/references/one-way-door.md, loom-code/tests/test_write_plan_shape_text.py, loom-code/tests/test_write_plan_station_text.py, loom-code/**/plugin.json, loom-code/package.json, loom-code/*.md, README.md
- Test: A3 positive: bar_met_adopts; negative: bar_missed_keeps_current. A5 positive: gates_kept; negative: unconfirmed_never_planned. A6 positive: station_20_percent_fewer; boundary: rule_count_equal. A7 positive: steps_in_use_order; negative: no_forward_jump.
- Risk: agent-decided — ship's copy of the five classes takes the shorter text so the copies stay equal. One pinned interview sentence changes with the removed forward jump; its order check stays.

## Simplicity check
- none found

## Questions asked
① — consequence — 開始比較「寫計畫」的原則版與現行版嗎？
① — consequence — 參考文件裡的規則也要改成原則嗎？
① — consequence — 照這兩份需求開始，同時做「刪重複」和「改成原則」嗎？

## Risks
1. user-decided — widen the change to four references and ask before merging (2026-12-31).
2. The bar was changed after eight results were seen; the protocol and the record say so.
3. Three runs per cell cannot detect small differences; no significance is claimed.
4. Agents run on one model and one host, so the result may not hold on other hosts.
5. The current version stays pinned at 6989f1d7; adoption re-applies on the latest trunk.
6. The comparison missed the bar (`evidence/trial-record.md`), so W3-01 is not built and Acceptance 5, 6 and 7 do not apply.
7. agent-decided — the measuring programs and the small tool leave the final tree, because a change's records may hold no program outside its probes folder; commit 0a746a99 keeps them.
