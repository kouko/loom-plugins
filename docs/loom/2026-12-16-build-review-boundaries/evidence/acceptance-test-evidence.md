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

## Re-run on 2026-12-16, at 4074378b

I checked `git diff 1f2f0187..4074378b` and re-tested all five rows. The changed default Build path affects ordinary fixes and reading costs. The independent patterns cover all twelve procedure routes. I used `git worktree add --detach /private/tmp/braccept-4074378b 4074378b`, verified empty `git status --short`, and repeated README discovery and the checked reviewer-count command above. They returned the usage line and a passing floor of two.

1. **Re-tested** — Followed Build's integration, fix and implementation routes and Review's probe evidence, acceptance, dispatch, convergence and refusal routes as in §1. Repeated the isolation and capability tests in §1. All 52 tests passed, including the twelve new ownership cases. Independent substitutions preserved the other procedures. The public handoff continues to carry paths, commands and outcomes.
2. **Re-tested** — Both isolated entries resolved their guides and rejected the injected private references. Repeated both independent drift injections in §2 on fresh copies. Both raised AssertionError after pristine controls passed. The same public contract and host infrastructure assumptions apply.
3. **Re-tested** — The change, addition, deletion and relocation cases in §3 passed. In two separate temporary copies I first ran `python3 -m pytest -q 'tests/test_skill_capability_boundaries.py::test_station_rule_in_its_owner[graduation]'` unmodified. Then I moved “Probe programs committed for earlier changes stay where they are.” from references/graduation.md to the Review SKILL.md or references/fixes.md **before** launching a new pytest process. Both controls returned 0 with one pass. Both relocations returned 1 with `missing owner rule` at tests/test_skill_capability_boundaries.py:177. The independent fixtures sample one obligation per route. They do not prove coverage of arbitrary rewordings or every rule.
4. **Re-tested** — Recomputed the §4 sets with git show and whitespace splitting at 767da12e3 and 4074378b. Ordinary paths omit inactive fixes, recovery and other hosts. The nine-word editing restriction moved from recovery to the Build entry. Recovery reads both and stays unchanged.

| Reading | Base | Re-tested |
|---|---:|---:|
| Build entry | 1911 | 1065 |
| Review entry | 4058 | 1234 |
| Build normal | 7186 / 16860 | 6814 / 16502 |
| Build recovery | 4975 / 9804 | 3458 / 8301 |
| Review normal | 10562 / 20244 | 9124 / 18806 |
| Review recovery | 10562 / 20244 | 9525 / 19207 |
| Review pytest | 10562 / 20244 | 10121 / 19803 |

Adversary reading remains 4829 → 4843. Review recovery and pytest retain the 401 and 997 word surcharges relative to normal. The single-reviewer comparison and its limitations remain unchanged.

5. **Re-tested** — Replayed all five §5 inputs at the procedure level. Passing work proceeds to independent review after required checks and acceptance. Product failures block handoff and trigger a scoped fix and reruns. Missing items still follow their owner with a two-entry limit. Execution failure and revision limits still stop at two attempts and three rounds respectively. Confirmation-only refusal on unchanged content requests fresh confirmation. Other refusals require a fix and new review within the limit. Each user-authorized skip waives its own check only. I rechecked reviewer separation, program path and command requirements and the ban on reusing earlier verdicts after changes.
   - For ordinary fixes I joined only Build's entry, fix, implementation, integration and dispatch profile (the base used its inline entry). After whitespace normalization I searched for the full sentence barring implementers and the orchestrator from editing adversarial programs. Results at 767da12e3 / 8d2de09e / 4074378b were **present / absent / present**. This corrects a gap in the first walkthrough. Scope search and program rerun were present in all three. The updated test_no_other_role_edits_adversarial_program also checks placement before assignment.
   - I repeated the §3 focused command including dispatch_profile_contract. 134 passed in 144.19s. During the first acceptance run I removed the temporary directory while a redundant subset was still running, causing FileNotFoundError in that duplicate only. The station reports a later 134-test pass. The fresh run here includes that entire subset.
   - The station reports the full suite and adversarial check passed on the fixed revision. I did not repeat the full suite or run external models. The independent review and finalization of this revision follow this report. The §5 limits still apply.

## Re-run on 2026-12-16, at bbc0a6c7

I inspected `git diff e57ef8e84..bbc0a6c7`. Only the previous attestation and tests/test_controlled_role_dogfood.py changed. In `git worktree add --detach /private/tmp/braccept-bbc0a6c7 bbc0a6c7` the initial status was clean. README discovery returned the reviewer-count usage line and the checked read-only call from §5 passed with a floor of two.

1. carried over — Neither station's procedures nor the public handoff changed.
2. carried over — Isolated links, guide copies and their checks were untouched.
3. carried over — Capability routing, sampled ownership fixtures and mutation checks were unchanged.
4. carried over — Both entries, selected reading sets and role contracts were unchanged.
5. re-tested — I walked the same five cases in §5. The normal handoff still requires passing checks, independent acceptance before review and distinct reviewers. Product failures stop handoff and require Build fixes and reruns without editing the adversarial program. Missing items still return to their producer with two entries allowed. A second execution failure or third revision verdict stops work. Confirmation-only refusal permits new confirmation on unchanged content, other refusals require a fix and fresh review within the cap. User instructions waive only named checks. I rechecked program paths and commands and the requirement for executed evidence.

Focused runs in zsh, with overlapping coverage:

- `python3 -m pytest -q tests/test_controlled_role_dogfood.py loom-code/tests/test_check_mechanisms.py loom-code/tests/*census*.py` — 99 passed in 23.96s.
- `python3 -m pytest -q -n 4 --dist loadfile tests/test_controlled_role_dogfood.py tests/test_sync_codex_manifests.py loom-code/tests/test_check_mechanisms.py loom-code/tests/*census*.py loom-code/tests/test_{build*,closing_review*,review_convergence_contract,reviewer_mechanical_evidence,sync_before_review_text,dispatch_profile_contract}.py` — 207 passed in 17.67s.
- `python3 -m pytest -n 2 --dist loadfile -v tests/test_controlled_role_dogfood.py loom-code/tests/test_adversarial_census_gaming.py::test_census_roots_flag_given_is_accepted` — 22 passed in 15.10s. Worker gw0 passed missing-anchor and missing-stop while gw1 handled the repository census. The fixture asserts its checkout is outside the repository. Both intact controls must record their own Git HEAD before damage. Each damaged case must exit 2 before the fake host starts.

These runs exercise actual parallel workers with a simulated role host. They cannot guarantee every scheduling interleaving or live host behavior. The station reported the full suite and probe passing. I did not rerun the full suite. The prior attestation predates this test change. Fresh independent review and finalization remain pending at report time.
