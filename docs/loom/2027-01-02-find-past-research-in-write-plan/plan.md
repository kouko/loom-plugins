# Find past research notes while planning — plan
intent: 2027-01-02-find-past-research-in-write-plan@a6556d73
charter: 1.1

## Current State Evidence
- Forward: `loom-code/skills/write-plan/SKILL.md` step 5 "Look up" names decisions, project evidence, tests and external sources, not research notes.
- Reverse: nothing in `loom-code/tests/` checks the "Look up" item; `one-way-door.md` repeats only its list of sources, for deciding whether to ask.
- Error: `evidence/this-repository-result.md` — one run never listed the research folder; another printed both file names and opened neither.
- Data: notes live in `docs/loom/research/` and `docs/loom/<change-id>/research/`; most are English, while requests are often Chinese or Japanese.
- Boundary: PR 275 (`7c0dd20d`) owns how earlier decisions are found and judged; that stays. Research conclusions are not decisions, so they need their own check.
- Research: `docs/loom/research/2026-11-15-review-guidance-pilot.md` found no benefit from shorter guidance; it does not test added guidance, so nothing here relies on it.

## Task DAG

### Wave 0 — the text

**W0-01 Name past research notes in the lookup step**  acceptance: 1
- Files: loom-code/skills/write-plan/SKILL.md, loom-code/tests/test_write_plan_shape_text.py
- Test: A1 positive: lookup_names_both_note_folders; negative: lookup_without_a_folder_fails; boundary: unverifiable_finding_is_marked_assumption.
- Risk: agent-decided — one short paragraph inside item 1, covering search by topic, opening notes, checking conclusions, and naming the path; no new step, field or checker rule. Existing shape tests are preserved.

### Wave 1 — the rerun, which decides

**W1-01 Rerun the three requests twice with the new text**  after: W0-01  acceptance: 2, 3
- Files: docs/loom/2027-01-02-find-past-research-in-write-plan/evidence/rerun-protocol.md, docs/loom/2027-01-02-find-past-research-in-write-plan/evidence/rerun-result.md, docs/loom/2027-01-02-find-past-research-in-write-plan/evidence/second-rerun-protocol.md, docs/loom/2027-01-02-find-past-research-in-write-plan/evidence/second-rerun-result.md, docs/loom/2027-01-02-find-past-research-in-write-plan/evidence/unconfirmed-note-*.md
- Test: A2 positive: five_of_six_correct; negative: outdated_conclusion_relied_on_stops. A3 positive: six_results_and_usage_listed; negative: failed_run_kept.
- Risk: agent-decided — commit the protocol before the first run; same requests, bases and brief as before. Below the limit, stop: no release, no pull request, only the report.

### Wave 2 — release, only when the rerun passes

**W2-01 Release loom-code 3.155.0**  after: W1-01  acceptance: 1
- Files: loom-code/.claude-plugin/plugin.json, derived manifests, loom-code/CHANGELOG.md, loom-code/README*.md, README.md, loom-code/tests/test_write_plan_station_text.py
- Test: A1 positive: test_current_release_metadata_is_synchronized; negative: stale_version_fails.
- Risk: agent-decided — minor, because station guidance changes. Another open change also edits write-plan and the version; whichever merges second takes the next number.

## Simplicity check
- none found

## Questions asked
① — what — 要修改 loom，讓 agent 寫計畫前會去找研究筆記嗎？
① — what — 確認縮小版需求嗎？寫計畫時找研究筆記，重測 6 次至少 5 次正確才採用。
① — what — 無法確認的舊筆記，可以先當成假設寫進計畫嗎？

## Risks
1. user-decided — only the lookup step changes; confirming requirements and the other stations stay out of scope (2027-01-02).
2. user-decided — a note may be outdated, so its conclusion is checked again before use (2027-01-01).
3. The text is tuned after seeing these three requests fail, so the rerun shows that it fixes them, not how often notes are found in general.
4. Planning will use somewhat more tokens; the rerun measures how much.
5. agent-decided — the adversary's fix (`68ccccc2`) changed the text after the first rerun had passed, so the same six runs were repeated under the same rule. The second result decides, not the first.
6. user-decided — an unverifiable finding may stand as an assumption when the plan marks it and says how it will be checked (2027-01-02). `evidence/unconfirmed-note-second-protocol.md` checks that text; the six runs are not repeated.
7. Opening a note does not ensure that each useful finding reaches the plan: all six g4 plans omit the split merge command. The CHANGELOG states this limit.
