# Replace the detailed fix rules with industry principles — plan
intent: 2026-12-23-trial-bug-fix-principles@67e201f45
charter: 1.1

## Current State Evidence
- Forward: `loom-code/skills/build/references/fix.md` and `loom-code/skills/closing-review/references/fixes.md` tell the main agent to widen each fix; neither says when to stop patching.
- Reverse: `loom-code/skills/engineering-quality/references/engineering-baseline.md` §3-§4 hold the debugging phases and the special-case signal, read by implementers only.
- Error: `docs/loom/2026-12-23-trial-bug-fix-principles/evidence/trial-record-3.md` "Result": current rules 7.50, revised clauses 9.50 of 10; `trial-record.md` holds the two earlier trials, failure included.
- Data: `tests/test_sync_codex_manifests.py` `test_agy_plugin_validate_accepts_committed_plugin` starts the real agy whenever it is on PATH.
- Boundary: `scripts/controlled_role_dogfood.py` `CONTRACTS` and `loom-code/tests/test_fix_scope_text.py` read `fix.md` by path; `convergence.md` and `graduation.md` carry gates.

## Task DAG

### Wave 1 — guidance, wording and the agy test

**W1-01 One fixing standard read before any fix**  acceptance: 1, 2, 3, 4, 6
- Files: loom-code/skills/engineering-quality/**/*.md, loom-code/skills/build/**/*.md, loom-code/skills/closing-review/**/*.md, loom-code/agents/*.md, loom-code/tests/*.py, tests/*.py, scripts/controlled_role_dogfood.py, docs/loom/2026-12-23-trial-bug-fix-principles/evidence/rule-map.md
- Test: A1 positive: trial_record_3; boundary: trial_record_failures. A2 positive: total_lines; boundary: guidance_words. A3 positive: rule_map; negative: uncarried_rule. A4 positive: gates; negative: weakened_gate. A6 positive: extend_first; negative: orphan_test.
- Risk: agent-decided — the tested text ships unchanged as the `fixing` topic; anything added was not tested. Map every rule before editing. Existing text tests move with their rules or are deleted with a reason.

**W1-02 Correct three statements and make the agy run opt-in**  acceptance: 5, 7
- Files: loom-code/CHANGELOG.md, loom-code/scripts/loom_checker.py, loom-code/scripts/loom_checker/command_handlers/finalize.py, loom-code/skills/closing-review/references/reviewer-dispatch.md, loom-code/tests/*.py, tests/test_sync_codex_manifests.py
- Test: A5 positive: opt_in_runs_agy; negative: default_run_skips_agy. A7 positive: three_statements; negative: old_wording_absent.
- Risk: agent-decided — an environment variable turns the agy run on. Prove both ways with a stand-in agy, never the real one. No new permanent test: the existing one narrows.

### Wave 2 — release

**W2-01 Release 3.113.0**  after: W1-01, W1-02  acceptance: 8
- Files: loom-code/**/plugin.json, loom-code/package.json, loom-code/README*.md, loom-code/CHANGELOG.md, README.md, loom-code/tests/test_write_plan_station_text.py, .github/workflows/loom-code-ci.yml
- Test: A8 positive: version_sync; boundary: complete_suite.
- Risk: agent-decided — minor version, because the guidance agents follow for fixes changes.

## Simplicity check
- Put the principles in baseline §3-§4 instead of a new file — declined: the main agent would load the whole baseline before every fix
- Leave the class-scope search only in the new standard and drop it from `fix.md` — taken
- Add a checker rule that counts repeated fixes — declined: more machinery for a judgement

## Questions asked
① — what — 這是你要的嗎？（重述試做範圍與採用條件，回覆「對，照這個範圍開始做」）
① — consequence — 檢查、驗收、審查和 CI 都通過後，我直接合併嗎？

## Risks
1. user-decided — merge without asking again when reviews, acceptance and CI all pass; stop and ask when anything is not met; no outside review (2026-12-23).
2. user-decided — after trial 2 failed the condition, two clauses were added and a third trial with an unused case was run (2026-12-23).
3. The trials measured decisions only, three runs per cell; the third trial's margin shrinks if the late-read fix is read as incomplete.
4. A redesign can drop a form that works today, as one trial run did; existing behaviour tests must keep passing through every redesign.
5. Evidence and plan files add lines outside loom-code; Acceptance 2 compares guidance, scripts and tests.
- user-decided (2026-12-23): keep the clauses although the strictest reading of trial 3 reverses the result (7.00 against 6.33). They meet the agreed condition on the recorded scores, are easier to maintain in one place, and can be reverted as a whole.
