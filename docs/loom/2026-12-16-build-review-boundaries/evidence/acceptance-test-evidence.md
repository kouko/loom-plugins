# Build and Closing Review boundaries — acceptance test evidence

Tried on 2026-12-16, in a clean copy of the project at 8d2de09e.

I ran `git worktree add --detach /private/tmp/braccept-8d2de09e 8d2de09e` and checked that `git status --short` returned nothing. From that directory the README discovery command `loom-code/scripts/loom-python --ready reviewer-count --help` printed `Usage: reviewer-count <change-id> [--json]`. This loaded the checked-out plugin's checker with the existing ready runtime. No installed host was changed.

## 1. Build 的對抗測試執行與修正規則、Closing Review 的證據判讀、審查、驗收與重試規則均可獨立定位。交接資料的含義不變時，任一方調整內部程序無須修改另一方。

- How I tried it: I routed a failed probe from Build §3 to references/fix.md, implementation.md and integration.md. I separately routed a Review text probe to probe-evidence.md, independent testing to acceptance.md, review to reviewer-dispatch.md and retries to convergence.md and refusal.md. I exercised edits via `python3 -m pytest -q tests/test_skill_capability_boundaries.py`.
- What came back: 40 passed in 2.63s across the inventory. Each isolated edit resolved the replacement procedure with the other routes unchanged, even with the other station absent.
- Evidence: test_capability_change_add_remove_and_locate and test_station_copies_and_distinct_procedures. Review receives paths and commands. It does not own production recipes.

## 2. 兩個技能分別隔離時都能取得自身必要指示，不依賴其他技能的內部文件、章節或目錄外共用規則檔。可執行檢查能辨識越界引用及須一致的規則副本分歧。

- How I tried it: test_runtime_references_in_isolation from the same run copied each directory and injected missing, sibling, shared, encoded and section references. I also loaded test_station_copies_and_distinct_procedures with runpy.run_path, pointed its ROOT global at temporary copies of Build, Closing Review and Write Plan, ran it clean, then separately appended drift to Build's dispatch profile and changed “a third entry” to “a fourth entry” in Review recovery.
- What came back: the isolated cases passed. Both corruptions raised AssertionError. Captured output was `build/references/dispatch-profile.md rejected` and `closing-review/references/absence-recovery.md rejected`.
- Evidence: tests/test_skill_capability_boundaries.py:159–230. Isolation covers private procedures. The published contract/manifest.yaml owner fields remain public handoff data, and the plugin still supplies agents and executable tools. The test checks those exceptions against the plugin and does not simulate a plugin-free install.

## 3. 修改、新增、移除與定位各有可執行證據。修改單項能力只影響自身與自有測試，新增僅需能力檔及一筆入口指引，移除可選能力及其指引與自有測試後無殘留且其他能力仍可用，專屬規則錯置於入口或其他能力時可被檢出。

- How I tried it: I ran the capability cases above for all four Build and eight Review table routes. I also ran `python3 -m pytest -q loom-code/tests/test_{build*,closing_review*,adversary_routing,review_convergence_contract,reviewer_mechanical_evidence,sync_before_review_text,dispatch_profile_contract}.py tests/test_controlled_role_dogfood.py` in zsh.
- What came back: 134 passed in 145.41s. A narrower rerun excluding adversary_routing passed 93 tests. Counts overlap.
- Evidence: test_capability_change_add_remove_and_locate substituted a rule, added trial.md and one row, deleted the owner and row, checked surviving routes and rejected relocated rules and dangling links. test_removing_a_kind_routed_today_leaves_no_reference exercised recipe deletion including owned tests. Structural deletion trials confer no permission to omit mandatory checks.

## 4. 兩份 SKILL.md 均較基準短。執行者在需要前能取得完整程序，一般情境無須讀取未觸發的修正、恢復或其他主機專屬細節。兩份入口長度及代表情境所需閱讀量均有同口徑的前後比較，未減少之處明列。

- How I tried it: I independently summed `len(subprocess.check_output(["git","show",rev+":loom-code/"+path+".md"],text=True).split())` for the two entries and the file sets in reading.md at 767da12e3 and HEAD. I followed each entry's triggers, counting whole selected guides once per reader, legacy recovery at Review §2, one reviewer and one tester for Review. I could follow ordinary Codex routes without loading fixes, recovery or other host guides.
- What came back: counts below give coordinator / including roles.

| Reading | Base | Tested |
|---|---:|---:|
| Build entry | 1911 | 1056 |
| Review entry | 4058 | 1234 |
| Build normal | 7186 / 16860 | 6805 / 16493 |
| Build recovery | 4975 / 9804 | 3458 / 8301 |
| Review normal | 10562 / 20244 | 9124 / 18806 |
| Review recovery | 10562 / 20244 | 9525 / 19207 |
| Review pytest | 10562 / 20244 | 10121 / 19803 |

- Evidence: all rows matched reading.md. Adversary alone grew from 4829 to 4843. Review recovery and pytest now cost 401 and 997 more than normal respectively, previously zero. This measures selected reading, not host opens, repeated dispatches or model tokens.

## 5. 相同輸入下的一般執行、失敗修正、缺件恢復、重試達限與拒絕情境保留原有執行、交接及停止條件。必做檢查、略過授權、審查獨立性與證據要求不退步。完整測試、對抗檢查、獨立審查與驗收結果均可核對，未驗證項目明列。

- How I tried it: I walked the same inputs against `git show 767da12e3:loom-code/skills/{station}/SKILL.md` (substituting each station) and the current entries and selected procedures. I ran the focused tests in §3 and `loom-code/scripts/loom-python --ready --script checked_readonly.py reviewer-count 2026-12-16-build-review-boundaries`.
- What came back: `"status": "passed"`, `"reviewer_floor": 2`. The contract walkthrough yielded these matching decisions.

| Input | Both revisions |
|---|---|
| All checks pass | Hand off in the same turn, sync before review, commit required acceptance before distinct reviewers. |
| Failed product check | Block review, find the defect class, fix in Build and rerun the suite and existing programs. No adversary self-fix. |
| Missing report or missing program | Produce the report in Review or return the program to Build. Stop on failed recovery or a third recovery entry. |
| Second execution failure or third revision verdict | Stop with EXECUTION_FAILED or NON_CONVERGENT respectively. No fourth round. |
| Confirmation-only refusal on unchanged content or other refusal | Refresh confirmation without a Build round or return for a fix and fresh verdict within the limit. |

- Evidence: test_failed_required_checks_still_block_review, test_outside_retry_requires_new_authorization_in_both_owner_clauses, test_failed_finalization_keeps_its_existing_routes, test_earlier_verdicts_not_reused and test_dispatch_preserves_antigravity_second_vendor_stop passed. Both entries default to full checks, require plain user instruction for each waiver and record it before dependent checks. The Build handoff still names probes and Review still requires execution evidence.
- Limits: these were procedure walkthroughs and executable contract tests. No live multi-host or external model replay. The station reported a passing Build suite. I did not repeat the full suite (`uv run --isolated --with-requirements requirements-package-tests.lock python scripts/run_package_tests.py --loom-family -q`). Finalization checks the suite and runs probes before acceptance, blocking on failure. The adversarial boundary test above was exercised directly. Independent reviewer verdicts and finalization follow this report and were unavailable here.
