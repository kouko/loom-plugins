# Simplify adversarial testing and control how many tests stay — plan
intent: 2026-12-23-simplify-adversarial-testing@d71a9db21
charter: 1.1

## Current State Evidence
- Forward: `loom-code/skills/build/references/adversarial.md` "Two parts" gives every successful attack a case; "Probe evidence" holds the 13-row runner table every adversary reads.
- Reverse: `loom-code/agents/adversary.md`, `integration.md`, `recovery.md`, `adversarial-code.md` and closing-review `graduation.md`, `probe-evidence.md` and `lenses.md` repeat or depend on that flow.
- Error: `loom-code/scripts/loom_checker/probes.py` `missing_adversarial_execution` accepts a one-line `no_program` reason only when nothing else is recorded or stored.
- Data: `docs/loom/2026-12-23-simplify-adversarial-testing/research/01-adversarial-testing-evidence.md` holds run counts, runner use, sources and the blind trial.
- Boundary: `loom-code/tests/test_adversary_protocol.py` holds the ceiling to one file; `convergence.md` states three rounds, and no test fails when it says four.

## Task DAG

### Wave 1 — guidance and its tests

**W1-01 Rewrite the attack guide around named norms and three outcomes**  acceptance: 1, 2, 3, 4, 5, 8
- Files: loom-code/skills/build/**/*.md, loom-code/agents/adversary.md, loom-code/skills/closing-review/**/*.md, loom-code/skills/engineering-quality/references/*.md, loom-code/tests/*.py, tests/*.py, docs/loom/evidence/mechanisms.yaml
- Test: A1 positive: three_outcomes; negative: wording_test. A2 positive: total_lines; boundary: ask_user. A3 positive: mission; boundary: summary. A4 positive: no_program; negative: stored_beside. A5 positive: runner_link; negative: checker_unchanged. A8 positive: leftovers; negative: old_text.
- Risk: agent-decided — checker code stays unchanged, so other languages behave the same. A case goes straight to a suite test, so graduation goes. Tests comparing old commits go; behaviour tests stay. The commit explains removed rules. Leftovers: Risks 6-8.

**W1-02 Make a fourth review round fail a test**  acceptance: 7
- Files: loom-code/tests/test_review_convergence_contract.py
- Test: A7 positive: three_rounds; negative: four_rounds.
- Risk: agent-decided — extend an existing test and remove at least as many lines from the same file; prove RED by changing the limit in `convergence.md`, then restore it.

### Wave 2 — trial and release

**W2-01 Repeat the blind trial with the new guide**  after: W1-01  acceptance: 6
- Files: docs/loom/2026-12-23-simplify-adversarial-testing/evidence/trial-record.md
- Test: A6 positive: known_faults; negative: fewer_than_before.
- Risk: agent-decided — bar fixed now: guard at least 2 of 3 and diagram 4 of 4 known important faults. Fresh agents, clean copies, logs audited. Every run is recorded; missing the bar stops the change.

**W2-02 Release 3.114.0**  after: W1-01, W1-02, W2-01  acceptance: 9, 10
- Files: loom-code/**/plugin.json, loom-code/package.json, loom-code/README*.md, loom-code/CHANGELOG.md, README.md, loom-code/tests/test_write_plan_station_text.py
- Test: A9 positive: lines_down; boundary: words_down. A10 positive: complete_suite; boundary: version_sync.
- Risk: agent-decided — minor version, because the guidance agents follow for attack tests changes.

## Simplicity check
- Delete the graduation step: a case goes to the table test, else a new suite test, else the store when the suite cannot collect it — taken
- Delete the four layout tests on frozen commits with their helpers — taken
- Delete `inherited_rules` and the two protocol sentences it needs — taken
- Drop the rule map; list removed rules in the commit message — taken

## Questions asked
① — what — 這是你要的嗎？（重述需求、代價與合併方式，回覆「對，照這個範圍開始做」）

## Risks
1. user-decided — merge without asking again when reviews, acceptance and CI all pass; stop and ask when anything is not met; no outside review (2026-12-23).
2. user-decided — a behaviour fault keeps one row in the feature's table test; deletion by default was rejected because it contradicts Software Engineering at Google ch. 14 (2026-12-23).
3. user-decided — name each norm, its source and the adopted clause in the guide, no URLs, own rules apart (2026-12-23).
4. The trial has two cases and one run each, so it can show a clear loss, not a small one.
5. A documentation fault that returns has no test; the user was told.
6. Leftovers 1-2: `adversarial.md` "nothing else in the test changes" excepts the added case; `adversary.md` `earned_a_program` counts cases, so rename it with every reader.
7. Leftover 3: `recovery.md` must not dispatch the adversary again when a reused test already carried a `concern:` line.
8. Leftovers 4-5: `test_adversary_protocol.py` `_store_only_destinations` misses "the change's store"; its docstring wrongly says no protocol sentence is pinned.
9. user-decided — accept the second guide version although Acceptance 6 is not met: guard mean 2.0 against 2.125, diagram 4 of 4. The runs prove neither worse nor equal; disclose it in the report and the PR (2026-12-23).
10. user-decided — run the live agy tests in the complete suite, replacing the Constraint that tests do not run agy (2026-12-23). They only validate that agy loads the three plugins.
