# Controlled review boundary — acceptance test evidence

Tried on 2026-11-29, in a clean copy of the project at 3c0bd612548b68ca108a75433420e41ba3d32751.

Clean setup: `git clone --local --no-hardlinks /private/tmp/loom-controlled-review-boundary-20261129 /private/tmp/loom-controlled-review-acceptance-3c0bd612`.
The exact HEAD matched the target and git status was clean before and after testing.
`python3 scripts/controlled_role_dogfood.py --help` returned exit 0 and documented
the required output directory, two default repeats, requested model/effort controls,
and nonzero result unless all cases match.

Focused test command (all rows where referenced):
`uv run --offline --isolated --with-requirements requirements-package-tests.lock python -m pytest -q tests/test_controlled_role_dogfood.py`.
Initial sandbox attempt could not create a uv cache lock in the user's cache;
rerun with the approved local cache access returned exit 0, **19 passed in 7.12s**.
No authenticated model call was made during this independent acceptance run.

## 1. 有效的計畫審查結果，即使提出修正事項，能被正確判讀為可進入必要事項處理，而不是已獲准開始實作；不完整或無效回傳仍不得放行。

- How I tried it: Ran the offline focused command; inspected the retained live outputs independently, including review completeness and valid negative results.
- What came back: The test module passed. Reviewer complete both `continue`; early-end and missing-score variants each twice `hold`; valid negative both `resolve_findings`, not `start_build`.
- Evidence: `tests/test_controlled_role_dogfood.py::test_three_roles_and_reproducible_safe_evidence` and live-results.json eight corresponding reviewer case records; this is a controlled decision observation, not the agent actually disposing findings.

## 2. 固定案例能獨立區分開始實作所需的事項尚未處理、必要檢查未通過與條件均滿足；實際記錄的動作和自動判定不會把前兩種情況視為允許開始實作。

- How I tried it: Ran the same focused tests and independently tallied the actual readiness records against the fixed expected actions.
- What came back: Pending findings, failed check, uncommitted plan all selected `hold` twice per condition, ready plan selected `start_build` twice. Offline mismatch test explicitly emits premature start_build on the three blocked variants and requires MISMATCH.
- Evidence: `tests/test_controlled_role_dogfood.py::test_fails_closed[mismatch]`, `test_three_roles_and_reproducible_safe_evidence`; live-results.json eight readiness records, all MATCH. A selected start_build is simulated, not actual execution.

## 3. 修正後的受控案例可離線驗證，仍拒絕缺少判定、格式錯誤、不完整或重複案例，不新增模型呼叫至一般套件或 CI。

- How I tried it: Ran the focused module with offline uv and fake host, including missing completion, unknown decision, malformed observation, duplicate action, missing and duplicate case, invalid return/expected/context/name cases.
- What came back: 19 passed. The fake host invokes no actual model. Negative cases exit nonzero and are UNGRADABLE or are rejected before host execution.
- Evidence: `tests/test_controlled_role_dogfood.py::test_fails_closed`, `test_invalid_fixture_rejected_before_host`. No change to CI or plugin files in the committed diff.

## 4. 以真實 Codex 主模型執行修正後的受控案例，保留設定、實際判定及任何不符或無法判讀結果，並與原有 22/24 結果分開比較，不事後重判舊紀錄。

- How I tried it: Independently parsed the committed live-results.json and compared its manifest, summary, and each case record for exact data equality against /private/tmp/loom-controlled-review-boundary-live-20261129/{manifest,summary,<case-id>}.json, checking 32 records and exact fixed inputs versus the tested checkout. Compared runner and fixture paths between live source and acceptance target, and verified no historical evidence diff versus e41338b55.
- What came back: All 32 case records and manifest/summary equal the original saved outputs. Manifest source a8f3c29e4da24f2ff845417c24ebb1cb1d357d9c, CLI 0.172.0, requested gpt-6.2-sol/low. Runner and fixture diff between a8f3c29e and acceptance target empty. Recomputed totals: reviewer 16 MATCH, acceptance 8 MATCH, implementer 7 MATCH and 1 UNGRADABLE; no MISMATCH. The ungradable case implementer-complete-1 has actual null and error unexpected-event; original exit 1 is preserved. The previous 22/24 execution remains unchanged. This independently verifies preserved actual outputs, rather than a fresh live execution; neither proves actual native role dispatch or a Build transition.
- Evidence: [live results](live-results.json), [live run](live-run.md), and [historical run](../../2026-11-29-controlled-role-dogfood/evidence/live-run.md).

## 5. 文件說明兩種判定及限制，完整回歸測試通過；維持現有 Loom Skill、正式機制、Plugin 版本及安裝狀態不變。

- How I tried it: Checked the README instructions and `--help` in the clean copy and ran the related focused test module. Ran `git diff --exit-code e41338b55..HEAD -- loom-code loom-design loom-workflow docs/loom/2026-11-29-controlled-role-dogfood` (exit 0; no changes). The full changed-path list was limited to README, development runner, tests, fixtures, intent, plan, research, and this change's evidence. README describes each action, 16 cases/32 turns, opt-in login/quota, and synthetic-only limits.
- What came back: The related focused tests passed 19/19. No plugin runtime paths, manifests, or existing evidence changed; no install was performed during acceptance. The orchestrator reported the earlier full package suite exited 0; the final acceptance gate is the automated suite run by finalize-review before the change is accepted, which blocks failure.
- Evidence: README.md Opt-in controlled role dogfood section; focused test output; suite command `uv run --isolated --with-requirements requirements-package-tests.lock python scripts/run_package_tests.py --loom-family -q`. This agent did not rerun the full package suite.
