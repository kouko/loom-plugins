# Replace the detailed fix rules with industry principles — acceptance test evidence

Tried on 2026-12-23, in a clean copy of the project at 0ff6cbed5 (full: 0ff6cbed595f9ee52849fb87296228229acf5a31), base f23dca675742fc900958d783ec039cda9e59f694.

Setup: `git clone` of the change worktree into a new directory; HEAD matched and the tree was clean. Tests ran with `uv run --isolated --with-requirements requirements-package-tests.lock python3 -m pytest`. `tests/`, which includes the plugin install-layout tests, passed there. The real agy was never started.

## 1. 有一份比較紀錄：新的 agent 對同樣的真實案例，分別使用現有規則、只寫原則名稱、寫入原則條文，結果各是什麼，包括失敗的案例。寫入的版本至少和現有規則一樣好；否則不改 loom-code，直接向使用者報告。
- How I tried it: read `trial-record.md` and `trial-record-3.md`; recomputed the means from the per-run scores; compared the run, rubric and score files left in the session scratchpad with the record; diffed the tested text against the shipped standard. No trial was rerun.
- What came back:
  - All 30 answers, 3 rubrics and 4 score files are in the record verbatim. File times put each rubric before its runs.
  - Trial 1: 2.00 / 2.00 / 2.00 (current / names / clauses), so it did not discriminate. Trial 2: 8.00 / 6.67 / 7.00, clauses fail the condition. Trial 3: current 7.50, revised clauses 9.50. The recomputed means match.
  - The recorded weak-point figures also recompute: case B 7.00 against 6.33; with the diff cap, 5.00 against 6.33, and 7.50 against 7.17 over both cases.
  - Not in the record: applying every stricter reading the scorers listed to both groups gives revised clauses A (9+9+8)/3 = 8.67, B (4+4+4)/3 = 4.00, mean 6.33; current rules A (8+8+7)/3 = 7.67, B (5+7+7)/3 = 6.33, mean 7.00. The order reverses.
  - Names only was not run in trial 3. Case A was reused after the clauses were changed to answer it; the record says so.
  - The shipped standard differs from the tested text in one heading only: ", with this project's limits".

## 2. 和修改前相比，說明、程式和測試的合計行數減少，loom-code 的說明字數也減少。
- How I tried it: own counting script over every file at both commits (newline count, whitespace-separated words).
- What came back:

| Part | Lines | Words |
|---|---|---|
| Guidance: loom-code skills and agents, without READMEs | 6761 -> 6752 (-9) | 56252 -> 56137 (-115) |
| Scripts and hooks: loom-code | 18350 -> 18350 (0) | +10 |
| Tests: loom-code | 46974 -> 46912 (-62) | -315 |
| Tests: elsewhere | 38357 -> 38356 (-1) | +2 |
| Total of the above | -72 | |
| loom-code READMEs and other .md | 0 | +2 |
| CI workflow | +2 | +12 |
| Changelog, apart | +8 | +313 |
| docs/loom, apart | +2324 | +27554 |

## 3. 這個範圍內原有的每一條規則，都能指出由哪裡承接，或為什麼刪除。
- How I tried it: read the base text of baseline §3-§4, `fix.md`, `fixes.md`, `graduation.md`, `convergence.md`, `tests-standard.md` and `implementer.md`, plus the diff of every changed guidance file, against `rule-map.md` and the text at HEAD.
- What came back: no rule without a carrier or a stated reason. Searching tracked files outside docs/loom for "four-phase", "debugging phases", "wrong-direction" and "return to Phase" found only the changelog.
- Small gaps in the map:
  - Baseline §3's "say which known pattern it rests on or why none apply" is not mentioned. The trigger "after two falsified hypotheses, search in English and Japanese" became the general "Get a fresh view".
  - The map calls `integration.md` unchanged; "writes and commits" became "commits".
  - The Tests table omits the 28 net lines added to `test_adversary_protocol.py`.
- Deleted tests: in the clone, changing "This is reached in two cases and no others" to "many cases" made `tests/test_skill_capability_boundaries.py::test_station_rule_in_its_owner[graduation]` fail, as the map claims.

## 4. 資料保護、使用者的同意、最多三輪審查、沒通過就不能往下走，都和修改前相同。
- How I tried it: diffed base against HEAD; then weakened one sentence at a time in the clone and ran a selection of 511 related tests.
- What came back:
  - No change in `loom-code/contract`, hooks, the ship and external-review skills, `external_review.py`, `recovery.md`, `absence-recovery.md`, `refusal.md`, `acceptance.md` or closing-review's `SKILL.md`. The set of gate names is identical.
  - The two script files differ only in help, docstring and message text. `probes.py` is unchanged.
  - `convergence.md` still has three digests, Round 3 terminal and "never dispatch Round 4". One clause was added: also ask the user when `fixing` requires it. `fix.md` adds that a decision not to fix waives nothing Build §3 requires.

| Sentence weakened in the clone | Tests |
|---|---|
| none | 511 passed |
| hand-off before checks pass | 1 failed (`test_build_hands_nothing_to_review_before_the_suite_passes`) |
| graduation's two closed cases | 1 failed (`test_station_rule_in_its_owner[graduation]`) |
| "never dispatch Round 4" | 511 passed |
| "at most three distinct" digests | 511 passed |
| `fix.md`: "waives nothing that §3 requires" | 511 passed |
| `fixing`: "Ask the user before ..." removed | 511 passed |

  The base commit's tests were not run against these edits. Each edit was undone; the clone ended clean.

## 5. 一般執行完整測試時，不會啟動真正的 agy；明確要求時才會執行。
- How I tried it: put a stand-in `agy` that logs each call first on PATH.
- What came back:
  - `tests/test_sync_codex_manifests.py`, variable unset: 33 passed, 3 skipped ("set LOOM_AGY_LIVE=1 to run the real agy CLI"), no call logged.
  - Same file, `LOOM_AGY_LIVE=1`: 36 passed, 3 calls logged (`plugin validate` for loom-code, loom-design, loom-workflow).
  - Variable unset, all of `tests/` plus 12 loom-code test files (the agy-related ones and the changed ones): 768 passed, 3 skipped, no call logged.
  - The two loom-workflow shell tests that name agy: 13 and 9 PASS, no call logged.
  - The CI workflow sets `LOOM_AGY_LIVE: "1"`; I read this and did not see CI run.
- Limit: the complete suite was not run with the stand-in; its run had agy hidden.

## 6. 說明寫明：對抗測試找到的問題，先擴充現有測試，沒有測試涵蓋時才永久保留；功能刪除時，只檢查該功能的測試一起刪除。
- How I tried it: read every place at HEAD that says where a successful attack goes.
- What came back: `adversarial.md` (Two parts), `agents/adversary.md` and `graduation.md` extend an existing test first and keep a program only when none covers the behaviour; `adversarial-code.md` defers to `adversarial.md`. `fixing-standard.md`: "A test goes when the behaviour it checks goes"; `adversarial.md`: "A case goes only when the behaviour it checks was removed"; `implementer.md` contract 2 is unchanged.
- Known limit, disclosed in the changelog: `finalize-review` does not notice an extended test left out of its input.

## 7. 3.112.0 留下的三處用字已更正：更新紀錄的已知限制、檢查程式的說明，以及「不執行任何東西」的說法。
- How I tried it: read the diff, printed the live help, ran small files through the checker's own functions, and searched for the old wording.
- What came back:
  - Changelog limit: a file whose only check is `def check_value(): assert False` is classed as a support file; it fails (exit 1) with `-o python_functions=check`, and a plain `python3` run exits 0 with no refusal. This matches the added limit.
  - Help: a helper module, an empty `__init__.py` and a `conftest.py` are not demanded; a real test file is; a script that does more is not exempted. This matches the new help text.
  - "Executes nothing": gone from `reviewer-dispatch.md` and the `--check` output, which now say pytest may list tests, which imports them. The one remaining match, in `pr_floor.py`, is about another command.

## 8. 完整測試通過。
- How I tried it: read the log and the recorded result of the run the station started; I did not run the suite myself.
- What came back: `package-tests: passed`. The record has `"result": "pass"`, `head_sha` 0ff6cbed595f9ee52849fb87296228229acf5a31, content digest cda2f92a2c35f70b021aa5bb393e9d230292492f, ran at 2026-12-22T17:28:52Z (01:28 on 12-23 in Taipei), command `uv run --isolated --with-requirements requirements-package-tests.lock python scripts/run_package_tests.py --loom-family -q`.
- Limit: the log starts with "agy hidden" and gives no test counts.
