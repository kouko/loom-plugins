# Rule map: closing-review and Build

Every clause of the two stations at `cd2e15cd6`, before any edit. Targets are as built by W2-01 (closing-review) and W2-02 (Build).

## Target layout

`closing-review/SKILL.md` keeps section numbers 1, 2, 3 and 5, because tests and `graduation.md` name them.

| Step | Section | Content, in execution order | Read when met |
|---|---|---|---|
| 0 | opening | language, procedure table | - |
| 1 | 1. Establish the content | inputs, re-entry to Ship, the skip rule with its effect per step | - |
| 2 | 2. Compute review depth | profile per dispatch, host map, sync-trunk results, Build check confirmation, missing item | dispatch-profile; antigravity or opencode on that host; absence-recovery |
| 3 | 3. Run acceptance testing before reviewers | decide, dispatch, commit the report | acceptance |
| 4 | 4. Dispatch reviewers within one bounded episode | episode limits, vendor sources, external gate, planned input and `--check` | convergence, reviewer-dispatch; external-dispatch, native-confirmations, probe-evidence; fixes |
| 5 | 5. Finalize | run, commit the attestation, call Ship | finalization, graduation; refusal |
| 6 | Handoff | report, late dismissals | - |

Build keeps its four sections. Section 3 points to `integration.md`: sync, adversary, fix findings and commit, programs, suite, and acceptance testing while the suite runs. Fix and recovery stay separate. Build words, before and after: SKILL 1014/1000, integration 289/304, implementation 192/168, fix 177/173, adversarial 2175/2049, swift-evidence 0/112 (read only for a reused Swift file or a completed Xcode result), README 207/205; the rest unchanged.

Words are `wc -w`. "Ordinary" = Claude Code host, one passing round, acceptance report needed, pytest programs committed, no outside vendor, Xcode result, absence, skip or finding.

| closing-review file | Before | After | Ordinary before | Ordinary after |
|---|---|---|---|---|
| SKILL.md | 1178 | 1177 | yes | yes |
| dispatch-profile.md (unchanged copy) | 871 | 871 | yes | yes |
| convergence.md (gains the round rules of refusal.md; loses the outside retry rule) | 688 | 720 | yes | yes |
| reviewer-dispatch.md (gains `--check`; loses vendor and probe-output rules) | 573 | 282 | yes | yes |
| finalization.md (loses vendor, Xcode and skip rules) | 387 | 272 | yes | yes |
| acceptance.md (gains the suite overlap) | 258 | 337 | yes | yes |
| graduation.md | 169 | 169 | yes | yes |
| probe-evidence.md (gains the probe-output run) | 237 | 301 | yes | no: only when a program is neither `.py` nor `.sh`, or runs `unittest` |
| lenses.md | 1926 | 1926 | yes | no: `reviewer.md` tells the reviewer to read it |
| acceptance-test-report.md | 777 | 777 | yes | no: the tester is handed it |
| external-dispatch.md (gains selection, agy and verdict copying) | 912 | 1213 | no | no |
| native-confirmations.md / refusal.md | 119 / 246 | 140 / 208 | no | no |
| absence-recovery.md, fixes.md (unchanged) | 529 | 529 | no | no |
| antigravity-tools.md, opencode-tools.md (unchanged copies), README.md | 1276 | 1225 | no | no |
| **Ordinary path** / all files | 10146 | 10147 | **7064** | **3828** |

Of the 3236-word ordinary-path drop, 2940 are files the main agent no longer reads and 296 are shorter files it still reads, mostly text moved to files read when met.
One new file, Build's `swift-evidence.md`, holds text moved out of `adversarial.md`. `refusal.md` stays its own route: a frozen capability test routes it by name.

## How to read the rows

531 rows, 30 of them duplicates. A duplicate row names the row that is kept; the clause itself is written there only, unless its target says it is pinned in place. README rows restate station rules for people and stay.
Source is `path:lines` under `loom-code/skills/`. Trigger is `always` or the condition. Target is the file and, for the entry, the section.
W2-01 removed the wording of 16 closing-review clauses, wholly or in part; each is marked `TEXT REMOVED` with the kept row. W2-02 did the same for 6 Build clauses and marks 10 whose wording or order changed as `CHANGED`. The adversary's findings and the acceptance test then removed part of 7 clauses and changed 11, marked `after W2-02`. No clause rests on a script alone. Every other clause is still written at its target.
Carrier `text` means only the prose holds the rule. `script:` names the function to verify in phase 2 before any text is shortened.
Pins were measured: the row's lines were deleted in a throwaway clone and the station text tests were run; the tests that failed are listed. `!` marks a file that is never edited (`concern:` or adversarial). `pin not measured` means none of the 40 measured files noticed the deletion and the 18 files below were not measured for that row.
The measured set is 40 test files that read station text. Seventeen slow recipe add/remove cases in `test_adversary_routing.py` were left out, and checker behaviour tests were not run. A failure can also come from a neighbouring anchor inside the deleted lines.
Not measured for any row except CS-34a, CS-44a and CS-65a: loom-code/tests/test_adversarial_batch2_loop_phrase_pin.py, loom-code/tests/test_agy_tool_mapping.py, loom-code/tests/test_check_doc_citations.py, loom-code/tests/test_contract_charter.py, loom-code/tests/test_land_close_out.py, loom-code/tests/test_probes_charter_charter.py, loom-code/tests/test_probes_language_policy.py, loom-code/tests/test_readme_review_order.py, loom-code/tests/test_sync_before_review_text.py, loom-code/tests/test_write_plan_entry_definition.py, loom-design/tests/interface/test_knowledge_triage.py, loom-design/tests/spec/test_write_spec_contract.py, loom-workflow/tests/scripts/test_no_retired_loom_code_skill_names.py, tests/test_check_plugin_boundaries.py, tests/test_loom_skill_description_catalog.py, tests/test_readme_navigation_adversarial.py, tests/test_readme_navigation.py, tests/test_state_anchor_carrier_inventory.py. So a row that lists pins may have more.

| Pin | Test file |
|---|---|
| T1! | loom-code/tests/engineering-research/test_package.py |
| T2! | loom-code/tests/test_acceptance_test_report_shape.py |
| T3! | loom-code/tests/test_adversarial_ship_memory_timing.py |
| T4 | loom-code/tests/test_adversary_layout.py |
| T5 | loom-code/tests/test_adversary_protocol.py |
| T6 | loom-code/tests/test_adversary_recipe_code.py |
| T7 | loom-code/tests/test_adversary_recipe_shape.py |
| T8 | loom-code/tests/test_adversary_routing.py |
| T9 | loom-code/tests/test_architecture_doc_consumers.py |
| T10 | loom-code/tests/test_build_handoff_continuation.py |
| T11! | loom-code/tests/test_build_mechanical_checks.py |
| T12 | loom-code/tests/test_build_recovery_rules.py |
| T13 | loom-code/tests/test_check_contract_citations.py |
| T14! | loom-code/tests/test_closing_review_recovery_rules.py |
| T15 | loom-code/tests/test_code_design_standard_text.py |
| T16 | loom-code/tests/test_contract_manifest.py |
| T17! | loom-code/tests/test_dispatch_profile_contract.py |
| T18 | loom-code/tests/test_docs_standard_text.py |
| T19! | loom-code/tests/test_engineering_quality_contract.py |
| T20! | loom-code/tests/test_fix_scope_text.py |
| T21! | loom-code/tests/test_graduation_spares_named_repository_test.py |
| T22 | loom-code/tests/test_legacy_contract_removed.py |
| T23 | loom-code/tests/test_loom_runtime_skill_commands.py |
| T24! | loom-code/tests/test_matching_attestation_reentry_hands_to_ship.py |
| T25 | loom-code/tests/test_one_way_door_question_rule.py |
| T26 | loom-code/tests/test_plan_simplicity_text.py |
| T27 | loom-code/tests/test_prose_pin_rule_text.py |
| T28 | loom-code/tests/test_review_convergence_contract.py |
| T29 | loom-code/tests/test_simplified_station_text.py |
| T30 | loom-code/tests/test_sync_before_review_text.py |
| T31! | loom-code/tests/test_test_budget_text.py |
| T32 | loom-code/tests/test_tests_standard_text.py |
| T33! | loom-workflow/tests/independent-advisor/test_independent_advisor_readmes.py |
| T34! | tests/test_controlled_role_dogfood.py |
| T35! | tests/test_skill_capability_boundaries.py |

## closing-review/SKILL.md

| Id | Source | Rule | Trigger | Target | Carrier | Pins |
|---|---|---|---|---|---|---|
| CS-3a | `closing-review/SKILL.md:3-4` | trigger: run after Build completes, or when functional changes invalidate prior review evidence | always | SKILL opening | text | pin not measured |
| CS-10a | `closing-review/SKILL.md:10` | reviewer findings and generated evidence are in English | always | SKILL opening | text | T29 |
| CS-11a | `closing-review/SKILL.md:11-14` | every message to the user, relayed results included, is in the user's conversation language | always | SKILL opening | text | T29 |
| CS-12a | `closing-review/SKILL.md:12-14` | even on a turn with no new user message (background completion, resume after compaction) | always | SKILL opening | text | T29 |
| CS-16a | `closing-review/SKILL.md:16-17` | the station decides readiness of the completed functional content and produces attestation.json | always | SKILL opening | text | pin not measured |
| CS-17a | `closing-review/SKILL.md:17` | agents never edit attestation.json by hand | always | SKILL opening | text | pin not measured |
| CS-19a | `closing-review/SKILL.md:19` | heading `## 1. Establish the content` | always | SKILL 1 | text | T24! |
| CS-21a | `closing-review/SKILL.md:21-23` | engineering-research may be used when a factual contradiction could change a review conclusion | if factual contradiction | SKILL 1 | text | T1! |
| CS-22a | `closing-review/SKILL.md:22-23` | that research replaces no independent verification or missing execution evidence | if research used | SKILL 1 | text | T1! |
| CS-25a | `closing-review/SKILL.md:25-26` | resolve branch base, read confirmed intent and retained plan when present, list the cumulative diff | always | SKILL 1 | text | T24! |
| CS-26a | `closing-review/SKILL.md:26-28` | only publication metadata changed AND matching attestation exists: call ship in the same turn unless a stated stop applies | if publication-only re-entry | SKILL 1 | text | T24! |
| CS-28a | `closing-review/SKILL.md:28-29` | then do not rerun finalize-review | if publication-only re-entry | SKILL 1 | text | pin not measured |
| CS-29a | `closing-review/SKILL.md:29-30` | a progress report naming Ship does not complete this hand-off | if publication-only re-entry | SKILL 1 | text | T24! |
| CS-30a | `closing-review/SKILL.md:30-32` | Ship close-out lacking its required acceptance report: go to section 3 instead, commit the report, rerun finalize-review (old attestation lacks Acceptance status) | if Ship close-out without report | SKILL 1 | text | T24! |
| CS-34a | `closing-review/SKILL.md:34-36` | default is the full flow; skip a step only when the user says so in plain words (any step, or acceptance-test, formerly "blind run") | always | SKILL 1 skip rule | text | T22 T29 |
| CS-36a | `closing-review/SKILL.md:36-37` | a narrow-looking change is no reason to skip; finalization decides | always | SKILL 1 skip rule | script: reviewers.auto_skipped_steps, is_narrow_delta | T22 |
| CS-37a | `closing-review/SKILL.md:37-38` | tell the user in one line which step is skipped | if skip | SKILL 1 skip rule | text | pin not measured |
| CS-38a | `closing-review/SKILL.md:38-40` | append `skipped-by-instruction: <step> <date>` to plan Risks, or intent Constraints when plan is absent or skipped; commit it before dependent checks | if skip | SKILL 1 skip rule | text | pin not measured |
| CS-40a | `closing-review/SKILL.md:40-42` | commit it before reviewers read the final digest; later is harmless only when the skip sends the change to Ship unattested | if skip | SKILL 1 skip rule | text | pin not measured |
| CS-44a | `closing-review/SKILL.md:44` | heading `## 2. Compute review depth` | always | SKILL 2 | text | T30 |
| CS-46a | `closing-review/SKILL.md:46` | use the confirmed intent when spec or plan is skipped | if spec/plan skipped | SKILL 1 skip rule | text | pin not measured |
| CS-46b | `closing-review/SKILL.md:46-48` | give reviewers and testers the retained artifact paths and the omitted steps | always | SKILL 1 skip rule | text | pin not measured |
| CS-47a | `closing-review/SKILL.md:47-49` | apply Acceptance directly when spec omitted; bounded task handoffs when plan omitted | if spec/plan omitted | SKILL 1 skip rule | text | pin not measured |
| CS-49a | `closing-review/SKILL.md:49-51` | a reference to a spec, plan or section applies only when that artifact is retained; intent Constraints replaces plan Risks | if spec/plan omitted | SKILL 1 skip rule | text | pin not measured |
| CS-51a | `closing-review/SKILL.md:51-52` | missing skipped artifacts need no recovery; all retained verification still applies | if skip | SKILL 1 skip rule | text | pin not measured |
| CS-54a | `closing-review/SKILL.md:54-56` | before EVERY host-native dispatch, resolve model and effort by the shared dispatch profile and apply its result | always | SKILL opening | script: dispatch_profile.py | T17! |
| CS-56a | `closing-review/SKILL.md:56-57` | repeat for every reviewer, second-vendor reviewer and acceptance-tester dispatch | always | SKILL opening | text; TEXT REMOVED in W2-01, kept in CS-54a (reviewers and testers are host-native dispatches; second vendor named there) | pin not measured |
| CS-57a | `closing-review/SKILL.md:57-59` | `<loom-code>` is ${CLAUDE_PLUGIN_ROOT} on Claude Code, else two levels above this SKILL.md | always | SKILL opening | text | pin not measured |
| CS-61a | `closing-review/SKILL.md:61-63` | map tool and agent names by the host guide | if Antigravity CLI or OpenCode | SKILL opening | text | pin not measured |
| CS-65a | `closing-review/SKILL.md:65-67` | run sync-trunk from the change worktree before dispatching Round 1 reviewers | if Round 1 | SKILL 2 | text | T30 |
| CS-67a | `closing-review/SKILL.md:67` | `up to date`: continue | if Round 1 | SKILL 2 | text | pin not measured |
| CS-67b | `closing-review/SKILL.md:67-70` | `content changed`: dispatch no reviewer, return to Build for package-tests and existing adversarial programs, then start Round 1 again | if sync changed content | SKILL 2 | text | pin not measured |
| CS-70a | `closing-review/SKILL.md:70-71` | `WARN review.sync`: state the warning in the round report and continue | if sync WARN | SKILL 2 | text | pin not measured |
| CS-71a | `closing-review/SKILL.md:71-72` | `BLOCK review.sync`: dispatch no reviewer and return to Build | if sync BLOCK | SKILL 2 | text | pin not measured |
| CS-72a | `closing-review/SKILL.md:72-73` | any other result, exit 2 included: dispatch no reviewer, report the printed message | if sync other | SKILL 2 | text | pin not measured |
| CS-73a | `closing-review/SKILL.md:73-74` | sync runs before acceptance testing, so testing exercises synced content | if Round 1 | SKILL 2 | text | pin not measured |
| CS-76a | `closing-review/SKILL.md:76-82` | before reviewers in ANY round, confirm on current functional content (report commit aside) that Build reports the complete suite passing and every adversarial program passing, or that step skipped by the user | always | SKILL 2 | text | pin not measured |
| CS-81a | `closing-review/SKILL.md:81-82` | each skip waives only its own check | if skip | SKILL 1 skip rule | text | pin not measured |
| CS-82a | `closing-review/SKILL.md:82-83` | hand-off reports a check failing: return to Build, dispatch no reviewer | if check failing | SKILL 2 | text | pin not measured |
| CS-83a | `closing-review/SKILL.md:83-84` | reviewers read only content whose Build mechanical checks passed | always | SKILL 2 | text | T28 |
| CS-86a | `closing-review/SKILL.md:86` | missing required item: suspend dispatch, follow absence recovery | if item absent | SKILL 2 | text | pin not measured |
| CS-87a | `closing-review/SKILL.md:87` | stop for an unanswered decision, failed recovery or exhausted entry limit | if item absent | absence-recovery | text; duplicate of AB-29a, AB-36a, AB-22a; TEXT REMOVED in W2-01, kept in AB-22a, AB-29a, AB-36a | pin not measured |
| CS-89a | `closing-review/SKILL.md:89` | heading: acceptance testing runs before reviewers | always | SKILL 3 | text | pin not measured |
| CS-91a | `closing-review/SKILL.md:91` | read each applicable procedure in full before its trigger | always | SKILL opening table | text | pin not measured |
| CS-91b | `closing-review/SKILL.md:91-92` | section numbers in procedures refer to this entry | always | SKILL opening table | text | pin not measured |
| CS-92a | `closing-review/SKILL.md:92-93` | resolve profiles for testers and reviewers | always | SKILL opening | text; duplicate of CS-54a; TEXT REMOVED in W2-01, kept in CS-54a | pin not measured |
| CS-95a | `closing-review/SKILL.md:95-97` | table: absence procedure whenever a required program, report or attestation is missing, re-entry included | if item absent | SKILL opening table | text | T14! T35! |
| CS-98a | `closing-review/SKILL.md:98` | table: acceptance procedure before deciding whether to test, skips and re-dispatch included | always | SKILL opening table | text | T35! |
| CS-99a | `closing-review/SKILL.md:99` | table: convergence before the first review and before resuming or retrying any round | always | SKILL opening table | text | T14! T28 T35! |
| CS-100a | `closing-review/SKILL.md:100` | table: dispatch before count, vendor choice or packets in each round, skips included | always | SKILL opening table | text | T28 T35! |
| CS-101a | `closing-review/SKILL.md:101` | table: fixes before any fix for review or acceptance findings | if finding | SKILL opening table | text | T28 T35! |
| CS-102a | `closing-review/SKILL.md:102` | table: graduation when Build hands off committed programs, before finalization | if committed programs | SKILL opening table | text; CHANGED after W2-02: trigger is now that the change has committed programs, named in a hand-off or not | T35! |
| CS-103a | `closing-review/SKILL.md:103` | table: finalization before preparing input or handling a skipped prerequisite | always | SKILL opening table | text | T28 T35! |
| CS-104a | `closing-review/SKILL.md:104` | table: refusal when finalization refuses, before retrying or routing a fix | if refusal | SKILL opening table, own row | text | T28 T35! |
| CS-106a | `closing-review/SKILL.md:106-107` | when testing is needed, finish it and commit its report before dispatching the first reviewers | if testing needed | SKILL 3 | text | pin not measured |
| CS-107a | `closing-review/SKILL.md:107-108` | use the report format for independent testing | if testing needed | acceptance (path handed to tester) | text | pin not measured |
| CS-108a | `closing-review/SKILL.md:108-109` | then apply convergence and dispatch with the review lenses | always | SKILL 4 | text | pin not measured |
| CS-111a | `closing-review/SKILL.md:111-112` | read which results need a reviewer confirmation before preparing packets | if text probes | SKILL 4 | text | pin not measured |
| CS-114a | `closing-review/SKILL.md:114-116` | read the complete native procedure in full before assembling packets or finalization input | if handoff includes a completed Xcode result | SKILL 4 | text | pin not measured |
| CS-116a | `closing-review/SKILL.md:116-118` | known negative, incomplete or unsupported native results cannot fall back to text confirmation | if Xcode result | native-confirmations | script: xcresult.native_result_failure; duplicate of NC-11a; TEXT REMOVED in W2-01, kept in NC-11a | pin not measured |
| CS-118a | `closing-review/SKILL.md:118` | without a native result, do not load that procedure | if no Xcode result | SKILL 4 | text | pin not measured |
| CS-120a | `closing-review/SKILL.md:120-127` | gate marker review.external-dispatch: the external conditions form one registered gate in SKILL.md | if outside reviewer selected | SKILL 4 | text | T14! T16 T17! T33! |
| CS-121a | `closing-review/SKILL.md:121-122` | read the complete external procedure in full before any discovery, probe, dispatch or result validation | if outside reviewer selected | SKILL 4 | text | T14! T33! |
| CS-122a | `closing-review/SKILL.md:122-123` | with no selection, do not load it or start external execution | if no selection | SKILL 4 | text | pin not measured |
| CS-123a | `closing-review/SKILL.md:123-125` | selection never replaces explicit authorization, independent incumbent review or accepted raw-result validation | if outside reviewer selected | SKILL 4 | text | pin not measured |
| CS-125a | `closing-review/SKILL.md:125` | execution success alone supplies no verdict | if outside reviewer selected | SKILL 4 | text | pin not measured |
| CS-125b | `closing-review/SKILL.md:125-126` | fresh authorization for every repeat outside execution; never silently retry | if outside retry | SKILL 4 | text | pin not measured |
| CS-129a | `closing-review/SKILL.md:129` | heading: converge within ONE bounded episode | always | SKILL 4 | text; duplicate of CV-1a | pin not measured |
| CS-131a | `closing-review/SKILL.md:131` | apply the episode limits before dispatch | always | SKILL 4 | text | pin not measured |
| CS-131b | `closing-review/SKILL.md:131-132` | stop at NON_CONVERGENT or EXECUTION_FAILED | if episode ended | SKILL 4 | text | pin not measured |
| CS-132a | `closing-review/SKILL.md:132-133` | return fixes to Build and repeat sections 2-4 on the fixed content within the same limits | if finding | SKILL 4 | text | pin not measured |
| CS-135a | `closing-review/SKILL.md:135` | heading `## 5. Finalize` | always | SKILL 5 | text | pin not measured |
| CS-137a | `closing-review/SKILL.md:137` | closing review dispatches no adversary and creates no adversarial program | always | SKILL 5 | text | pin not measured |
| CS-137b | `closing-review/SKILL.md:137-139` | pass each program's path and command from Build's hand-off to finalize-review, which executes it; record no claimed result | always | SKILL 5 | script (every program supplied): finalize._input_problems | pin not measured |
| CS-139a | `closing-review/SKILL.md:139-141` | `adversarial` skipped by the user: omit the `adversarial` input | if skip | SKILL 1 skip rule | script: probes.missing_adversarial_execution | pin not measured |
| CS-143a | `closing-review/SKILL.md:143-144` | once permitted, finalize and hand off to Ship in this turn unless a stop applies | always | SKILL 5 | text; duplicate of FN-51a, FN-63a; TEXT REMOVED in W2-01, kept in FN-51a, FN-63a | pin not measured |
| CS-144a | `closing-review/SKILL.md:144` | resolve any refusal before proceeding | if refusal | SKILL 5 | text | pin not measured |
| CS-146a | `closing-review/SKILL.md:146` | heading `## Handoff` | always | SKILL Handoff | text | pin not measured |
| CS-148a | `closing-review/SKILL.md:148-149` | report reviewers, executed commands, functional digest, unresolved findings | always | SKILL Handoff | text | pin not measured |
| CS-149a | `closing-review/SKILL.md:149-150` | also report every important-or-worse finding dismissed after the tester's last dispatch, with its reason | if late dismissal | SKILL Handoff | text | pin not measured |
| CS-150a | `closing-review/SKILL.md:150-151` | on PASS, hand the matching attestation to Ship | always | SKILL Handoff | text; TEXT REMOVED in W2-01, kept in FN-63a | pin not measured |

## closing-review/README.md

| Id | Source | Rule | Trigger | Target | Carrier | Pins |
|---|---|---|---|---|---|---|
| CR-9a | `closing-review/README.md:9` | review covers the whole branch change, not just the last fix | always | README | text; duplicate of CV-23a; TEXT REMOVED in W2-01, kept in CV-23a | pin not measured |
| CR-13a | `closing-review/README.md:13` | report only when needed; attestation only when the retained steps pass | always | README | text; duplicate of AC-3a, FN-59a | pin not measured |
| CR-27a | `closing-review/README.md:27` | depth comes from the checker; acceptance testing when a line cannot be settled mechanically and in a close-out | always | README | text; duplicate of RD-3a, AC-3a | pin not measured |
| CR-28a | `closing-review/README.md:28` | functional fixes return to Build; bounded episode with non-convergence report | if finding | README | text; duplicate of CV-11a, CV-28a | pin not measured |
| CR-29a | `closing-review/README.md:29` | checker reuses the suite when unchanged, re-executes programs; no hand edits | always | README | text; duplicate of FN-55a, CS-17a; TEXT REMOVED in W2-01, kept in FN-55a (only the explicit reuse wording; the README still states the rerun condition) | pin not measured |
| CR-30a | `closing-review/README.md:30` | an authorized skip is disclosed as verification absent, not a passing review | if skip | README | text; duplicate of FN-67a | pin not measured |
| CR-31a | `closing-review/README.md:31-32` | outside request continues in the turn; host refusal is incomplete, never bypassed; no host approval implied; second answer fails | if outside reviewer selected | README | text; duplicate of ED-46a, ED-56a, ED-49a, ED-54a; TEXT REMOVED in W2-01, kept in ED-50a, ED-54a, ED-56a (host-request contents and second answer only) | pin not measured |

## closing-review/references/acceptance.md

| Id | Source | Rule | Trigger | Target | Carrier | Pins |
|---|---|---|---|---|---|---|
| AC-1a | `closing-review/references/acceptance.md:1` | heading `## 3. Run acceptance testing` (pinned) | always | acceptance | text | T2! T34! |
| AC-3a | `closing-review/references/acceptance.md:3-4` | use testing when an Acceptance line cannot be settled mechanically, and in a Ship close-out | if unsettled line or close-out | acceptance | text | pin not measured |
| AC-4a | `closing-review/references/acceptance.md:4-5` | otherwise omit the report, even for an executable, non-narrow change | if all lines settled | acceptance | text | pin not measured |
| AC-5a | `closing-review/references/acceptance.md:5-6` | the checker cannot judge that omission; station and reviewers must require independent evidence when needed | always | acceptance | text | pin not measured |
| AC-7a | `closing-review/references/acceptance.md:7-8` | dispatch acceptance-tester fresh-context, never an agent that touched any part of the change | if testing needed | acceptance | text | pin not measured |
| AC-8a | `closing-review/references/acceptance.md:8-10` | it writes the report and the evidence file at the two fixed paths | if testing needed | acceptance (outside the worktree while the suite runs) | text | T2! T35! |
| AC-10a | `closing-review/references/acceptance.md:10-12` | commit report and evidence before finalize-review, which reads the tested commit from the Tried-on line | if testing needed | acceptance | script: commit_identity.report_tested_commit | T2! T35! |
| AC-12a | `closing-review/references/acceptance.md:12-14` | later valid edits to the report or files directly under evidence/ keep the digest; files in subdirectories (programs) change it | if report edited | acceptance | script: digest.functional_content_digest | T35! |
| AC-15a | `closing-review/references/acceptance.md:15-16` | `acceptance-test` skipped: run no acceptance testing | if skip | SKILL 1 skip rule | text | pin not measured |
| AC-17a | `closing-review/references/acceptance.md:17-20` | skipped, so no report: tell the user, in the conversation before Ship, every step skipped, from the committed lines, in plain words, not as record ids | if skip | acceptance (pinned there) | text | T2! |
| AC-22a | `closing-review/references/acceptance.md:22-23` | on EVERY dispatch tell the tester whether package-tests or finalize-review is skipped | if testing needed | acceptance | text | pin not measured |
| AC-23a | `closing-review/references/acceptance.md:23-24` | also hand it every important-or-worse finding the main agent dismissed | if dismissal | acceptance | text | pin not measured |
| AC-24a | `closing-review/references/acceptance.md:24-26` | dismissed after the tester's last dispatch with Ship next: list it in the PR Verification section instead | if late dismissal | acceptance | text | pin not measured |
| AC-26a | `closing-review/references/acceptance.md:26-27` | re-dispatch after a fix: also pass earlier report and evidence paths and the fix's commit range | if re-dispatch | acceptance | text | pin not measured |
| AC-27a | `closing-review/references/acceptance.md:27-28` | tester's steps 6-7 govern the suite row and what is re-tested | if testing needed | acceptance | text | pin not measured |

## closing-review/references/reviewer-dispatch.md

| Id | Source | Rule | Trigger | Target | Carrier | Pins |
|---|---|---|---|---|---|---|
| RD-3a | `closing-review/references/reviewer-dispatch.md:3-4` | after Build commits completed content, run checked_readonly.py reviewer-count | always | reviewer-dispatch | text | T23 T35! |
| RD-6a | `closing-review/references/reviewer-dispatch.md:6-7` | only on exit 0 with status passed, dispatch data.reviewer_floor fresh-context reviewers with distinct identities | always | reviewer-dispatch | text | pin not measured |
| RD-7a | `closing-review/references/reviewer-dispatch.md:7-10` | any other result: dispatch none, assume no default floor, report the diagnostic and suggested step without acting, stop; no automatic retry or text fallback | if count failed | reviewer-dispatch | text | pin not measured |
| RD-10a | `closing-review/references/reviewer-dispatch.md:10` | finalize-review recomputes the floor | always | reviewer-dispatch | script: finalize._finalize via reviewers.required_reviewer_count | pin not measured |
| RD-10b | `closing-review/references/reviewer-dispatch.md:10` | never declare or override the floor | always | reviewer-dispatch | text | pin not measured |
| RD-11a | `closing-review/references/reviewer-dispatch.md:11-12` | `reviewers` skipped: dispatch none, pass no verdicts | if skip | SKILL 1 skip rule | text | pin not measured |
| RD-13a | `closing-review/references/reviewer-dispatch.md:13-16` | resolve the second vendor from exactly four sources: fixed CLI, per-change ask answer, committed selection-confirmed plan line, direct user request naming an outside agent for the active code branch | if reviewers not skipped | SKILL 4 gate names the sources; external-dispatch resolves | text | T28 |
| RD-17a | `closing-review/references/reviewer-dispatch.md:17-20` | record an accepted ask answer or direct request with the exact line in plan Risks, or intent Constraints when plan is skipped, before reviewing | if outside reviewer selected | external-dispatch | text | pin not measured |
| RD-20a | `closing-review/references/reviewer-dispatch.md:20-21` | plan created later: copy the selection into its Risks before review | if outside reviewer selected | external-dispatch | text | pin not measured |
| RD-21a | `closing-review/references/reviewer-dispatch.md:21-23` | checker reads plan Risks first, then intent Constraints when plan is absent or has no selection | if outside reviewer selected | external-dispatch | script: reviewers.selected_outside_family | pin not measured |
| RD-23a | `closing-review/references/reviewer-dispatch.md:23-25` | keep the verbatim quote and target in authorization_source, selected_executor = final user choice | if direct request | external-dispatch | text; duplicate of ED-24a; TEXT REMOVED in W2-01, kept in ED-24a (now verbatim, with the target) | pin not measured |
| RD-25a | `closing-review/references/reviewer-dispatch.md:25` | a refused or superseded agent cannot fill the outside slot | if direct request | external-dispatch | text | pin not measured |
| RD-25b | `closing-review/references/reviewer-dispatch.md:25-26` | the request is not an asked question in Questions asked | if direct request | external-dispatch | text | pin not measured |
| RD-26a | `closing-review/references/reviewer-dispatch.md:26-27` | purpose: count, finalization and attestation validation can recompute the selection | if outside reviewer selected | external-dispatch | script: reviewers.selected_outside_family | pin not measured |
| RD-29a | `closing-review/references/reviewer-dispatch.md:29-31` | agy host probes no vendor: suggest and declined ask continue without one | if Antigravity CLI host | external-dispatch (block shared with write-plan) | text | T28 |
| RD-31a | `closing-review/references/reviewer-dispatch.md:31-33` | fixed CLI or accepted ask on an agy host: report the blocker, never silently drop the vendor | if Antigravity CLI host | external-dispatch | text | T28 |
| RD-35a | `closing-review/references/reviewer-dispatch.md:35` | with no selection, do not start external execution | if no selection | SKILL 4 | text; duplicate of CS-122a; TEXT REMOVED in W2-01, kept in CS-122a | pin not measured |
| RD-35b | `closing-review/references/reviewer-dispatch.md:35-38` | selected model family equal to a known host family: not independent, must not run as the outside reviewer | if outside reviewer selected | external-dispatch | text | pin not measured |
| RD-38a | `closing-review/references/reviewer-dispatch.md:38-39` | retain at least one incumbent reviewer and dispatch an additional outside reviewer | if outside reviewer selected | external-dispatch | script: reviewers.outside_verdict_failure | pin not measured |
| RD-40a | `closing-review/references/reviewer-dispatch.md:40` | a floor of one rises to two | if outside reviewer selected | external-dispatch | script: reviewers.required_reviewer_count | pin not measured |
| RD-40b | `closing-review/references/reviewer-dispatch.md:40-41` | at a higher floor the outside reviewer may occupy one slot but cannot replace the incumbent | if outside reviewer selected | external-dispatch | script: reviewers.outside_verdict_failure | pin not measured |
| RD-41a | `closing-review/references/reviewer-dispatch.md:41-42` | finalization requires both vendor families in distinct passing verdicts | if outside reviewer selected | external-dispatch | script: reviewers.outside_verdict_failure | pin not measured |
| RD-44a | `closing-review/references/reviewer-dispatch.md:44` | independence is a quality requirement, not a ledger field | always | reviewer-dispatch | text | T34! |
| RD-44b | `closing-review/references/reviewer-dispatch.md:44-46` | give each reviewer base, changed paths, intent, spec when present, plan, and the applicable lens | always | reviewer-dispatch | text | T34! |
| RD-46a | `closing-review/references/reviewer-dispatch.md:46-48` | reviewers return reviewer.md YAML; the orchestrator converts accepted fields to temporary JSON | always | reviewer-dispatch | text | pin not measured |
| RD-49a | `closing-review/references/reviewer-dispatch.md:49-50` | branch-end: send both reviewed_sha (diff base) and review_target_sha (committed HEAD judged) | always | reviewer-dispatch | text | pin not measured |
| RD-50a | `closing-review/references/reviewer-dispatch.md:50-51` | preserve the target in the outside raw YAML and attributed verdict | if outside reviewer selected | external-dispatch | script: reviewers._review_yaml_failure | pin not measured |
| RD-51a | `closing-review/references/reviewer-dispatch.md:51-54` | finalization requires target = HEAD; later validation allows publication-only commits after it with the target an ancestor of the same digest | if outside reviewer selected | external-dispatch | script: reviewers.outside_verdict_failure | pin not measured |
| RD-56a | `closing-review/references/reviewer-dispatch.md:56-58` | before the round's reviewers, run ONCE at HEAD each program whose command is not pytest, shell or direct execution; output goes outside the repository | if other runner | probe-evidence | text; CHANGED after W2-02: runs each program that uses a listed runner or meets a confirmation case | T34! |
| RD-58a | `closing-review/references/reviewer-dispatch.md:58-60` | hand reviewers the output paths with the commit they ran at (HEAD, review_target_sha) | if other runner | probe-evidence | text | pin not measured |
| RD-60a | `closing-review/references/reviewer-dispatch.md:60-61` | a confirmation's reviewed_sha names that commit, never the diff base | if other runner | probe-evidence | script: finalize._runner_evidence | pin not measured |

## closing-review/references/external-dispatch.md

| Id | Source | Rule | Trigger | Target | Carrier | Pins |
|---|---|---|---|---|---|---|
| ED-1a | `closing-review/references/external-dispatch.md:1-4` | use loom-code:external-review with the complete packet, same lens, same reviewer.md YAML contract as incumbents | if outside reviewer selected | external-dispatch | script (lens only): reviewers.outside_verdict_failure | pin not measured |
| ED-5a | `closing-review/references/external-dispatch.md:5-8` | include the engineering-quality public entry and full applicable standards as a named bundle in the consented packet | if lens code, docs, skill, spec, spec+adversarial | external-dispatch | text | pin not measured |
| ED-8a | `closing-review/references/external-dispatch.md:8-10` | no access outside the authorized root; no summary in place of a required standard | if outside reviewer selected | external-dispatch | text | pin not measured |
| ED-10a | `closing-review/references/external-dispatch.md:10-11` | bundle unavailable: report the outside leg incomplete, no verdict | if bundle unavailable | external-dispatch | text | pin not measured |
| ED-12a | `closing-review/references/external-dispatch.md:12` | supply an explicit executor, model, effort and family | if outside reviewer selected | external-dispatch | script: external_review.main (explicit-model-effort-family-required) | pin not measured |
| ED-12b | `closing-review/references/external-dispatch.md:12-14` | resolver `overrides: null` selects no outside profile; choose and verify a complete pair or report EXECUTION_FAILED | if overrides null | external-dispatch | text | pin not measured |
| ED-14a | `closing-review/references/external-dispatch.md:14-15` | never use the external CLI's default model or effort | if outside reviewer selected | external-dispatch | script: external_review.execute (invalid-explicit-profile) | pin not measured |
| ED-15a | `closing-review/references/external-dispatch.md:15-16` | never substitute another pair after rejection | if profile rejected | external-dispatch | text | pin not measured |
| ED-18a | `closing-review/references/external-dispatch.md:18-22` | before ANY network-backed discovery, probe or review give the six disclosures (cost, vendor egress, review_root, local execution, two filesystem limits) and retain authorization_source in the complete consent record | if outside reviewer selected | external-dispatch | script: external_review._consent_valid (record only) | T33! |
| ED-22a | `closing-review/references/external-dispatch.md:22-24` | a direct request naming the agent and an unambiguous active branch authorizes ONE review without a second yes/no | if direct request | external-dispatch | text | T33! |
| ED-24a | `closing-review/references/external-dispatch.md:24-27` | read the full request with refusals and corrections, quote it, bind selected_executor and executor to the final choice, show disclosures, record flags as shown | if direct request | external-dispatch | text | T33! |
| ED-27a | `closing-review/references/external-dispatch.md:27-29` | immediately before each owner call, re-evaluate the latest user choice across all turns | if outside reviewer selected | external-dispatch | text | T33! |
| ED-29a | `closing-review/references/external-dispatch.md:29-30` | refresh the record, or invalidate a stale approved one after cancellation, replacement or ambiguity | if choice changed | external-dispatch | text | T33! |
| ED-30a | `closing-review/references/external-dispatch.md:30-31` | a clear direct request needs no second confirmation | if direct request | external-dispatch | text; duplicate of ED-22a; TEXT REMOVED in W2-01, kept in ED-22a | T33! |
| ED-31a | `closing-review/references/external-dispatch.md:31-32` | one execution call runs discovery, preflight and review consecutively | if outside reviewer selected | external-dispatch | script: external_review.execute | T33! |
| ED-32a | `closing-review/references/external-dispatch.md:32-33` | handle a new user turn received during it before the next outside call; sent material cannot be recalled | if new turn during call | external-dispatch | text | T33! |
| ED-33a | `closing-review/references/external-dispatch.md:33-35` | the working directory confines neither reads nor writes | if outside reviewer selected | external-dispatch | text | pin not measured |
| ED-35a | `closing-review/references/external-dispatch.md:35-37` | an earlier fixed setting without these disclosures is insufficient; confirm at the existing intent decision point | if fixed CLI | external-dispatch | text | pin not measured |
| ED-37a | `closing-review/references/external-dispatch.md:37-39` | ambiguous provider or target, or scope beyond the active task: obtain the missing choice before dispatch | if ambiguous or expanded | external-dispatch | text | pin not measured |
| ED-39a | `closing-review/references/external-dispatch.md:39-40` | changed executor or review_root requires renewed authorization | if executor or root changed | external-dispatch | script: external_review._consent_valid | pin not measured |
| ED-40a | `closing-review/references/external-dispatch.md:40-41` | pass the consent record and exact root to the shared runner | if outside reviewer selected | external-dispatch | text | pin not measured |
| ED-41a | `closing-review/references/external-dispatch.md:41` | a missing or stale record prevents execution | if record invalid | external-dispatch | script: external_review._consent_valid; --check-consent | pin not measured |
| ED-41b | `closing-review/references/external-dispatch.md:41-44` | on Codex, run outside the sandbox with narrow host approval when host login is needed; denial is an authorization blocker, never a login diagnosis | if Codex host | external-dispatch | text | pin not measured |
| ED-46a | `closing-review/references/external-dispatch.md:46-47` | continue in the same active turn after disclosure through result validation | if direct request | external-dispatch | text | T33! |
| ED-48a | `closing-review/references/external-dispatch.md:48` | reuse the existing authorization, do not wait for another answer | if direct request | external-dispatch | text | T33! |
| ED-49a | `closing-review/references/external-dispatch.md:49-50` | keep the consent record distinct from host execution approval; it grants none | if outside reviewer selected | external-dispatch | text | T33! |
| ED-50a | `closing-review/references/external-dispatch.md:50-52` | carry original request, exact target, vendor and minimized scope into any host execution request via the host mechanism | if host asks | external-dispatch | text | T33! |
| ED-52a | `closing-review/references/external-dispatch.md:52-53` | respect the host's decision; consent JSON alone never establishes host approval | if host asks | external-dispatch | text; TEXT REMOVED in W2-01, kept in ED-49a (second half only; the host's decision is still respected in place) | T33! |
| ED-54a | `closing-review/references/external-dispatch.md:54-55` | report a required second user answer as failed uninterrupted-execution acceptance, even when the host requires it | if second answer required | external-dispatch | text | T33! |
| ED-56a | `closing-review/references/external-dispatch.md:56-57` | do not end the turn at disclosure, ask whether to send, or make a second answer a condition | if direct request | external-dispatch | text | T33! |
| ED-57a | `closing-review/references/external-dispatch.md:57-58` | report a host refusal as an incomplete review; preserve it, never bypass | if host refuses | external-dispatch | text | T33! |
| ED-59a | `closing-review/references/external-dispatch.md:59-60` | cancellation, ambiguity and scope expansion still follow the choice rules; continuation grants no access or retry | if direct request | external-dispatch | text | pin not measured |
| ED-61a | `closing-review/references/external-dispatch.md:61` | the fresh-authorization retry rule applies outside this initial execution | if outside retry | external-dispatch | text | pin not measured |
| ED-63a | `closing-review/references/external-dispatch.md:63-64` | the runner returns status, evidence, raw output; it does not judge the review | if outside reviewer selected | external-dispatch | text | pin not measured |
| ED-64a | `closing-review/references/external-dispatch.md:64-65` | a failed probe or review is a distinct outside failure and supplies no verdict | if outside failure | external-dispatch | text | pin not measured |
| ED-65a | `closing-review/references/external-dispatch.md:65-67` | the station validates raw YAML against reviewer.md, attributes it to the model family, accepts only a conforming verdict | if outside result | external-dispatch | script: reviewers._review_yaml_failure | pin not measured |
| ED-67a | `closing-review/references/external-dispatch.md:67-69` | one whole-output yaml/YAML fence, and finding text without a label, are accepted unchanged | if outside result | external-dispatch | script: reviewers.attach_outside_receipt | pin not measured |
| ED-69a | `closing-review/references/external-dispatch.md:69-70` | every finding needs a nonblank path with a positive line or nonblank quote | if outside result | external-dispatch | script: reviewers._valid_finding_anchor | pin not measured |
| ED-70a | `closing-review/references/external-dispatch.md:70-72` | scores meet their findings' severity; overall verdict agrees with scores and findings | if outside result | external-dispatch | script: reviewers._review_yaml_failure | pin not measured |
| ED-72a | `closing-review/references/external-dispatch.md:72-73` | a dimension may be an exact canonical score, an em dash between spaces, then nonblank rationale | if outside result | external-dispatch | script: reviewers._canonical_score | pin not measured |
| ED-73a | `closing-review/references/external-dispatch.md:73-76` | copy the full score string into the attributed verdict; use only the token for consistency | if outside result | external-dispatch | script: reviewers._review_yaml_failure | pin not measured |
| ED-76a | `closing-review/references/external-dispatch.md:76-77` | the overall verdict stays a bare canonical token | if outside result | external-dispatch | script: reviewers._review_yaml_failure | pin not measured |
| ED-77a | `closing-review/references/external-dispatch.md:77-78` | blank or ambiguous scores and duplicate YAML keys at any depth are rejected | if outside result | external-dispatch | script: reviewers._canonical_score, _UniqueKeyLoader | pin not measured |
| ED-79a | `closing-review/references/external-dispatch.md:79-83` | transient failure or malformed output may be retried once per digest and reviewer; every repeat is a newly authorized review with a fresh preflight; no silent retry | if outside failure | external-dispatch | text; TEXT REMOVED in W2-01, kept in CS-125b (only the words forbidding a silent retry; the rest stays in place); CHANGED after W2-02: names the unavailable executor, the state before a verdict, the user as the one asked, and that the retry is not a review round | T14! |
| ED-83a | `closing-review/references/external-dispatch.md:83-85` | after a probe- or review-rapid-refill-breaker, report incomplete and inspect private diagnostics before requesting authorization | if refill breaker | external-dispatch | text | T14! |
| ED-85a | `closing-review/references/external-dispatch.md:85-86` | a second outside failure ends the episode as EXECUTION_FAILED | if second failure | external-dispatch | text; duplicate of CV-49a; CHANGED after W2-02: stated in place again | pin not measured |
| ED-86a | `closing-review/references/external-dispatch.md:86-87` | a rejected explicit model or effort never triggers a default-model retry | if profile rejected | external-dispatch | text; duplicate of ED-14a, ED-15a; TEXT REMOVED in W2-01, kept in ED-14a, ED-15a | pin not measured |
| ED-88a | `closing-review/references/external-dispatch.md:88-92` | the accepted verdict carries the runner result; finalize-review checks it against raw YAML and stores a digest-bound receipt | if outside result | external-dispatch | script: reviewers.attach_outside_receipt | pin not measured |
| ED-92a | `closing-review/references/external-dispatch.md:92-93` | a vendor label without this receipt is not a completed outside review | if outside reviewer selected | external-dispatch | script: reviewers.outside_verdict_failure | pin not measured |

## closing-review/references/fixes.md

| Id | Source | Rule | Trigger | Target | Carrier | Pins |
|---|---|---|---|---|---|---|
| FX-3a | `closing-review/references/fixes.md:3-6` | before ANY fix, collect every fatal or important finding of reviewers and acceptance testing on the content just read, committed report included, into one list | if finding | fixes | text | pin not measured |
| FX-6a | `closing-review/references/fixes.md:6-7` | every fix starts from that whole list | if finding | fixes | text | T35! |
| FX-7a | `closing-review/references/fixes.md:7-9` | findings sharing a defect class (named in the findings' words) go as one hand-off naming every instance | if finding | fixes | text | T35! |
| FX-9a | `closing-review/references/fixes.md:9` | findings of different classes go as separate hand-offs | if finding | fixes | text | pin not measured |
| FX-9b | `closing-review/references/fixes.md:9-11` | every hand-off goes to Build in the same fix round, before reviewers resume | if finding | fixes | text | pin not measured |
| FX-11a | `closing-review/references/fixes.md:11` | a verdict label names no class | if finding | fixes | text | pin not measured |
| FX-13a | `closing-review/references/fixes.md:13-14` | Build scopes each fix to its whole class before anyone makes it | if finding | fixes | text | pin not measured |

## closing-review/references/refusal.md

| Id | Source | Rule | Trigger | Target | Carrier | Pins |
|---|---|---|---|---|---|---|
| RF-3a | `closing-review/references/refusal.md:3-5` | content and programs unchanged AND the only causes are the two listed: no Build round and no new review round (closed list) | if refusal | refusal | text; CHANGED after W2-02: three causes: a committed program left out of the input, unless it ran and failed, is supplied without a Build or review round | pin not measured |
| RF-7a | `closing-review/references/refusal.md:7-9` | cause 1, reviewer confirmation: missing; malformed; reviewer gave no verdict; reviewed_sha lacks HEAD's content; or quote mismatch | if refusal | refusal | script: finalize._runner_evidence | T28 T35! |
| RF-9a | `closing-review/references/refusal.md:9-10` | in each case obtain a fresh confirmation from the round's reviewers and re-run finalize-review | if refusal | refusal | text | T28 T35! |
| RF-11a | `closing-review/references/refusal.md:11-12` | cause 2, the typed command: form not accepted, or could not start because of a typing mistake | if refusal | refusal | text | pin not measured |
| RF-12a | `closing-review/references/refusal.md:12-14` | correct it to Build's hand-off command, or the build skill's probe-evidence form if that is wrong; re-run | if refusal | refusal | text | pin not measured |
| RF-14a | `closing-review/references/refusal.md:14-15` | it must run the same committed program, not a narrower or different one | if refusal | refusal | script: finalize._input_problems (unsupplied or dropped program) | pin not measured |
| RF-15a | `closing-review/references/refusal.md:15-16` | if it needs a reviewer confirmation, obtain a fresh one | if refusal | refusal | text | pin not measured |
| RF-18a | `closing-review/references/refusal.md:18-20` | ANY other cause (program ran and failed, suite failure): return the fix to Build, which repeats its end checks | if refusal | refusal | text; TEXT REMOVED after W2-02, kept in BF-15a, CV-24a (only the words that Build repeats its checks) | T28 |
| RF-20a | `closing-review/references/refusal.md:20-22` | the fixed content is a new digest and must pass the next review round before finalize-review runs again (CV-24a does not say this for a refusal) | if refusal | convergence | text | pin not measured |
| RF-22a | `closing-review/references/refusal.md:22-23` | no technical design re-look precedes that round unless the episode is stuck | if refusal | convergence | text | pin not measured |
| RF-23a | `closing-review/references/refusal.md:23` | earlier verdicts are never reused for the fixed content | if refusal | convergence | text | pin not measured |
| RF-23b | `closing-review/references/refusal.md:23-25` | no round remains: a fourth digest is forbidden, so the episode ends NON_CONVERGENT (CV-28a covers only a Round 3 NEEDS_REVISION, not a refusal after Round 3) | if rounds spent | convergence | text | T28 |

## closing-review/references/convergence.md

| Id | Source | Rule | Trigger | Target | Carrier | Pins |
|---|---|---|---|---|---|---|
| CV-1a | `closing-review/references/convergence.md:1` | heading `## 4. Converge within one bounded episode` | always | convergence | text | pin not measured |
| CV-3a | `closing-review/references/convergence.md:3` | gate marker review.bounded-episode wraps the episode rules (lines 3-64) | always | convergence | text | T14! T16 T28 |
| CV-4a | `closing-review/references/convergence.md:4-5` | an episode starts when fresh reviewers first evaluate completed content for the confirmed requirements | always | convergence | text | T29 |
| CV-5a | `closing-review/references/convergence.md:5-6` | ONLY a substantive requirements change with renewed intent confirmation starts another | always | convergence | text | T29 |
| CV-6a | `closing-review/references/convergence.md:6-10` | record changed requirements and obligations in retained spec, plan, evidence (or intent Constraints), separating retained from replaced evidence | if requirements change | convergence | text | T29 |
| CV-10a | `closing-review/references/convergence.md:10-11` | the confirmation's byte pin proves confirmed content, not semantic change | if reconfirmation | convergence | text | pin not measured |
| CV-11a | `closing-review/references/convergence.md:11-12` | at most three distinct functional-content digests per episode | always | convergence | text | pin not measured |
| CV-12a | `closing-review/references/convergence.md:12-13` | changing task, app, branch, reviewer, vendor, model or technical design does not reset the limit | always | convergence | text | pin not measured |
| CV-14a | `closing-review/references/convergence.md:14` | wording-only reconfirmation must preserve existing review rounds | if reconfirmation | convergence | text | T29 |
| CV-15a | `closing-review/references/convergence.md:15-16` | retain the retry count for the same failed task even after a substantive change | if requirements change | convergence | text | T29 T35! |
| CV-16a | `closing-review/references/convergence.md:16-19` | a new task needs a recorded concrete changed obligation, continuity rationale and checkable evidence | if new task claimed | convergence | text | T29 |
| CV-19a | `closing-review/references/convergence.md:19` | a new task name alone changes neither count nor limit | if new task claimed | convergence | text | pin not measured |
| CV-20a | `closing-review/references/convergence.md:20-21` | a digest is distinct when any functional file changed since reviewers last read; publication-only edits do not change it | always | convergence | script: digest.functional_content_digest | pin not measured |
| CV-23a | `closing-review/references/convergence.md:23` | Round 1 reviews the cumulative functional content | if Round 1 | convergence | text | pin not measured |
| CV-24a | `closing-review/references/convergence.md:24-26` | Round 2: batch fatal and important findings, return to Build (which repeats end checks), resume the SAME reviewers over the fix delta | if Round 2 | convergence | text | pin not measured |
| CV-27a | `closing-review/references/convergence.md:27` | Round 3: review the final digest once | if Round 3 | convergence | text | T28 |
| CV-28a | `closing-review/references/convergence.md:28` | NEEDS_REVISION there ends NON_CONVERGENT; never dispatch Round 4 | if Round 3 | convergence | text | T28 |
| CV-30a | `closing-review/references/convergence.md:30-32` | stuck when Round 2 still has blockers, a blocker survives two rounds, the count does not fall after a fix, or the fix repeats the mechanism shape | if Round 2+ | convergence | text | pin not measured |
| CV-32a | `closing-review/references/convergence.md:32-34` | then stop local patching; use the next round only after the technical design re-look | if stuck | convergence | text | pin not measured |
| CV-34a | `closing-review/references/convergence.md:34-35` | the agent owns the re-plan when it preserves requirements, visible behavior and guarantees | if stuck | convergence | text | pin not measured |
| CV-37a | `closing-review/references/convergence.md:37-38` | do not ask the user whether to continue a technical fix or which repair to choose | if finding | convergence | text | pin not measured |
| CV-38a | `closing-review/references/convergence.md:38` | authorization for a repeat outside execution is separate | if outside retry | external-dispatch | text; duplicate of ED-79a; TEXT REMOVED after W2-02, kept in ED-79a, CS-125b | pin not measured |
| CV-39a | `closing-review/references/convergence.md:39-41` | ask ONLY when resolving the blocker would change requirements, visible behavior or guarantees; that needs a newly confirmed intent, not another round | if blocker changes requirements | convergence | text | pin not measured |
| CV-43a | `closing-review/references/convergence.md:43-45` | malformed response, unavailable executor or transient failure before a conforming verdict may retry ONCE on the same digest | if reviewer failure | convergence | text; CHANGED after W2-02: sends an outside reviewer's failure to the external-dispatch procedure | T14! T28 |
| CV-45a | `closing-review/references/convergence.md:45-46` | outside reviewer: that repeat needs a newly authorized review with a fresh preflight; never retry silently | if outside retry | external-dispatch | text; duplicate of ED-79a; TEXT REMOVED after W2-02, kept in ED-79a, CS-125b | T14! T28 |
| CV-46a | `closing-review/references/convergence.md:46-48` | after a refill breaker inspect private diagnostics before requesting authorization | if refill breaker | external-dispatch | text; duplicate of ED-83a; TEXT REMOVED after W2-02, kept in ED-83a | T14! T28 T29 |
| CV-48a | `closing-review/references/convergence.md:48` | that retry is not a review round | if reviewer failure | convergence | text | T14! T29 |
| CV-49a | `closing-review/references/convergence.md:49-50` | a second failed attempt before a conforming verdict ends EXECUTION_FAILED | if second failure | convergence | text | T28 T29 |
| CV-51a | `closing-review/references/convergence.md:51-52` | a conforming NEEDS_REVISION is a successful assignment that consumes the round | if NEEDS_REVISION | convergence | text | T29 |
| CV-52a | `closing-review/references/convergence.md:52-55` | feed it back as successful conforming work, return defects to Build; it consumes no failed-reviewer retry | if NEEDS_REVISION | convergence | script: dispatch_profile.py after-execution | T29 |
| CV-55a | `closing-review/references/convergence.md:55-58` | an execution-boundary result stays excluded, is not automatically malformed-response; classify from evidence, stop when no retry is permitted | if reviewer failure | convergence | text | T29 |
| CV-58a | `closing-review/references/convergence.md:58-59` | report every completed host-native execution before any permitted retry, with actual count and effective profile | always | convergence | text; duplicate of DP-104a | pin not measured |
| CV-61a | `closing-review/references/convergence.md:61-62` | keep the episode in task context; no review-round ledger or committed state schema | always | convergence | text | pin not measured |
| CV-62a | `closing-review/references/convergence.md:62-63` | wording-only publication edits do not reopen closing-review | if publication-only edit | convergence | text | pin not measured |
| CV-66a | `closing-review/references/convergence.md:66-69` | repo has docs/loom/memory: a durable lesson is functional content and must ride a fix round already in flight | if lesson and store exist | convergence (pinned after the gate) | text | pin not measured |
| CV-69a | `closing-review/references/convergence.md:69` | it never justifies exceeding the episode's digests | if lesson | convergence | text | pin not measured |
| CV-69b | `closing-review/references/convergence.md:69-72` | a later lesson rides the next change's branch as a batched passenger, never its own branch | if lesson late | convergence | text | T3! |
| CV-72a | `closing-review/references/convergence.md:72-73` | zero to one per change; slip goes to the commit message, result to evidence, unfinished item to an intent | if lesson | convergence | text | pin not measured |
| CV-74a | `closing-review/references/convergence.md:74` | invokes nothing, requires no plugin, asks no user decision | if lesson | convergence | text | pin not measured |

## closing-review/references/finalization.md

| Id | Source | Rule | Trigger | Target | Carrier | Pins |
|---|---|---|---|---|---|---|
| FN-1a | `closing-review/references/finalization.md:1` | heading `## 5. Finalize` | always | finalization | text | pin not measured |
| FN-3a | `closing-review/references/finalization.md:3-16` | write reviewer output and Build's adversarial declarations to a temporary JSON outside the repository, in this shape | always | finalization (before dispatch: planned input for --check) | script (shape): finalize._check_input | T23 |
| FN-18a | `closing-review/references/finalization.md:18-25` | no program committed: the list holds the no_program outcome and reason, with no program beside it | if no-program outcome | finalization | script: probes.missing_adversarial_execution | pin not measured |
| FN-27a | `closing-review/references/finalization.md:27-28` | `findings` carries every unresolved adversarial finding Build lists | if unresolved finding | finalization | text | T35! |
| FN-30a | `closing-review/references/finalization.md:30-31` | copy each returned probe_confirmations entry into its item as confirmation {reviewer, reviewed_sha, quote} | if confirmation returned | finalization | script: finalize._runner_evidence | T35! |
| FN-32a | `closing-review/references/finalization.md:32-33` | preserve source_to_test or native_run unchanged; obtain from the reviewer, never invent it | if confirmation returned | finalization; native_run half to native-confirmations | text | pin not measured |
| FN-33a | `closing-review/references/finalization.md:33-35` | the text route requires source_to_test for reused Swift outside the store; other confirmations for unlisted runners or unreadable results | if confirmation needed | probe-evidence | script: attestation.reused_swift_confirmation_failure; duplicate of PE-16a, PE-5a, PE-10a, PE-11a; TEXT REMOVED in W2-01, kept in PE-5a, PE-10a, PE-11a, PE-16a | pin not measured |
| FN-38a | `closing-review/references/finalization.md:38-40` | outside reviewer: copy dimension_scores and notes into the attributed verdict too | if outside reviewer selected | external-dispatch | script: reviewers._review_yaml_failure | pin not measured |
| FN-41a | `closing-review/references/finalization.md:41-43` | with native confirmations, copy its complete probe_confirmations list unchanged; substitution or omission is rejected | if outside reviewer and Xcode result | native-confirmations | script: reviewers._review_yaml_failure | pin not measured |
| FN-45a | `closing-review/references/finalization.md:45-49` | run finalize-review with that input | always | finalization | text | pin not measured |
| FN-51a | `closing-review/references/finalization.md:51-52` | verdicts and evidence available and section 4 permits: run it in this turn | always | finalization | text | T28 |
| FN-52a | `closing-review/references/finalization.md:52-53` | a progress update alone does not complete this step | always | finalization | text | T28 |
| FN-55a | `closing-review/references/finalization.md:55-57` | reuses Build's passing suite run when content and command are unchanged, else runs it again | always | finalization | script: package_tests.matching_suite_run | T29 |
| FN-57a | `closing-review/references/finalization.md:57` | runs each adversarial program once | always | finalization | script: finalize._finalize | T29 |
| FN-58a | `closing-review/references/finalization.md:58` | native-xcresult declarations ingest completed results instead | if Xcode result | native-confirmations | script: xcresult.acquire_native_result | pin not measured |
| FN-59a | `closing-review/references/finalization.md:59-60` | ONLY after all executions and verdicts pass is the digest-bound attestation written, atomically | always | finalization | script: finalize._finalize | pin not measured |
| FN-60a | `closing-review/references/finalization.md:60-63` | commit the generated file with remaining publication metadata in this turn | always | finalization | text | T28 |
| FN-62a | `closing-review/references/finalization.md:62-63` | publication validates that single attestation directly | always | finalization | text | T28 |
| FN-63a | `closing-review/references/finalization.md:63-64` | attestation committed: call ship in this turn unless a stated stop applies | always | finalization | text | T28 |
| FN-64a | `closing-review/references/finalization.md:64-65` | a progress report alone does not complete the hand-off | always | finalization | text | T28 |
| FN-67a | `closing-review/references/finalization.md:67-70` | reviewers, adversarial or package-tests skipped: skip finalize-review, leave unattested, tell the user in one line the PR shows `verification absent`, hand to Ship | if skip | SKILL 1 skip rule | text | T28 |

## closing-review/references/graduation.md

| Id | Source | Rule | Trigger | Target | Carrier | Pins |
|---|---|---|---|---|---|---|
| GR-1a | `closing-review/references/graduation.md:1` | title: resolve committed probes before finalization | if committed programs | graduation | text | pin not measured |
| GR-3a | `closing-review/references/graduation.md:3` | gate marker review.probe-graduation wraps the whole rule | if committed programs | graduation | text | pin not measured |
| GR-4a | `closing-review/references/graduation.md:4-6` | a program that caught a defect on its own change moves into the suite, through a plan task, before finalize-review | if program caught a defect | graduation | text | pin not measured |
| GR-6a | `closing-review/references/graduation.md:6-7` | that is the deadline: one still in the store at attestation was never graduated | if program caught a defect | graduation | text | pin not measured |
| GR-7a | `closing-review/references/graduation.md:7-9` | the route is back through Build; this station dispatches no implementer and moves no file | if program caught a defect | graduation | text | T35! |
| GR-9a | `closing-review/references/graduation.md:9` | re-enter section 5 once Build reports the move | if program caught a defect | graduation | text | T35! |
| GR-11a | `closing-review/references/graduation.md:11-12` | name in the review report and delete a program of this change that caught no defect | if caught no defect | graduation | text | T21! T35! |
| GR-12a | `closing-review/references/graduation.md:12-14` | reached in two cases and no others: earlier-dispatch program whose case a fix removed; program whose observed result the hand-off does not give (closed list) | if caught no defect | graduation | text | T21! T35! |
| GR-14a | `closing-review/references/graduation.md:14-15` | read which is which from Build's hand-off | if committed programs | graduation | text | T35! |
| GR-16a | `closing-review/references/graduation.md:16` | programs committed for earlier changes stay where they are | always | graduation | text | T35! |

## closing-review/references/native-confirmations.md

| Id | Source | Rule | Trigger | Target | Carrier | Pins |
|---|---|---|---|---|---|---|
| NC-1a | `closing-review/references/native-confirmations.md:1-3` | declare the completed result as `native-xcresult` with bundle, target, test_id | if Xcode result | native-confirmations | script: finalize._finalize | T8 |
| NC-4a | `closing-review/references/native-confirmations.md:4` | copy the reviewer's native_run into its confirmation | if Xcode result | native-confirmations | script: xcresult.native_result_failure | pin not measured |
| NC-4b | `closing-review/references/native-confirmations.md:4-5` | the declaration reads results and launches no tests | if Xcode result | native-confirmations | script: xcresult.acquire_native_result | pin not measured |
| NC-5a | `closing-review/references/native-confirmations.md:5-8` | give reviewers bundle, selection and committed build/run provenance; follow reviewer.md's native contract | if Xcode result | native-confirmations | text | pin not measured |
| NC-9a | `closing-review/references/native-confirmations.md:9` | no fresh HEAD assertion in place of independent provenance inspection | if Xcode result | native-confirmations | text | pin not measured |
| NC-10a | `closing-review/references/native-confirmations.md:10-11` | native quotes stay nonblank but are not line-matched; no source_to_test or global name uniqueness | if Xcode result | native-confirmations | script: xcresult.native_result_failure | pin not measured |
| NC-11a | `closing-review/references/native-confirmations.md:11-12` | known negative, incomplete or unsupported results cannot fall back to text | if Xcode result | native-confirmations | script: xcresult.native_result_failure | pin not measured |
| NC-13a | `closing-review/references/native-confirmations.md:13` | standalone text confirmation is unchanged | if Xcode result | native-confirmations | text | pin not measured |
| NC-13b | `closing-review/references/native-confirmations.md:13-14` | GUI and CLI ingestion share the reader; no claim of CLI test initiation | if Xcode result | native-confirmations | text; TEXT REMOVED after W2-02, kept in NC-4b (only the disclaimer about starting tests) | pin not measured |

## closing-review/references/probe-evidence.md

| Id | Source | Rule | Trigger | Target | Carrier | Pins |
|---|---|---|---|---|---|---|
| PE-1a | `closing-review/references/probe-evidence.md:1-2` | Build gives each command in its accepted form; finalize-review refuses a .py or .sh artifact in any other | always | probe-evidence | script: attestation.adversarial_route | pin not measured |
| PE-2a | `closing-review/references/probe-evidence.md:2-3` | obtain a reviewer confirmation in three cases (list) | if other runner | probe-evidence | text; CHANGED after W2-02: entry trigger is now: a program is neither .py nor .sh, or runs unittest (every reviewer route, and unreadable unittest output) | pin not measured |
| PE-5a | `closing-review/references/probe-evidence.md:5-9` | case 1: not .py/.sh and neither direct nor a listed runner; env before direct execution, or an env option before a runner, counts | if other runner | probe-evidence | script: attestation.adversarial_route; CHANGED after W2-02: names native-xcresult as outside this case | pin not measured |
| PE-10a | `closing-review/references/probe-evidence.md:10` | case 2: a listed runner's output is unreadable to the checker | if unreadable output | probe-evidence | script: finalize._runner_evidence | pin not measured |
| PE-11a | `closing-review/references/probe-evidence.md:11` | case 3: a Swift file outside the change's store on the text route | if reused Swift | probe-evidence | script: finalize._finalize | pin not measured |
| PE-13a | `closing-review/references/probe-evidence.md:13-14` | a listed runner outside its form, or showing no passing test, is refused; a confirmation cannot stand in | if other runner | probe-evidence | script: finalize._runner_evidence | pin not measured |
| PE-16a | `closing-review/references/probe-evidence.md:16-17` | reused Swift confirmation also carries source_to_test {suite, test}, even when collection is known | if reused Swift | probe-evidence | script: attestation.reused_swift_confirmation_failure | pin not measured |
| PE-17a | `closing-review/references/probe-evidence.md:17-19` | the reviewer inspects committed source and build membership, which the checker does not prove, and maps file to suite and test | if reused Swift | probe-evidence | text | pin not measured |
| PE-19a | `closing-review/references/probe-evidence.md:19-21` | the whole-line quote shows the named XCTest passing, or both Swift Testing test and suite passing | if reused Swift | probe-evidence | script: attestation.reused_swift_confirmation_failure | pin not measured |
| PE-21a | `closing-review/references/probe-evidence.md:21-23` | an unqualified name has one declaration across committed Swift files; display-name and parameterized output is refused | if reused Swift | probe-evidence | script: attestation.reused_swift_confirmation_failure | pin not measured |
| PE-23a | `closing-review/references/probe-evidence.md:23-24` | another framework's zero-test summary does not override these positive lines | if reused Swift | probe-evidence | script: attestation.reused_swift_confirmation_failure | pin not measured |

## closing-review/references/absence-recovery.md

| Id | Source | Rule | Trigger | Target | Carrier | Pins |
|---|---|---|---|---|---|---|
| AB-3a | `closing-review/references/absence-recovery.md:3` | gate marker review.absence-recovery wraps lines 3-41 | if item absent | absence-recovery | text | T14! |
| AB-4a | `closing-review/references/absence-recovery.md:4-7` | absence is distinct from a failing check and does not route like one | if item absent | absence-recovery | text | T35! |
| AB-7a | `closing-review/references/absence-recovery.md:7-10` | read the contract manifest for the producing station; no second copy of that mapping | if item absent | absence-recovery | text | T35! |
| AB-10a | `closing-review/references/absence-recovery.md:10-12` | covers ONLY the adversarial programs, the acceptance test report or the attestation (closed list) | if item absent | absence-recovery | text | pin not measured |
| AB-12a | `closing-review/references/absence-recovery.md:12-14` | take the owner, never charter.signoff | if item absent | absence-recovery | text | pin not measured |
| AB-14a | `closing-review/references/absence-recovery.md:14-16` | owner is this station: produce it here, route nowhere; for the report follow section 3 | if item absent | absence-recovery | text | pin not measured |
| AB-16a | `closing-review/references/absence-recovery.md:16-18` | another station: return the change there, name the sequence, dispatch no reviewer | if item absent | absence-recovery | text | pin not measured |
| AB-18a | `closing-review/references/absence-recovery.md:18-20` | recovery waives nothing: every prerequisite check runs on the recovered content | if item absent | absence-recovery | text | T35! |
| AB-20a | `closing-review/references/absence-recovery.md:20-22` | keep entered stations as an ordered list in task context, not a ledger; name it in the handoff and both stops | if item absent | absence-recovery (block shared with Build) | text | T35! |
| AB-22a | `closing-review/references/absence-recovery.md:22-27` | a second entry is the last; a third is a failed recovery that stops and reports; the count tracks only absence entries | if item absent | absence-recovery | text | T35! |
| AB-29a | `closing-review/references/absence-recovery.md:29-31` | stop and ask when producing it needs an unanswered decision point, naming the sequence | if item absent | absence-recovery | text | T35! |
| AB-31a | `closing-review/references/absence-recovery.md:31-33` | user answered, "you decide" included: proceed and record as user-decided | if item absent | absence-recovery | text | T35! |
| AB-33a | `closing-review/references/absence-recovery.md:33-34` | this governs only asking again; a requested skip follows the plain-words rule | if item absent | absence-recovery | text | T35! |
| AB-36a | `closing-review/references/absence-recovery.md:36-38` | stop when producing it fails; report item, attempt, failure point, sequence | if recovery failed | absence-recovery | text | T35! |
| AB-38a | `closing-review/references/absence-recovery.md:38-39` | do not attempt that item a second time or hand the change to another station | if recovery failed | absence-recovery | text | T35! |

## closing-review/references/lenses.md

| Id | Source | Rule | Trigger | Target | Carrier | Pins |
|---|---|---|---|---|---|---|
| LN-3a | `closing-review/references/lenses.md:3-7` | this file defines every dimension for all eight lenses; citations settle disagreement, not reading order | if reviewer scoring | lenses | text | pin not measured |
| LN-9a | `closing-review/references/lenses.md:9-11` | under EVERY lens read the whole artifact, not only the delta; the delta never bounds the review | if reviewer scoring | lenses | text | pin not measured |
| LN-13a | `closing-review/references/lenses.md:13` | heading `## Severity and verdict` (agents/reviewer.md points to it by name) | if reviewer scoring | lenses | text | T9 T34! |
| LN-15a | `closing-review/references/lenses.md:15-16` | severity is decided by consequence, never by location or literal wrongness | if reviewer scoring | lenses | text | pin not measured |
| LN-18a | `closing-review/references/lenses.md:18-19` | fatal: ships a defect | if reviewer scoring | lenses | text | pin not measured |
| LN-20a | `closing-review/references/lenses.md:20-22` | important: a reader would act wrongly, or a fact the checker or CI relies on is wrong | if reviewer scoring | lenses | text | pin not measured |
| LN-23a | `closing-review/references/lenses.md:23-27` | nit: everything else, literally wrong text included when nobody acts on it | if reviewer scoring | lenses | text | pin not measured |
| LN-28a | `closing-review/references/lenses.md:28-29` | any fatal, or two or more important: NEEDS_REVISION; one important: PASS_WITH_NOTES; only nits or nothing: PASS | if reviewer scoring | lenses | script (outside only): reviewers._review_yaml_failure | pin not measured |
| LN-30a | `closing-review/references/lenses.md:30-31` | nits trigger no other formal review; record them; Ship may batch safe publication-only wording fixes | if nit | lenses | text | pin not measured |
| LN-32a | `closing-review/references/lenses.md:32-34` | a finding with no anchor or no concrete fix flips the verdict to NEEDS_REVISION however small | if opaque finding | lenses | text | pin not measured |
| LN-35a | `closing-review/references/lenses.md:35-39` | in every round reviewers never run the complete suite or programs still under evidence/probes/; not having run them is no ground for PASS_WITH_NOTES | if reviewer scoring | lenses | text | pin not measured |
| LN-39a | `closing-review/references/lenses.md:39-42` | a graduated probe is also an ordinary changed test file, which reviewers run | if graduated probe | lenses | text | pin not measured |
| LN-42a | `closing-review/references/lenses.md:42-45` | a checkable claim left unchecked scores PASS_WITH_NOTES naming it; never "could not see it, so it is fine" | if reviewer scoring | lenses | text | pin not measured |
| LN-46a | `closing-review/references/lenses.md:46-48` | a dimension with nothing to conform to is N/A with the reason; N/A is no pass and never for convenience | if reviewer scoring | lenses | text | T9 |
| LN-52a | `closing-review/references/lenses.md:52-55` | independently load engineering-quality before scoring; topics per lens | if lens code, docs, skill, spec, spec+adversarial | lenses | text | T19! |
| LN-55a | `closing-review/references/lenses.md:55-57` | resolve the loader from the active installation, not the target repository | if standards loaded | lenses | text | pin not measured |
| LN-57a | `closing-review/references/lenses.md:57-59` | an external reviewer may use the named provider bundle in the authorized packet | if outside reviewer selected | lenses | text | pin not measured |
| LN-60a | `closing-review/references/lenses.md:60-61` | consultation incomplete: report missing standards, stop without scoring | if standards missing | lenses | text | pin not measured |
| LN-63a | `closing-review/references/lenses.md:63-70` | code dimensions security, architecture, correctness (reviewer runs changed tests), naming | if lens code | lenses | text | T9 T15 |
| LN-71a | `closing-review/references/lenses.md:71` | tests: focused RED-GREEN evidence; run added or changed test files; skipped tests, breaches of the tests standard and builtin or unnamed commands are findings; prose-only change needs no new test file | if lens code | lenses | text | T31! T32 |
| LN-72a | `closing-review/references/lenses.md:72-73` | refactoring and cross-task-coherence | if lens code | lenses | text | T15 |
| LN-74a | `closing-review/references/lenses.md:74` | external-surface-grounding: missing citation is fatal on the first four, important on a sibling contract or conflicting shapes | if lens code | lenses | text | pin not measured |
| LN-75a | `closing-review/references/lenses.md:75` | principles-conformance scored only when PRINCIPLES.md exists | if lens code | lenses | text | pin not measured |
| LN-76a | `closing-review/references/lenses.md:76` | architecture-conformance only for ratified rules; a violation is at least important; unratified draft is N/A | if lens code | lenses | text | T9 |
| LN-77a | `closing-review/references/lenses.md:77-78` | deliberate-simplification and deletion-first per code-design | if lens code | lenses | text | T15 |
| LN-80a | `closing-review/references/lenses.md:80-89` | docs: omission, ambiguity, inconsistency, incorrect-fact (open the source), missing-population, deletion-first | if lens docs or skill | lenses | text | T9 T18 |
| LN-91a | `closing-review/references/lenses.md:91-94` | every changed sentence with a polarity word is judged against docs standard 6, severity by consequence | if lens docs or skill | lenses | text | T18 |
| LN-96a | `closing-review/references/lenses.md:96-107` | gate charter.plan-omission-narrow: plan omission is exactly one thing (a Files, Test or Risk line that blocks starting); must_not content is inconsistency; missing coverage is cross-task-coherence | if a plan is reviewed | lenses | text | T31! |
| LN-109a | `closing-review/references/lenses.md:109-116` | conformance and question dimensions; user-judgment-leak yields NEEDS_REVISION in the named cases | if lens spec, spec+adversarial, design, principles, skill | lenses | text | T25 |
| LN-118a | `closing-review/references/lenses.md:118-129` | skill lens: five docs dimensions, user-judgment-leak, deletion-first; guessed input and unregistered gate are omissions; applicability from the governing contract | if lens skill | lenses | text | T31! |
| LN-131a | `closing-review/references/lenses.md:131-139` | plan lens scores deletion-first only; no fix round | if lens plan | lenses | text | T26 T34! |

## closing-review/references/dispatch-profile.md

| Id | Source | Rule | Trigger | Target | Carrier | Pins |
|---|---|---|---|---|---|---|
| DP-3a | `closing-review/references/dispatch-profile.md:3-5` | normative contract; a static model or effort pin in an agent contract is invalid | always | dispatch-profile | text | T35! |
| DP-5a | `closing-review/references/dispatch-profile.md:5-7` | you judge inputs, the resolver computes the route; do not ask the user to choose | always | dispatch-profile | text | T35! |
| DP-11a | `closing-review/references/dispatch-profile.md:11-20` | before every host-native dispatch pass exactly one JSON object on stdin | always | dispatch-profile | script: dispatch_profile.py | T35! |
| DP-22a | `closing-review/references/dispatch-profile.md:22-23` | plugin root definition | always | dispatch-profile | text | T13 T35! |
| DP-25a | `closing-review/references/dispatch-profile.md:25-26` | malformed input or an unknown field exits non-zero without a decision | always | dispatch-profile | script: dispatch_profile.py | T35! |
| DP-26a | `closing-review/references/dispatch-profile.md:26-27` | keep records in active task context only | always | dispatch-profile | text | T35! |
| DP-29a | `closing-review/references/dispatch-profile.md:29-48` | initial event shape; main_profile is observed; null when unobservable, never guess | always | dispatch-profile | text | T35! |
| DP-49a | `closing-review/references/dispatch-profile.md:49-51` | capabilities: only combinations verified immediately before this dispatch | always | dispatch-profile | text | T35! |
| DP-52a | `closing-review/references/dispatch-profile.md:52-53` | inheritance_guaranteed only when the host currently guarantees it | always | dispatch-profile | text | T35! |
| DP-54a | `closing-review/references/dispatch-profile.md:54-57` | completed_redispatches counts this task's executions after the first; at 2 never dispatch it again; a new model or effort does not reset it | always | dispatch-profile | script (after-execution only): dispatch_profile.py | T35! |
| DP-61a | `closing-review/references/dispatch-profile.md:61` | gate marker dispatch-profile.relative-routing (never closed in the file) | always | dispatch-profile | text | T35! |
| DP-62a | `closing-review/references/dispatch-profile.md:62-64` | set evidence true only with checkable support; role names and round labels are not evidence | always | dispatch-profile | text | T35! |
| DP-66a | `closing-review/references/dispatch-profile.md:66-70` | mechanical needs all three fields | always | dispatch-profile | script: dispatch_profile.py | T35! |
| DP-72a | `closing-review/references/dispatch-profile.md:72-78` | otherwise any one of five fields makes it complex | always | dispatch-profile | script: dispatch_profile.py | T35! |
| DP-82a | `closing-review/references/dispatch-profile.md:82-85` | spawn only on outcome dispatch; apply both overrides or neither; otherwise omit both and record inherited or host-default/unverified | always | dispatch-profile | text | T35! |
| DP-87a | `closing-review/references/dispatch-profile.md:87-97` | host rejects before execution: send host-rejection, apply its override-free replacement | if host rejection | dispatch-profile | script: dispatch_profile.py | T35! |
| DP-99a | `closing-review/references/dispatch-profile.md:99-100` | second rejection: resend with rejection_retried true; a rejection does not raise the count | if host rejection | dispatch-profile | script: dispatch_profile.py | T35! |
| DP-104a | `closing-review/references/dispatch-profile.md:104-122` | feed back EVERY completed host-native result, a successful final one included, before redispatching or ending | always | dispatch-profile | text | T35! |
| DP-124a | `closing-review/references/dispatch-profile.md:124-131` | meaning of completed, success, conforming, profile (dispatched effective_profile, never requested) | always | dispatch-profile | text | T35! |
| DP-133a | `closing-review/references/dispatch-profile.md:133-134` | pass next_redispatch only after that redispatch completes | if redispatch | dispatch-profile | text | T35! |
| DP-136a | `closing-review/references/dispatch-profile.md:136-147` | an unsuccessful or non-conforming attempt needs one observed failure_kind of seven | if attempt failed | dispatch-profile | script: dispatch_profile.py | T35! |
| DP-149a | `closing-review/references/dispatch-profile.md:149-152` | failure_trigger only for capability-quality or reasoning-depth at the two frontier profiles, with retained evidence | if attempt failed | dispatch-profile | script (values only): dispatch_profile.py | T35! |
| DP-154a | `closing-review/references/dispatch-profile.md:154-172` | the closed trigger lists for frontier/medium and frontier/high | if attempt failed | dispatch-profile | script: dispatch_profile.py | T35! |

## closing-review/references/antigravity-tools.md

| Id | Source | Rule | Trigger | Target | Carrier | Pins |
|---|---|---|---|---|---|---|
| AG-3a | `closing-review/references/antigravity-tools.md:3-6` | advisory name map for agy; changes nothing on other hosts | if Antigravity CLI host | antigravity-tools | text | T35! |
| AG-8a | `closing-review/references/antigravity-tools.md:8-10` | anything marked unverified: follow the station's fail-closed or fallback rule, do not assume | if Antigravity CLI host | antigravity-tools | text | T35! |
| AG-14a | `closing-review/references/antigravity-tools.md:14-27` | tool map; read unverified argument names from the live schema | if Antigravity CLI host | antigravity-tools | text | T35! |
| AG-31a | `closing-review/references/antigravity-tools.md:31-35` | never use a plugin-provided loom agent as a TypeName on agy | if Antigravity CLI host | antigravity-tools | text | T35! |
| AG-37a | `closing-review/references/antigravity-tools.md:37-46` | dispatch every loom role to `self` with its contract path | if Antigravity CLI host | antigravity-tools | text | T35! |
| AG-48a | `closing-review/references/antigravity-tools.md:48-59` | required and optional invoke_subagent fields | if Antigravity CLI host | antigravity-tools | text | T35! |
| AG-61a | `closing-review/references/antigravity-tools.md:61-67` | one invocation per identity with a complete prompt; never reuse a reply as another reviewer's verdict | if Antigravity CLI host | antigravity-tools | text | T35! |
| AG-71a | `closing-review/references/antigravity-tools.md:71-73` | omit both overrides, record host-default/unverified, never set Model alone | if Antigravity CLI host | antigravity-tools | text | T35! |
| AG-77a | `closing-review/references/antigravity-tools.md:77-79` | plugin root on agy | if Antigravity CLI host | antigravity-tools | text | T35! |

## closing-review/references/opencode-tools.md

| Id | Source | Rule | Trigger | Target | Carrier | Pins |
|---|---|---|---|---|---|---|
| OC-3a | `closing-review/references/opencode-tools.md:3-9` | advisory name map for OpenCode; read the live schema for anything unlisted | if OpenCode host | opencode-tools | text | T35! |
| OC-13a | `closing-review/references/opencode-tools.md:13-21` | tool map | if OpenCode host | opencode-tools | text | T35! |
| OC-25a | `closing-review/references/opencode-tools.md:25-34` | pass the plugin-qualified id as `agent` | if OpenCode host | opencode-tools | text | T35! |
| OC-36a | `closing-review/references/opencode-tools.md:36-40` | normal packet; one call per identity; never reuse a reply; resume only the same role and task | if OpenCode host | opencode-tools | text | T35! |
| OC-44a | `closing-review/references/opencode-tools.md:44-45` | omit both overrides, record host-default/unverified, never set a model alone | if OpenCode host | opencode-tools | text | T35! |
| OC-49a | `closing-review/references/opencode-tools.md:49-51` | plugin root on OpenCode | if OpenCode host | opencode-tools | text | T35! |

## closing-review/references/acceptance-test-report.md

| Id | Source | Rule | Trigger | Target | Carrier | Pins |
|---|---|---|---|---|---|---|
| AR-3a | `closing-review/references/acceptance-test-report.md:3-6` | the user reads this at decision point 3; what is not in it is invisible to them; about a minute to read | if testing needed | acceptance-test-report | text | pin not measured |
| AR-8a | `closing-review/references/acceptance-test-report.md:8-11` | user's language and words; technical terms in English; no file paths, function names or loom vocabulary; the one allowed path is the evidence file | if testing needed | acceptance-test-report | text | pin not measured |
| AR-11a | `closing-review/references/acceptance-test-report.md:11-13` | every section is required; an empty one says so in one line | if testing needed | acceptance-test-report | text | pin not measured |
| AR-15a | `closing-review/references/acceptance-test-report.md:15-18` | how, commands, output and file:line go to the evidence file | if testing needed | acceptance-test-report | text | pin not measured |
| AR-22a | `closing-review/references/acceptance-test-report.md:22-26` | template header with date and short sha | if testing needed | acceptance-test-report | script: commit_identity.report_tested_commit | T2! |
| AR-28a | `closing-review/references/acceptance-test-report.md:28-40` | one row per Acceptance line (plus one per UI flow for a product change); verdict works, partly, not verified or fails; Re-run cell rules, carried over with a reason | if testing needed | acceptance-test-report | script (rows): evidence_coverage.acceptance_coverage | T2! |
| AR-42a | `closing-review/references/acceptance-test-report.md:42-47` | existing-data paragraph always present, with the exact line when nothing was touched | if testing needed | acceptance-test-report | text | pin not measured |
| AR-49a | `closing-review/references/acceptance-test-report.md:49-59` | every fork decided without asking and every dismissed important-or-worse finding, one bullet each | if testing needed | acceptance-test-report | text | pin not measured |
| AR-61a | `closing-review/references/acceptance-test-report.md:61-72` | every step skipped on instruction, with date, in plain words, not as its record id | if testing needed | acceptance-test-report | text | T2! |
| AR-74a | `closing-review/references/acceptance-test-report.md:74-78` | open questions in the user's terms | if testing needed | acceptance-test-report | text | T2! |
| AR-84a | `closing-review/references/acceptance-test-report.md:84-87` | evidence file is plain markdown, never executable, no `#!`; one section per row; a dated section per re-run | if testing needed | acceptance-test-report | text | pin not measured |
| AR-89a | `closing-review/references/acceptance-test-report.md:89-105` | evidence template; a re-test covers every surface the line names | if testing needed | acceptance-test-report | text | T2! |
| AR-109a | `closing-review/references/acceptance-test-report.md:109-114` | unusable: a works with no backing evidence, or a missing data paragraph | if testing needed | acceptance-test-report | text | pin not measured |

## build/SKILL.md

| Id | Source | Rule | Trigger | Target | Carrier | Pins |
|---|---|---|---|---|---|---|
| BS-3a | `build/SKILL.md:3-4` | trigger: a confirmed intent and plan are ready to build | always | Build SKILL opening | text | pin not measured |
| BS-10a | `build/SKILL.md:10-11` | Build produces functional content; no review accounting or publication evidence | always | Build SKILL opening | text | pin not measured |
| BS-13a | `build/SKILL.md:13-14` | plugin root definition | always | Build SKILL opening | text | pin not measured |
| BS-15a | `build/SKILL.md:15-17` | before EVERY host-native dispatch resolve the profile and apply it | always | Build SKILL opening | script: dispatch_profile.py | T17! |
| BS-17a | `build/SKILL.md:17-19` | host guide for the current host only | if Antigravity CLI or OpenCode | Build SKILL opening | text | pin not measured |
| BS-21a | `build/SKILL.md:21` | read and follow each applicable procedure before its action | always | Build SKILL opening table | text | pin not measured |
| BS-25a | `build/SKILL.md:25` | table: recovery before entering for an absent item, or when a program fails or cannot run after a scope change or sync | if item absent or program outdated | Build SKILL opening table | text | T12 T35! |
| BS-26a | `build/SKILL.md:26` | table: fix before any fix and when repeating checks afterward | if fix | Build SKILL opening table | text | T35! |
| BS-27a | `build/SKILL.md:27` | table: implementation before any task, fixes included | always | Build SKILL opening table | text | T35! |
| BS-28a | `build/SKILL.md:28` | table: integration before end checks, reruns and recovery included | always | Build SKILL opening table | text | T35! |
| BS-30a | `build/SKILL.md:30` | internal plans, commits and evidence in English | always | Build SKILL opening | text | T29 |
| BS-31a | `build/SKILL.md:31-34` | messages to the user in their language, relayed results and turns with no user message included | always | Build SKILL opening | text | T29 |
| BS-36a | `build/SKILL.md:36` | heading `## 1. Establish scope` | always | Build SKILL 1 | text | T12 |
| BS-38a | `build/SKILL.md:38-39` | read intent, retained spec and plan, branch, base | always | Build SKILL 1 | text | pin not measured |
| BS-39a | `build/SKILL.md:39` | preserve unrelated and untracked work; work only on scoped paths | always | Build SKILL 1 | text | pin not measured |
| BS-41a | `build/SKILL.md:41-42` | user changes requirements: obtain renewed intent confirmation before implementing them | if requirements change | Build SKILL 1 | text | T29 |
| BS-43a | `build/SKILL.md:43-46` | record difference, obligations and continuity rationale in retained artifacts, or intent Constraints, before continuing | if requirements change | Build SKILL 1 | text | T29 |
| BS-46a | `build/SKILL.md:46-48` | preserve applicable implementation; earlier passing evidence proves only what it tested | if requirements change | Build SKILL 1 | text | T29 |
| BS-48a | `build/SKILL.md:48-52` | apply review.bounded-episode: reconfirmation alone resets neither rounds nor retry count; new task needs changed obligation and rationale | if requirements change | Build SKILL 1 | text | T29 |
| BS-54a | `build/SKILL.md:54-56` | default is the full flow; skip only in the user's plain words (named steps) | always | Build SKILL 1 skip rule | text | T5 T22 T29 |
| BS-57a | `build/SKILL.md:57` | a narrow look is no reason to skip; finalization decides | always | Build SKILL 1 skip rule | script: reviewers.auto_skipped_steps | pin not measured |
| BS-57b | `build/SKILL.md:57-61` | tell the user in one line, append the dated skip line, commit before dependent checks | if skip | Build SKILL 1 skip rule | text | pin not measured |
| BS-63a | `build/SKILL.md:63-64` | hand EACH agent the intent path, retained artifact paths and omitted steps; never demand the omitted one | always | Build SKILL 1 | text | T11! |
| BS-66a | `build/SKILL.md:66-68` | spec or plan skipped: use the intent; omit the plan command; bounded handoff; create no replacement plan | if spec/plan skipped | Build SKILL 1 skip rule | text | T11! |
| BS-68a | `build/SKILL.md:68-69` | remaining dispatch, TDD and verification requirements still apply | if skip | Build SKILL 1 skip rule | text | T11! |
| BS-69a | `build/SKILL.md:69` | resolve open intent questions before implementation | always | Build SKILL 1 | text | pin not measured |
| BS-71a | `build/SKILL.md:71-72` | retained plan: run the plan check; a BLOCK or any non-zero exit stops Build | if plan retained | Build SKILL 1 | script: plan command | pin not measured |
| BS-74a | `build/SKILL.md:74` | no task remains: continue to section 3; check for missing items before repeating work | if no task left | Build SKILL 1 | text | pin not measured |
| BS-76a | `build/SKILL.md:76` | heading `## 2. Implement test first` | always | Build SKILL 2 | text | T20! |
| BS-78a | `build/SKILL.md:78-82` | load engineering-quality baseline before implementing; from the active installation | always | Build SKILL 2 | text | T19! |
| BS-83a | `build/SKILL.md:83` | incomplete consultation: report and stop | if standards missing | Build SKILL 2 | text | pin not measured |
| BS-85a | `build/SKILL.md:85` | implementers and the orchestrator never edit an adversarial program | always | Build SKILL 2 | text | T11! |
| BS-86a | `build/SKILL.md:86` | follow the implementation procedure for each task | always | Build SKILL 2 | text | pin not measured |
| BS-86b | `build/SKILL.md:86-87` | required implementer dispatch unavailable: stop and report | if no dispatch | Build SKILL 2 | text | T34! |
| BS-87a | `build/SKILL.md:87` | run focused tests after each task | always | Build SKILL 2 | text | T34! |
| BS-89a | `build/SKILL.md:89` | heading `## 3. Verify integration` | always | Build SKILL 3 | text | T11! |
| BS-91a | `build/SKILL.md:91-92` | after all tasks land, run the relevant integration checks once | always | Build SKILL 3 | text | pin not measured |
| BS-92a | `build/SKILL.md:92-95` | fixed order: sync, adversary with its recipes, commit, complete suite, programs | always | integration | text; TEXT REMOVED in W2-02, kept in BI-3a, BI-10a, BI-18a, BI-20a (the order is now stated once, in integration) | T11! |
| BS-95a | `build/SKILL.md:95-96` | on reruns apply the dispatch limits for the trigger | if rerun | Build SKILL 3 | text | pin not measured |
| BS-98a | `build/SKILL.md:98-100` | `adversarial` skipped: dispatch no adversary, run no program | if skip | Build SKILL 1 skip rule | text; CHANGED in W2-02: stated once in the skip rule | pin not measured |
| BS-100a | `build/SKILL.md:100-101` | `package-tests` skipped: run no complete suite | if skip | Build SKILL 1 skip rule | text; CHANGED in W2-02: stated once in the skip rule | pin not measured |
| BS-103a | `build/SKILL.md:103-104` | a failing check is fixed inside Build; the adversary never fixes what it breaks | if check failing | Build SKILL 3 | text | pin not measured |
| BS-104a | `build/SKILL.md:104-106` | fix every fatal or important adversary finding before hand-off; list any left unresolved | if adversary finding | Build SKILL 3 | text | T34! |
| BS-106a | `build/SKILL.md:106-111` | no hand-off until the complete suite passed and every program passed, or that step skipped by the user, each skip waiving only its own check | always | Build SKILL 3 | text; CHANGED in W2-02: acceptance testing alone may start while the suite runs, after every program passed; no reviewer earlier | T34! |
| BS-113a | `build/SKILL.md:113` | heading `## 4. Hand off to closing-review` | always | Build SKILL 4 | text | T10 T34! |
| BS-115a | `build/SKILL.md:115` | commit functional changes normally | always | Build SKILL 4 | text | pin not measured |
| BS-115b | `build/SKILL.md:115-118` | report base, HEAD, sync result and warning, changed paths, focused results, suite command and result, each program's path, command and observed result or the no-program outcome, each re-dispatch with reason, unresolved findings, station sequence after recovery, remaining risk | always | Build SKILL 4 | text; CHANGED in W2-02: may report the suite still running; TEXT REMOVED after W2-02, kept in BR-6a (only the station sequence after a recovery; the rest stays in place) | pin not measured |
| BS-118a | `build/SKILL.md:118-119` | call closing-review once over the cumulative branch | always | Build SKILL 4 | text; CHANGED in W2-02: if already called for acceptance testing, give the suite's result instead | pin not measured |
| BS-119a | `build/SKILL.md:119-120` | Build never writes attestation.json or edits it afterwards | always | Build SKILL 4 | text | T10 |
| BS-121a | `build/SKILL.md:121-123` | committed and section 3 satisfied: call closing-review in the same turn | always | Build SKILL 4 | text | T10 |
| BS-123a | `build/SKILL.md:123` | a progress report does not complete the hand-off | always | Build SKILL 4 | text | T10 |
| BS-124a | `build/SKILL.md:124` | a failed required check blocks dependent review; resolve it in Build | if check failing | Build SKILL 4 | text; duplicate of BS-106a | T10 |

## build/README.md

| Id | Source | Rule | Trigger | Target | Carrier | Pins |
|---|---|---|---|---|---|---|
| BD-9a | `build/README.md:9` | use on ready intent and plan or returned findings; omitted steps do not waive remaining checks | always | README | text; duplicate of BS-68a | pin not measured |
| BD-13a | `build/README.md:13` | handoff carries suite and program results or a no-program reason | always | README | text; duplicate of BS-115b | pin not measured |
| BD-27a | `build/README.md:27-29` | test-first unless skipped; implementer, adversary and reviewer are separate; Build never edits the attestation; failing checks resolved first | always | README | text; duplicate of BM-10a, BM-25a, BS-119a, BS-103a | pin not measured |

## build/references/implementation.md

| Id | Source | Rule | Trigger | Target | Carrier | Pins |
|---|---|---|---|---|---|---|
| BM-3a | `build/references/implementation.md:3-4` | consider engineering-research for an unresolved premise or repeated failed attempt | if factual gap | implementation | text | T1! |
| BM-5a | `build/references/implementation.md:5-8` | bring its evidence back; it replaces no test, advances no user decision, adds no prerequisite | if research used | implementation | text | pin not measured |
| BM-10a | `build/references/implementation.md:10-12` | unless `tdd` is skipped (covers ONLY code written before the flow began), for every behavior change | always | implementation | text | T27 T34! |
| BM-14a | `build/references/implementation.md:14` | smallest failing test, observe RED | always | implementation | text | T35! |
| BM-15a | `build/references/implementation.md:15-16` | minimum change to GREEN; refactor only while the focused suite is green | always | implementation | text | pin not measured |
| BM-18a | `build/references/implementation.md:18-20` | unless `implementer` is skipped, dispatch is mandatory for EVERY implementation task | always | implementation | text | pin not measured |
| BM-20a | `build/references/implementation.md:20-21` | skipped: the main agent implements the task itself | if skip | Build SKILL 1 skip rule | text; CHANGED in W2-02: stated once in the skip rule | pin not measured |
| BM-21a | `build/references/implementation.md:21-23` | concurrency is optional, only for independent file sets; no dispatch ledger | always | implementation | text | pin not measured |
| BM-23a | `build/references/implementation.md:23-25` | unless skipped, the main agent must not substitute itself as implementer | always | implementation | text | pin not measured |
| BM-25a | `build/references/implementation.md:25-26` | an implementation agent never acts as its own closing reviewer | always | implementation | text | pin not measured |

## build/references/integration.md

| Id | Source | Rule | Trigger | Target | Carrier | Pins |
|---|---|---|---|---|---|---|
| BI-1a | `build/references/integration.md:1` | heading `# End-of-Build checks`; the list is ordered | always | integration | text | T34! |
| BI-3a | `build/references/integration.md:3-5` | step 1: run sync-trunk from the change worktree so all checks see the fetched tip | always | integration | text | pin not measured |
| BI-5a | `build/references/integration.md:5-7` | BLOCK: fix the cause inside Build; a conflict is implementation work in a new round, never the command's | if sync BLOCK | integration | text | pin not measured |
| BI-7a | `build/references/integration.md:7-8` | WARN: continue unsynced | if sync WARN | integration | text | pin not measured |
| BI-8a | `build/references/integration.md:8-9` | any other result, exit 2 included: do not continue, report the message | if sync other | integration | text | pin not measured |
| BI-10a | `build/references/integration.md:10-12` | step 2: on the first run, or a rerun needing dispatch, dispatch the adversary fresh-context with a resolved profile | if first run or dispatch needed | integration | text; TEXT REMOVED in W2-02, kept in BS-15a (only the profile words; the dispatch stays in place) | pin not measured |
| BI-12a | `build/references/integration.md:12-13` | never an agent that implemented any part of the change | always | integration | text | pin not measured |
| BI-13a | `build/references/integration.md:13-15` | give it ONLY change id, HEAD, intent and plan paths, changed paths with artifact types; never an implementer's explanation | always | integration | text | pin not measured |
| BI-15a | `build/references/integration.md:15-17` | it commits its programs or records a no-program outcome with reason | always | integration | text | pin not measured |
| BI-18a | `build/references/integration.md:18-20` | step 3: commit, run the complete suite on the clean tree via package-tests, which records a pass | always | integration | script: package_tests._run_and_record; CHANGED in W2-02: now step 4, after the programs | T11! T29 T35! |
| BI-20a | `build/references/integration.md:20` | then run each committed program | always | integration | text; CHANGED in W2-02: now step 3, before the suite, after findings are fixed and committed | T35! |
| BI-21a | `build/references/integration.md:21-24` | suite command: the `package-tests:` value, else the first TEST_COMMAND_MARKERS row whose marker is committed and not ignored | always | integration | script: probes.declared_test_command | T11! |
| BI-24a | `build/references/integration.md:24-26` | when it is `none` the suite is skipped; Ship unattested, PR discloses `absent` | if no suite | integration | text | pin not measured |
| BI-28a | `build/references/integration.md:28-30` | finalize-review reuses an unchanged passing run and always reruns programs | always | integration | script: package_tests.matching_suite_run; duplicate of FN-55a; TEXT REMOVED in W2-02, kept in FN-55a | pin not measured |
| BI-31a | `build/references/integration.md:31-32` | user skipped suite or adversary: closing-review hands to Ship unattested | if skip | Build SKILL 1 skip rule | text; duplicate of FN-67a; TEXT REMOVED in W2-02, kept in FN-67a (closing-review SKILL 1) | pin not measured |

## build/references/fix.md

| Id | Source | Rule | Trigger | Target | Carrier | Pins |
|---|---|---|---|---|---|---|
| BF-3a | `build/references/fix.md:3-9` | before ANY fix, whoever found it, name the class and search every file the change touches plus every surface of the mapped Acceptance line | if fix | fix | text | pin not measured |
| BF-9a | `build/references/fix.md:9-10` | the search is bounded by those files and surfaces | if fix | fix | text | pin not measured |
| BF-10a | `build/references/fix.md:10-13` | hand-off lists every instance; hand-off and commit message state class and places searched, even for one instance | if fix | fix | text | pin not measured |
| BF-15a | `build/references/fix.md:15-16` | after EVERY fix repeat the end checks: commit, complete suite, existing programs | if fix | fix | text; TEXT REMOVED in W2-02, kept in BI-18a (only the package-tests command; the repeat stays in place); CHANGED in W2-02: programs now run before the suite | T34! T35! |
| BF-16a | `build/references/fix.md:16-18` | programs still pass, or fail only for a product defect: do not dispatch the adversary again | if fix | fix | text | pin not measured |

## build/references/recovery.md

| Id | Source | Rule | Trigger | Target | Carrier | Pins |
|---|---|---|---|---|---|---|
| BR-3a | `build/references/recovery.md:3` | gate marker build.absence-recovery wraps lines 3-53, the outdated-program half included | if item absent or program outdated | recovery | text | T12 |
| BR-4a | `build/references/recovery.md:4` | heading `## Absent item` | if item absent | recovery | text | T34! |
| BR-6a | `build/references/recovery.md:6-13` | station list and entry limit (block identical to closing-review's) | if item absent | recovery (pinned identical block) | text | T12 T35! |
| BR-15a | `build/references/recovery.md:15-20` | stop and ask, or proceed as user-decided (same block) | if item absent | recovery (pinned identical block) | text | T35! |
| BR-22a | `build/references/recovery.md:22-25` | stop when producing it fails (same block) | if recovery failed | recovery (pinned identical block) | text | T35! |
| BR-27a | `build/references/recovery.md:27-29` | every task committed and a Build-owed item absent: run integration from step 1 | if item absent | recovery | text | pin not measured |
| BR-29a | `build/references/recovery.md:29-31` | absence is distinct from failing; what exists and fails is fixed under section 2 | if item absent | recovery | text | T12 |
| BR-31a | `build/references/recovery.md:31-33` | read the manifest to decide whether the item is Build's; no second copy | if item absent | recovery | text | T12 |
| BR-33a | `build/references/recovery.md:33-35` | covers ONLY the three named items (closed list) | if item absent | recovery | text | pin not measured |
| BR-35a | `build/references/recovery.md:35-37` | absence dispatches the adversary only when no program is committed; committed ones are re-run, never re-dispatched | if item absent | recovery | text | pin not measured |
| BR-39a | `build/references/recovery.md:39` | heading: program failure after a scope change or trunk sync | if program outdated | recovery | text | pin not measured |
| BR-41a | `build/references/recovery.md:41-45` | re-dispatch the adversary fresh-context when a fix or trunk content changes coverage AND a program fails or cannot run for that reason, not for a product defect | if program outdated | recovery | text | pin not measured |
| BR-45a | `build/references/recovery.md:45` | a program that still passes keeps its content | if program outdated | recovery | text | pin not measured |
| BR-46a | `build/references/recovery.md:46-48` | Build decides which case applies; a product defect is fixed in the product | if program outdated | recovery | text | pin not measured |
| BR-48a | `build/references/recovery.md:48-50` | inputs: integration step 2's plus widened or trunk paths and the failing output | if program outdated | recovery | text | T35! |
| BR-50a | `build/references/recovery.md:50` | the adversary updates ONLY its own programs | if program outdated | recovery | text | T35! |
| BR-51a | `build/references/recovery.md:51` | then repeat the end checks | if program outdated | recovery | text | pin not measured |

## build/references/adversarial.md

| Id | Source | Rule | Trigger | Target | Carrier | Pins |
|---|---|---|---|---|---|---|
| BA-3a | `build/references/adversarial.md:3-7` | the job is to make the change fail; a case needing changed code to fail is not a case | if adversary | adversarial | text | pin not measured |
| BA-11a | `build/references/adversarial.md:11-16` | read this protocol plus the recipe of every changed artifact type; `none` means protocol alone, said in the report | if adversary | adversarial | text | T19! |
| BA-16a | `build/references/adversarial.md:16-21` | load engineering-quality tests from the active installation; incomplete is a blocker, not an attack or no-program outcome | if adversary | adversarial | text | T19! |
| BA-23a | `build/references/adversarial.md:23-35` | routing table: code, spec, skill, gate have recipes; seven types have none | if adversary | adversarial | text | T4 T7 T8 |
| BA-39a | `build/references/adversarial.md:39-43` | part one attacks, leaves trials uncommitted, may only add a concern line to a named test, reports every attack | if adversary | adversarial | text | pin not measured |
| BA-45a | `build/references/adversarial.md:45-49` | ONLY a successful attack opens part two; commit a program only when red against the change as it stands | if adversary | adversarial | text | pin not measured |
| BA-51a | `build/references/adversarial.md:51-52` | the report states three numbers | if adversary | adversarial | text | pin not measured |
| BA-56a | `build/references/adversarial.md:56-60` | at most five programs, no minimum, no written-reason escape; this section alone sets the count | if adversary | adversarial | script: probes.check_adversarial_proportionate | T5 |
| BA-62a | `build/references/adversarial.md:62-64` | each program names its defect in a concern line | if adversary | adversarial | script: probes._carries_concern | pin not measured |
| BA-64a | `build/references/adversarial.md:64-69` | no attack earned one: name one existing covering test with the concern line; none exists: no-program outcome with reason | if adversary | adversarial | script (record shape): probes.missing_adversarial_execution | T5 |
| BA-71a | `build/references/adversarial.md:71-75` | the ceiling counts distinct paths across store, graduated and supplied; earlier proved programs left out unless supplied | if adversary | adversarial | script: probes.check_adversarial_proportionate | T5 |
| BA-79a | `build/references/adversarial.md:79-91` | check existing coverage first; reuse, modify, else new; mark each with a reason for new; stay small, no harness | if adversary | adversarial | text | pin not measured |
| BA-93a | `build/references/adversarial.md:93-95` | re-dispatched: update only own programs, fix nothing in the product | if program outdated | adversarial | text | pin not measured |
| BA-95a | `build/references/adversarial.md:95-97` | program caught a product defect: keep it unchanged, return a finding; never delete, skip or xfail to pass | if product defect | adversarial | text | pin not measured |
| BA-99a | `build/references/adversarial.md:99-111` | an update to a suite-carried program needs mutation evidence: three mutations, each RED then reverted, reported | if graduated program updated | adversarial | text | T32 |
| BA-113a | `build/references/adversarial.md:113-121` | apply and undo mutations with the edit tool or a throwaway copy; discard commands never used to undo | if mutation | adversarial | text | pin not measured |
| BA-125a | `build/references/adversarial.md:125-138` | hand-off names every program; Build re-runs each on every fix loop; entry shapes for store and graduated paths | if adversary | adversarial | text; TEXT REMOVED after W2-02, kept in BA-3a, BF-15a (only the words that Build re-runs each program; also in the file's opening) | T23 |
| BA-142a | `build/references/adversarial.md:142-144` | pytest command names only its artifact; deselected, no pass or no summary is refused | if pytest program | adversarial | script: finalize._pytest_summary_failure | pin not measured |
| BA-145a | `build/references/adversarial.md:145-149` | a file defining tests runs as `-m pytest <artifact>`; bare python3 is refused | if pytest program | adversarial | script: probes.direct_pytest_style_failure | T5 |
| BA-151a | `build/references/adversarial.md:151-159` | other runners in exactly one listed form; launcher and env rules | if other runner | adversarial | script: attestation.adversarial_route; CHANGED in W2-02: env wording corrected to the checker: no env prefix on pytest or shell; an env option is refused for .py and .sh, else needs a reviewer | pin not measured |
| BA-161a | `build/references/adversarial.md:161-175` | accepted command table, 13 runners | if other runner | adversarial | script: probe_attribution / attestation.adversarial_route | pin not measured |
| BA-177a | `build/references/adversarial.md:177-185` | store location; Go package mode; skipped parent does not count; cargo and nextest graduate | if other runner | adversarial | script: probes.suite_collection | pin not measured |
| BA-185a | `build/references/adversarial.md:185-191` | unshown option, filter or other subcommand is refused; any other command needs a reviewer confirmation | if other runner | adversarial | script: attestation.adversarial_route | pin not measured |
| BA-193a | `build/references/adversarial.md:193-198` | reused Swift always needs a confirmation; naming limits; unsupported collector refused | if reused Swift | swift-evidence; other languages in adversarial | script: attestation.reused_swift_confirmation_failure; CHANGED after W2-02: Swift half moved to build/references/swift-evidence.md, read for a reused Swift file; other languages stay | pin not measured |
| BA-202a | `build/references/adversarial.md:202-209` | completed Xcode bundle: native declaration and committed provenance; known negatives cannot fall back to text | if Xcode result | swift-evidence (declaration pinned identical to native-confirmations) | script: xcresult.native_result_failure; CHANGED after W2-02: moved to build/references/swift-evidence.md, read for a completed Xcode result; its second mention of the provenance check dropped | T8 |
| BA-211a | `build/references/adversarial.md:211-212` | record every attempt that failed to break anything | if adversary | adversarial | text | pin not measured |
| BA-213a | `build/references/adversarial.md:213-214` | an executable command is re-runnable in a clean tree; native-xcresult starts no test | if adversary | adversarial; native half in swift-evidence | text; CHANGED after W2-02: the native-xcresult half moved to build/references/swift-evidence.md | pin not measured |
| BA-215a | `build/references/adversarial.md:215-217` | every program carries a concern line among its first lines | if adversary | adversarial | script: probes._carries_concern; duplicate of BA-62a | pin not measured |
| BA-218a | `build/references/adversarial.md:218-227` | artifact is where the case lives; promote only through a plan task; exactly two homes | if adversary | adversarial | script: finalize._finalize | pin not measured |
| BA-228a | `build/references/adversarial.md:228-233` | what matters becomes a finding with anchor and fix; deliberate self-defeat of a loom rule is a nit; untrusted input keeps severity | if adversary | adversarial | text | pin not measured |
| BA-233a | `build/references/adversarial.md:233-235` | Build fixes every fatal or important before hand-off, lists the rest; closing review passes them to findings | if adversary finding | adversarial | text; duplicate of BS-104a, FN-27a; TEXT REMOVED in W2-02, kept in BS-104a, BS-115b, FN-27a | pin not measured |

## build/references/adversarial-code.md

| Id | Source | Rule | Trigger | Target | Carrier | Pins |
|---|---|---|---|---|---|---|
| BX-3a | `build/references/adversarial-code.md:3-4` | read with the shared protocol | if adversary, code | adversarial-code | text | T7 |
| BX-8a | `build/references/adversarial-code.md:8-11` | declared mutation or fuzz tooling: run it over changed modules, report survivors | if adversary, code | adversarial-code | text | pin not measured |
| BX-13a | `build/references/adversarial-code.md:13-19` | none declared: uncommitted trial cases; only a red case is committed | if adversary, code | adversarial-code | text | pin not measured |
| BX-19a | `build/references/adversarial-code.md:19-27` | draw from five classes | if adversary, code | adversarial-code | text | T6 |
| BX-29a | `build/references/adversarial-code.md:29-30` | prefer cases that live as real tests; an unrun case is not evidence | if adversary, code | adversarial-code | text | pin not measured |

## build/references/adversarial-spec.md

| Id | Source | Rule | Trigger | Target | Carrier | Pins |
|---|---|---|---|---|---|---|
| BY-3a | `build/references/adversarial-spec.md:3-4` | read with the shared protocol | if adversary, spec | adversarial-spec | text | T7 T8 |
| BY-8a | `build/references/adversarial-spec.md:8-12` | for each REQ name a permitted unwanted behaviour, then unmentioned states; each is a finding anchored on the requirement | if adversary, spec | adversarial-spec | text | T7 |

## build/references/adversarial-skill-gate.md

| Id | Source | Rule | Trigger | Target | Carrier | Pins |
|---|---|---|---|---|---|---|
| BZ-3a | `build/references/adversarial-skill-gate.md:3-4` | read with the shared protocol | if adversary, skill or gate | adversarial-skill-gate | text | T7 T8 |
| BZ-8a | `build/references/adversarial-skill-gate.md:8-16` | three attempts: pressure reading, prose temptations verbatim, gate near-miss; write down what the file made you do | if adversary, skill or gate | adversarial-skill-gate | text | T7 |
