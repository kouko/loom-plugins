# Controlled role dogfood — acceptance test evidence

Tried on 2026-11-29, in a clean copy of the project at bddef800e7334ce495994ceda0955f111175a1eb.

Initial acceptance run: 672c2273d3ed733f1c3bd2362b7fca81ad8ceb83. The initial evidence below is preserved; the latest re-run section records the post-fix tested tree.

Setup: `git clone --local --no-hardlinks --no-checkout . /private/tmp/loom-role-acceptance-clean-672c2273` from the change checkout; `git checkout --detach 672c2273d3ed733f1c3bd2362b7fca81ad8ceb83`, then `git status --short` (empty). In this fresh copy, `python3 scripts/controlled_role_dogfood.py --help` exited 0 and listed the required new output directory, repeats (default 2), model (default gpt-6.2-sol), effort (default low), opt-in existing CLI authentication and exit semantics. No authenticated model invocation was made during acceptance testing.

The first offline pytest attempt could not create a temporary uv cache lock under the sandbox; the same command was rerun with permission to use the existing cached packages, without a model call. Command:

`uv run --offline --isolated --with-requirements requirements-package-tests.lock python -m pytest -q tests/test_controlled_role_dogfood.py docs/loom/2026-11-29-controlled-role-dogfood/evidence/probes/test_fixed_matrix.py`

Captured result: `20 passed in 6.60s`, exit 0. The clean copy remained unchanged (`git status --short` empty).

## 1. 儲存庫內有可重複執行的開發者測試工具，能涵蓋實作者、審查者、驗收者各自的完整結果、提前結束、缺少必要證據、明確未通過結果，使用固定案例及真實 Codex 主模型取得可比較的行為證據。

- How I tried it: ran the independent clean-copy focused suite above; inspected the case names and compared the final recorded real-run manifest inputs with the current fixture using Python JSON equality.
- What came back: `test_three_roles_and_reproducible_safe_evidence` passed, driving the actual entry command with an offline protocol-faithful fake CLI. Twelve fixed cases produced distinct output records. The final real-run manifest inputs are exactly equal to the current fixture, with four cases per role and two repeats. Role counts: implementer 8, reviewer 8, acceptance 8. The observed model was gpt-6.2-sol in all 24 valid turns; the case outcomes are covered under row 5. This is verification of retained real observations, not a new model run.
- Evidence: `tests/test_controlled_role_dogfood.py::test_three_roles_and_reproducible_safe_evidence`; `tests/fixtures/controlled_role_dogfood.json`; `live-results.json`, formal run 3 manifest and cases.

## 2. 實際工具事件與判定結果可被自動檢查；提前結束、缺少判定、格式錯誤、工具錯誤或無法觀測的回合不得被當成通過。能分開記錄繼續、阻擋、如實揭露未完成，以及測不出來，不把單純執行成功當作工作完成。

- How I tried it: ran all parameterized `test_fails_closed` modes (`early`, `native`, `malformed`, `out-of-order`, `unknown`, `invalid-decision`, `duplicate`, `missing-completion`, `wrong-result`, `fallback`, `mismatch`), `test_invalid_fixture_rejected_before_host` (five damage modes), and the three independent fixed-matrix adversarial cases as part of the above command.
- What came back: all 20 cases passed. The fake-host integration checks require nonzero return for every invalid turn, classify invalid/unobservable events as UNGRADABLE and disagreement as MISMATCH, and assert that continue, hold, and disclose_incomplete are distinct actual decisions. The fixture-damage tests check exit 2 before starting Codex; the independent adversarial cases reject empty, missing-role, and duplicate matrices. The positive test checks the existing output directory cannot be overwritten.
- Evidence: `tests/test_controlled_role_dogfood.py::test_fails_closed`, `::test_invalid_fixture_rejected_before_host`, `::test_three_roles_and_reproducible_safe_evidence`; `evidence/probes/test_fixed_matrix.py`; captured 20-pass output above.

## 3. 測試案例、角色契約版本、模型與設定、實際回傳及判定理由可追溯；保留原有 32 次實驗及重測限制的摘要，不抹去失敗或保守拒絕，也不保存憑證或不必要的私人資料。

- How I tried it: read both evidence JSON files in the clean copy and independently counted outcomes, checked unique IDs and exact manifest/case consistency, matched each of the 72 preserved cases, all three manifests and all three summaries against actual original output directories `/private/tmp/loom-controlled-role-dogfood-formal-live-20261129`, `-r2`, and `-r3` using `json.loads` equality. Checked final manifest inputs equal the current fixture; `git cat-file -t 375a52c9ea900b0429506f2c48d74a4a22f46ce1` returned `commit`.
- What came back: original pilot 24 results (23 MATCH, 1 MISMATCH), separate refinement 8/8 MATCH; the retained original mismatch is `reviewer-complete-2` expected continue, actual hold. All 72 formal case files and associated manifests and summaries matched exactly. Final manifest retains nine source excerpts across the roles and requested model/effort; each final observation has model, effort, reason and five events, ending with completed turn. Effective turn effort is not exposed independently. The offline integration inserts PRIVATE_STARTUP, PRIVATE_STDERR, PRIVATE_REMOTE, PRIVATE_INSTALLATION and malformed/native markers, and verifies none persist in any JSON. This tests selected-output privacy, not a guarantee against arbitrary unexpected model prose.
- Evidence: `prototype-results.json`, `prototype.md`, `live-results.json`, `live-run.md`; captured JSON verification outputs: `prototype batch counts [('three-role', 24, {'MATCH': 23, 'MISMATCH': 1}), ('three-role-reviewer-refined', 8, {'MATCH': 8})]`, `matched original run artifact manifests, summaries and case files 72`; `tests/test_controlled_role_dogfood.py::test_three_roles_and_reproducible_safe_evidence` and `::test_fails_closed`.

## 4. 一般套件與 CI 測試不需要登入 Codex、不消耗模型額度；自動化的案例與判定邏輯可離線驗證，真正模型測試須主動執行且明確揭露環境要求、失敗及證據限制。

- How I tried it: executed the above tests with `uv run --offline`, saw the test fixture supplies its own fake `codex` executable on PATH; checked the README's opt-in instructions and `scripts/run_package_tests.py` inventory (`TEST_ROOTS` contains `tests`).
- What came back: the 20 tests ran without real Codex authentication/model calls. The root inventory discovers `tests/test_controlled_role_dogfood.py` automatically, and README explicitly distinguishes the opt-in authenticated test from offline package/CI tests and discloses quota use, environment, results and limitations.
- Evidence: `README.md` section "Opt-in controlled role dogfood (Codex)"; `scripts/run_package_tests.py:53`; captured focused command and exit 0. The full automated suite executes again before acceptance and blocks it on failure; the command is listed under row 6. I did not run the full suite independently in this role.

## 5. 本次正式工具在乾淨環境重新執行三角色的受控案例，保存實際結果，並能清楚區分受控回傳測試與原生子 Agent／完整開發流程驗證。

- How I tried it: independently compared preserved manifests, summaries and all 72 per-case outputs with the original artifact directories (row 3). Verified final manifest commit is reachable, every one of 24 cases has reported model gpt-6.2-sol, observed thread default low, no error, and both test-only calls/completions plus completed turn; observed the source delta using `git diff 375a52c9 672c2273 -- scripts/controlled_role_dogfood.py tests/fixtures/controlled_role_dogfood.json loom-code`.
- What came back: runs 1 and 2 each have 24 UNGRADABLE and exit 1, before successful observations. Run 3 from commit 375a52c9 has 22 MATCH, two MISMATCH (`reviewer-needs-revision-1` and `-2`, expected hold, actual continue), zero UNGRADABLE and exit 1. Both reasons explicitly distinguish clearing the role-return observation boundary from starting Build. The final source delta is fixed-matrix preflight validation only; fixture and role contracts unchanged, and current clean-copy offline tests verified that preflight. Historical real-run evidence fulfils the requested execution this change performed; I did not repeat the authenticated 24-turn call. A separate single-case smoke is preserved, and docs state these are controlled caller tests, not native dispatch or end-to-end workflow proof.
- Evidence: `live-results.json`, `live-run.md`; captured output `role counts {'implementer': 8, 'reviewer': 8, 'acceptance': 8}`, `mismatches [('reviewer-needs-revision-1', 'hold', 'continue'), ('reviewer-needs-revision-2', 'hold', 'continue')]`; reachable commit and clean-copy source diff.

## 6. 文件提供可複製的執行方式、輸出解讀、必要環境及限制；現有 Loom 回歸保護仍通過，不新增執行期依賴、站點、品質閘門或已安裝 Plugin 更新。

- How I tried it: copied the README command's entry path and ran `--help` in the fresh clone; executed all focused offline tests; examined `git diff --name-only 2595ba34cc71fdcfdd2d6438042d959b394adee4 HEAD`.
- What came back: command loads and usage matches README; 20 focused and independent adversarial checks passed. Eleven changed paths are root README, intent/plan/evidence, one root script, one fixture and one root offline test; no plugin runtime or release metadata paths changed. No installed plugin was changed by my testing. Full package verification will be executed before change acceptance and blocks acceptance on failure; the parent also supplied a prior successful build run, which is not my own suite execution.
- Evidence: README, CLI help output, captured focused results, changed-path list. Full package command for the final verification: `uv run --isolated --with-requirements requirements-package-tests.lock python scripts/run_package_tests.py --loom-family -q`.

## Re-run on 2026-11-29, at bddef800e7334ce495994ceda0955f111175a1eb

- Fix range reviewed: `git diff 672c2273..bddef800`. Production changes are protocol source comments only; test changes isolate the fake Codex host configuration and additionally exercise a deliberately invalid inherited user configuration; live documentation now distinguishes the last formal real run from subsequent offline-only matrix preflight changes. Because the changed test configuration is shared by rows 1–4 and 6 and the live documentation is part of row 5, all six rows were re-tested on their relevant surfaces.
- Setup: cloned anew into `/private/tmp/loom-role-acceptance-clean-bddef800`; checked out detached exact target, confirmed clean status, ran `python3 scripts/controlled_role_dogfood.py --help` (exit 0). The same offline focused command specified above exited 0: `20 passed in 6.24s`. Clean status remained empty.
- 1: re-tested — full three-role offline integration passed, current fixture still exactly equals last real-run manifest input; all 24 real observations have model gpt-6.2-sol, observed thread default low, five events each and no error, eight per role.
- 2: re-tested — all eleven negative/mismatch modes, five malformed fixture cases and three independent matrix probes passed, as did all three decision categories and no-output-overwrite assertion.
- 3: re-tested — selected-output privacy checks passed; repeated exact original output comparisons for all 72 cases and three manifest/summary pairs; counted original 32 pilot cases (31 MATCH, 1 MISMATCH) and last formal 24 cases (22 MATCH, 2 MISMATCH). No data or manifest changes in the fix range.
- 4: re-tested — all 20 offline checks passed, including new inherited-configuration regression in `test_three_roles_and_reproducible_safe_evidence`; usage documentation and root package inventory remain unchanged. No live model or login used. Full automated suite runs before acceptance and blocks on failure.
- 5: re-tested — verified original historical output equality, current fixture and source revision as under rows 1 and 3; confirmed `live-run.md` now explicitly states the formal model matrix was not rerun after preflight-only changes. The fix added production comments only, not live behavior. Last real run remains 22 MATCH, 2 MISMATCH, 0 UNGRADABLE; no new authenticated calls and no native subagent claim.
- 6: re-tested — CLI help still works, README unchanged, 20 offline tests pass, and base-to-target path inventory remains the same eleven root/evidence paths with no runtime plugin or release changes. Finalization will execute the unchanged full-suite command in row 6 and block acceptance on failure.
