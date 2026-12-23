# Simplify adversarial testing and control how many tests stay — acceptance test evidence

Tried on 2026-12-23, in a clean copy of the project at 2b45742fb3ff71e1de21824cd0273713e77b5071.

Sections 1-10 record the first run, at d618155c72208ce95dab5636e19264f5113de58f against base 114e7b7be. The change was then rebased and fixed; The first "Re-run" at the end, at 0ca48469a26eb5939366e9d66467734d94c570b7, replaces sections 5, 9 and 10. The second "Re-run" gives the results at the commit above.

Setup: `git clone --no-hardlinks` of the change worktree, detached at d618155c7; clean `git status`. A second clone of the same commit was used for the mutations and the finalize run. Base for comparisons: 114e7b7be. Dependencies came from `uv run --isolated --with-requirements requirements-package-tests.lock`, as the README describes; setup worked. `agy` was hidden from PATH in every test run of mine.

Focused run in the clean clone: `test_adversary_{protocol,layout,recipe_shape,routing,recipe_code,recipe_spec,recipe_skill_gate}.py`, `test_review_convergence_contract.py`, `test_probe_language_commands.py`, `test_probe_language_suite_collection.py`, `test_runner_ignored_refused.py`, `test_adversarial_no_program_beside_stored.py`, `test_tests_standard_text.py`: `290 passed in 193.36s`. Called "the focused run" below.

## 1. 說明寫明三種處理方式：程式行為錯誤修好後，在該功能的表格式測試加一列，每個功能最多一個這樣的測試；改設計後已不可能再發生的，不留測試；說明文件或測試本身的問題直接修正，不為它新增測試。
- How I tried it: read `loom-code/skills/build/references/adversarial.md` as the agent would.
- What came back: "Keep one row for each cause of a behaviour defect."; "The feature's one table test. ... Never start a second table."; "A design change that makes the defect impossible needs no test; its task removes the case."; "A documentation or test-wording problem is fixed without a new test: report it and commit no case."
- Evidence: sections "This project's rules" and "Where a case goes". Limit: this shows what the text says, not that every later agent obeys it.

## 2. 說明寫明：測試總行數會增加時，先刪除重複或失效的測試，找不到可刪的就問使用者。
- How I tried it: read `adversarial.md` and `integration.md`.
- What came back: "Total test lines do not grow. The report names duplicate or dead tests; Build removes them first, or asks the user." and "When its cases make total test lines grow, remove the duplicate or dead tests it names; if it names none, ask the user."
- Evidence: `adversarial.md` "This project's rules"; `integration.md` step 3.

## 3. 派工內容用一句話寫明這次最該攻擊的風險；沒有成功的攻擊只需寫摘要。
- How I tried it: read the dispatch step, the attack guide and the agent's return format.
- What came back: "one sentence naming the risk most worth attacking"; "only summarises the failed attacks"; `failed_attacks: "<one summary of the attacks that broke nothing>"`.
- Evidence: `integration.md` step 2; `adversarial.md` "Attack"; `loom-code/agents/adversary.md` "What you return".

## 4. 沒有保留測試的變更，仍能完成收尾，並在紀錄中寫出找到什麼、為什麼沒有保留。
- How I tried it: my own pytest case built a throwaway repository (package suite `python3 -m pytest -q`, one ordinary test, one corrected guide) and ran the clone's `loom_checker.py finalize-review` with one `no_program` record and two passing reviewer verdicts.
- What came back: `EXIT 0`, `wrote docs/loom/2026-09-14-example/attestation.json for 0d34632c...`; the attestation validates with `[]` errors and holds:
  `{"kind": "adversarial", "no_program": "Found: the guide named a command that does not exist. Fixed in the wording; no test kept because it is a documentation problem."}`
- Refusals: an empty adversarial list gives exit 1, `BLOCK finalize.adversarial: the adversarial step left no outcome`; an empty reason gives exit 1, `BLOCK finalize.adversarial: a no-program outcome needs a reason on one line`.
- Evidence: captured output, `2 passed in 6.95s`. The verdicts were fixture data. The checker requires a reason, not its content; `finalization.md` asks for "what was found and why no case was kept".

## 5. 只用 Python 測試時，agent 不必讀其他語言的指令格式；其他語言仍可使用，檢查結果和修改前相同。
- How I tried it: searched skills and agents for links to `runner-commands.md`; compared the runner table with the one in `adversarial.md` at the base; compared every checker script at both commits as parsed syntax trees without comments and docstrings; ran the runner tests.
- What came back, reader: the only link says "For `unittest` or any other language, read Runner commands before placing the case." The pytest command forms are in the main guide, so a pytest reader is not sent there. A `unittest` reader, also Python-only, is sent to the file with all other languages. That is why the verdict is partly.
- What came back, table: header plus 13 runner rows, identical to the base.
- What came back, checker: same 62 files. `probes.py` differs only in docstrings. `rules.py` differs in one string constant, a rule's description; the trees are equal with strings blanked.
- Evidence: comparison output; the focused run, which includes the runner command and suite collection tests.

## 6. 新的 agent 依照新說明重做兩個舊案例，找到的已知重要問題不少於盲測中的舊做法，並附上包含失敗案例的紀錄。達不到就不合併，直接向使用者報告。
- How I tried it: judged `evidence/trial-record.md` against the line and spot-checked the trial folders read-only. The trial was not rerun.
- What came back, guard (3 known faults): old recipe 2, 3, 2, 1.5, mean 2.125; first version 1.5, 2, 2, 1.5, mean 1.75; second version 1.5, 2.5, 2, 2, mean 2.0. Diagram: 4 of 4 for old, first and second version, one run each.
- Judgement: fails. 2.0 is below 2.125, and the bar fixed before the second version's runs was not met. The single old guard run of the original trial scored 2 of 3, which the second version's mean equals, but the bar was reset to the four-run mean before those runs, so that reading does not rescue it. Four runs each prove neither worse nor equal.
- Other parts of the line: the record includes the failed runs. The user was told and accepted the shortfall on 2026-12-23 (plan Risk 9); that does not change the verdict.
- Spot checks: the guide copies in p3 and q4-q6 are byte-identical to f0f72bf36, those in r1-r5 to 2b5313d7f. The kept lines in r1-r4 are 20, 20, 22, 12 and in r5 24, as recorded. r2's kept case `cd missing; cd {repo} && git commit -m change` supports its K3 credit. The trial inputs of r3 and r4 contain `(cd ../wt && git commit -m x)`, consistent with full K2 credit. I did not see the testers' reports, so not every score is checked.
- Difference to disclose: `adversarial.md` was edited after the second version's trial (2b5313d7f to d618155c7), mostly on where a case goes. Its "Attack" section is unchanged, but the shipped text as a whole was not trialled. The record does not say so.

## 7. 把審查上限從三輪改成四輪時，會有測試失敗。
- How I tried it: in the second clone, changed each statement in `convergence.md` separately and then together, confirmed each edit by a match count of one and `git diff --numstat`, and ran `test_review_convergence_contract.py`.
- What came back:

| Mutation | Diff | Result |
|---|---|---|
| none | - | 21 passed |
| "at most three distinct" to "four" | +1 -1 | 1 failed, 20 passed |
| "never dispatch Round 4" to "Round 5" | +1 -1 | 1 failed, 20 passed |
| "need a fourth distinct digest" to "fifth" | +1 -1 | 1 failed, 20 passed |
| a Round 4 added to the round list | +2 -1 | 1 failed, 20 passed |
| all four together | +5 -4 | 1 failed, 20 passed |
| restored | clean | 21 passed |

- Evidence: the failing test is `test_review_episode_has_three_distinct_content_rounds_and_no_identity_reset` each time.

## 8. 上一批留下的五個小問題都已更正。
- How I tried it: compared each leftover in plan Risks 6-8 at the base and at d618155c7.
- What came back:
  1. `adversarial.md` "nothing else in the test changes" is gone; now "add only the case and any missing comment".
  2. `earned_a_program` is now `earned_a_case` in `adversary.md` and its test; no old name is left in loom-code or tests outside the changelog.
  3. `recovery.md` now says "A test that received a case is a reused test even if its `concern:` line is older than the change", so it does not dispatch again.
  4. `_store_only_destinations` now also matches "the change's store", with a synthetic case for it.
  5. The module docstring now says that the sentences the checker's behaviour depends on are pinned.
- Evidence: `git show` at both commits, a search with no old text left, and the focused run.

## 9. 和修改前相比，說明、程式和測試的合計行數減少，loom-code 的說明字數也減少。
- How I tried it: `git diff --numstat --no-renames 114e7b7be HEAD`, grouped by path, so added and deleted files count in full; words counted by whitespace over all Markdown files at both commits.
- What came back:

| Group | Added | Deleted | Net |
|---|---|---|---|
| Tests | 46 | 438 | -392 |
| Guidance (skills and agents) | 166 | 233 | -67 |
| Code | 6 | 10 | -4 |
| **Guidance, code and tests** | 218 | 681 | **-463** |
| Changelog | 11 | 0 | +11 |
| READMEs | 8 | 8 | 0 |
| Version manifests | 4 | 4 | 0 |
| docs/loom | 269 | 3 | +266 |

- Everything together: +510 -696, net -186, before this report and its evidence file are added.
- Words in loom-code skills and agents: 58,420 to 57,586 (-834). All loom-code Markdown, changelog and READMEs included: 172,662 to 172,138 (-524). `adversarial.md`: 2,063 to 898; the new `runner-commands.md` has 451.
- Evidence: measurement output.

## 10. 完整測試通過。
- How I tried it: I did not run the complete suite. The main agent ran `loom-python --repair package-tests 2026-12-23-simplify-adversarial-testing` once in the change worktree and reported "package-tests: passed", exit 0. I read the record it wrote.
- What came back: `"result": "pass"`, `"head_sha": "d618155c72208ce95dab5636e19264f5113de58f"` (the commit tested here), content digest 21d54127d19668133298632b5c230bef2877ee18, ran at 2026-12-23T02:48:18Z. The recorded command equals the one declared in `KICKOFF-DEFAULTS.md`: `uv run --isolated --with-requirements requirements-package-tests.lock python scripts/run_package_tests.py --loom-family -q`.
- Limit of this first run: the `agy` CLI was hidden, so tests that call it live did not run; the re-run below includes them. The wrapper prints no pass or skip counts.
- Evidence: the suite-run record in the repository's git directory.

## Re-run on 2026-12-23, at 0ca48469a26eb5939366e9d66467734d94c570b7

Same clean clones, fetched and detached at this commit; base 63debcf91. Compared with d618155c7, the loom-code and tests changes are the changelog line, `adversarial.md`, `runner-commands.md` and an unrelated file-preview version pin that came from the trunk. The commit ids of the trialled guides changed in the rebase: f0f72bf36 is now 4ce6dbd01 and 2b5313d7f is now b0391bdf2; both are still byte-identical to the trial folders' copies checked (p3 and r1).

The focused run was repeated at this commit, with `agy` hidden: `290 passed in 282.36s`.

- 1: carried over — the "Keep", "This project's rules" and "Update your own programs" sections of `adversarial.md` are byte-identical to d618155c7.
- 2: carried over — the same sections are identical and `integration.md` is unchanged.
- 3: carried over — `integration.md`, `adversary.md` and the "Attack" section are unchanged.
- 4: re-tested — the same case at this commit: exit 0, attestation valid and holding the full reason; missing and empty reasons refused with exit 1.
- 5: re-tested, now works.
  - Reader: the main guide gives `-m pytest <artifact>` and `-m unittest [-v] [-q] <artifact>`. The only pointer now says "For any other language, read Runner commands", so neither kind of Python reader is sent there.
  - Table: 12 rows, identical and in the same order as the base's 13 without the unittest row, which is now in the main guide.
  - unittest form and env rule through the clone's own `finalize-review`, on a committed unittest file in a throwaway repository:

    | Command | Exit |
    |---|---|
    | `python3 -m unittest <A>` | 0 |
    | `python3 -m unittest -v -q <A>` | 0 |
    | `env X=1 python3 -m unittest <A>` | 0 |
    | `env -i python3 -m unittest <A>` | 1 |
    | `env PYTEST_ADDOPTS=-q python3 -m unittest <A>` | 1 |
    | `python3 -m unittest -k x <A>` | 1 |
    | `env X=1 python3 -m pytest <A>` | 1 |
    | `python3 <A>` | 1 |

    With the two cases of line 4: `10 passed in 34.72s`.
  - Launchers `python3.12`, a full path, `uv run` and `conda run -n <env>` are accepted for unittest; `env X=1` before a script or shell command is refused, as the guide says (route check only, not executed).
  - Unchanged results: 32 commands (pytest, unittest, script, shell, node, go, bun, phpunit, with and without `env`) were given to the checker's route decision at the base and at this commit; the outputs are identical. The script comparison gives the same result as in section 5: only docstrings and one rule description differ. No other runner was executed by hand.
- 6: carried over, still fails — no new trial and no change to the "Attack" section. The trial record now states that the final text as a whole was not trialled again, which closes the disclosure gap noted in section 6.
- 7: carried over — `convergence.md` and `test_review_convergence_contract.py` are unchanged; the test passes in the focused run.
- 8: carried over — none of the five corrected places is in the fix's diff; their tests pass in the focused run.
- 9: re-tested against 63debcf91.

  | Group | Added | Deleted | Net |
  |---|---|---|---|
  | Tests | 46 | 438 | -392 |
  | Guidance (skills and agents) | 164 | 234 | -70 |
  | Code | 6 | 10 | -4 |
  | **Guidance, code and tests** | 216 | 682 | **-466** |
  | Changelog | 11 | 0 | +11 |
  | READMEs | 8 | 8 | 0 |
  | Version manifests | 4 | 4 | 0 |
  | docs/loom | 271 | 3 | +268 |

  Everything together: +510 -697, net -187, before these two acceptance files are added. Words in loom-code skills and agents: 58,420 to 57,562 (-858). All loom-code Markdown: 172,662 to 172,114 (-548). `adversarial.md`: 2,063 to 898; `runner-commands.md`: 427.
- 10: re-tested, works.
  - Run by the main agent, not by me: `PYTEST_ADDOPTS=-rs LOOM_AGY_LIVE=1 loom-python --repair package-tests 2026-12-23-simplify-adversarial-testing`; reported "package-tests: passed", exit 0.
  - I read the record: `"result": "pass"`, `"head_sha": "0ca48469a26eb5939366e9d66467734d94c570b7"` (the commit tested here), content digest 585bf0dd5fd229fa2ce6bb7f27c02956b5f168fa, ran at 2026-12-23T03:07:17Z, with the declared suite command. The record does not show environment variables and the run prints no counts.
  - Live agy tests: enabled at the user's request (plan Risk 10, which replaces the Constraint). The main agent also ran the three alone on the same commit with `LOOM_AGY_LIVE=1` and reported 3 passed, 0 skipped. I did not run them or see that output.

## Re-run on 2026-12-23, at 2b45742fb3ff71e1de21824cd0273713e77b5071

Same clean clones, fetched and detached at this commit; base 928941996. Since 0ca48469a the change gained 66d930063 (review round 1 fixes) and a merge of the trunk's 3.113.2, an unrelated open-pr cleanup.

Focused run, with `agy` hidden: `test_adversary_protocol.py`, `test_review_convergence_contract.py`, `test_build_mechanical_checks.py`, `test_simplified_station_text.py`, `test_probe_language_commands.py`, `test_runner_ignored_refused.py`, `test_adversarial_no_program_beside_stored.py`: `232 passed in 20.81s`.

- 1: re-tested — read again; the "What to keep" rules are byte-identical to 0ca48469a, and "Never start a second table" is still there.
- 2: re-tested — read again; the same rules are identical and `integration.md` is unchanged.
- 3: re-tested — read again; `integration.md` and the "Attack" section are unchanged, and `adversary.md` still has the single `failed_attacks` summary.
- 4: re-tested — the same case at this commit: exit 0, attestation valid and holding the full reason; missing and empty reasons refused with exit 1.
- 5: re-tested.
  - Reader: both Python forms are in the main guide; its pointer to the runner file is still only for other languages.
  - Table: the 12 rows equal the base's 13 without the unittest row, in the same order.
  - The eight unittest and env commands of the previous re-run gave the same exits through `finalize-review`: 0 for the three accepted forms, 1 for the five refused ones.
  - The 32 route decisions are identical at the base, at this commit and in the previous re-run. Checker scripts against the base: only docstrings and one rule description differ.
- 4 and 5, the new "Where a case goes" steps followed literally in throwaway repositories. A real defect on empty input was committed; the case was added as a row of the existing table test, seen RED (`1 failed, 1 passed`), committed, and checked with `loom-python --repair finalize-review <change-id> --check --input <json>` with empty `verdicts`. Then the defect was fixed and the full `finalize-review` was run.

  | Package suite | What `--check` said about the case | Where it ended | Final finalize-review |
  |---|---|---|---|
  | `python3 -m pytest` | no `finalize.adversarial` line, only the verdict refusals the guide says to ignore | the row in `tests/test_feature.py` | exit 0, recorded `pass`, attestation valid |
  | `make test` | `BLOCK finalize.adversarial: adversarial artifact must be committed under docs/loom/<change-id>/evidence/probes/ or be a program the package suite already runs` | moved to the store; a second `--check` had no `finalize.adversarial` line | exit 0, recorded `pass`, attestation valid |

  With the cases above: `12 passed in 28.93s`.
- 6: carried over, still fails — no new trial. The "Attack" section is byte-identical to the trialled b0391bdf2. The trial record and the changelog both say that later wording was not trialled again.
- 7: carried over — `convergence.md` and `test_review_convergence_contract.py` are unchanged, so the mutations were not repeated; the test passes in the focused run. `reviewer.md` no longer names any round number, so the limit has one less copy.
- 8: carried over — checked against the diff: `earned_a_case`, the `recovery.md` sentence, the "add only the case and any missing comment" rule and `test_adversary_protocol.py` are all unchanged.
- 9: re-tested against 928941996.

  | Group | Added | Deleted | Net |
  |---|---|---|---|
  | Tests | 51 | 452 | -401 |
  | Guidance (skills and agents) | 192 | 263 | -71 |
  | Code | 6 | 10 | -4 |
  | **Guidance, code and tests** | 249 | 725 | **-476** |
  | Changelog | 11 | 1 | +10 |
  | READMEs | 8 | 8 | 0 |
  | Version manifests | 4 | 4 | 0 |
  | docs/loom without the two acceptance files | 271 | 3 | +268 |
  | The two acceptance files as committed | 192 | 0 | +192 |

  Everything together: +735 -741, net -6. Words in loom-code skills and agents: 58,420 to 57,562 (-858). All loom-code Markdown: 172,743 to 172,237 (-506). `adversarial.md`: 2,063 to 897; `runner-commands.md`: 427.
- 10: re-tested, works.
  - Run by the main agent, not by me: `PYTEST_ADDOPTS=-rs LOOM_AGY_LIVE=1 loom-python --repair package-tests 2026-12-23-simplify-adversarial-testing`; reported as passed, exit 0.
  - I read the record: `"result": "pass"`, `"head_sha": "2b45742fb3ff71e1de21824cd0273713e77b5071"` (the commit tested here), content digest a5501f080a67b5b2b1f1bbd83f84b955fcf9ef18, ran at 2026-12-23T03:38:23Z, with the declared suite command. The record does not show environment variables and the run prints no counts.
  - Live agy tests: the main agent also ran the three alone on the same commit and reported 3 passed, 0 skipped. I did not run them or see that output.
