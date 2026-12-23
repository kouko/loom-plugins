# Keep the open-pr identity re-check in one place — acceptance test evidence

Tried on 2026-12-23, in a clean copy of the project at b7648ef4c.

Setup: `git clone --no-hardlinks` of the worktree, checked out at
`b7648ef4c9ace6353edba26eefca9ec3f9866122`, `git status --short` empty.
"Old" means `origin/main` at `63debcf91`. No GitHub contact and no real push:
every external command went to the fake in `loom-code/tests/test_loom_publish.py`.
In the clean copy `python3 loom-code/scripts/loom_checker.py open-pr --help`
loaded and printed its usage.

Test command, `<file>` varying:
`env -u FORCE_COLOR -u CLAUDE_CODE_SESSION_ID uv run --isolated --with-requirements requirements-package-tests.lock python -m pytest <file> -q`

## 1. 開 PR 的函式不再各自重複寫「本機 commit、origin、遠端分支是否改變」的比對；這些比對的規則在 `publish.py` 裡各只有一處定義。
- How I tried it: searched old and new `publish.py` for `"HEAD") != head`, `!= origin_url`, `_publish_origin_state`, `ls-remote` and `!= [head]`, and read the function.
- What came back, counting comparisons inside `_cmd_publish_trusted`:

  | Comparison | Old | New |
  |---|---|---|
  | HEAD | 6 | 1 (line 852, `head_moved`) |
  | origin | 7 | 1 (line 858, `origin_changed`) |
  | remote branch | 5 | 1 (line 870, `remote_moved`) |

- Evidence: every phase now calls those three functions. The initial `ls-remote` (line 916) remains: it reads the starting state to decide whether a push is needed.
- Limit: `observe_delivery` (lines 390, 453, 493, 494) and the read-only `_delivery_stop` (lines 556, 562, 567) in the same file still have their own HEAD and origin comparisons, unchanged. The intent puts the observe-only delivery code out of scope.

## 2. 開 PR 時，檢查的時機和順序、對外執行的指令、錯誤訊息和結束代碼都和修改前相同。
- How I tried it: a scratch script loaded old and new `publish.py` side by side and ran both through creating a PR, updating a ready PR, and updating a draft PR then marking it ready. It recorded, in order, every HEAD read, origin read and external command. Before each recorded event it injected one change: HEAD moved, pushurl added, origin URL changed, remote branch moved, external command failing, or external command raising a timeout (the last two only at external commands). It compared exit code, stdout, stderr and the ordered trace. The random temporary body-file path was masked.
- What came back: `scenarios=305 differences=0`. Undisturbed runs: rc=0 with 19, 19 and 23 recorded events, identical in old and new.
- Evidence: the outcomes included a HEAD and an origin refusal before push, before PR creation, after PR creation, after PR update and after PR readiness, plus every remote-branch refusal, for example:

  ```text
  rc=1 BLOCK publish.preconditions: live HEAD moved before push
  rc=1 BLOCK publish.preconditions: origin branch does not resolve to the selected HEAD after push
  rc=1 BLOCK publish.preconditions: PR target identity changed after PR creation: origin URL changed
  rc=1 BLOCK publish.preconditions: remote branch moved after PR readiness
  ```

- Limit: verification status and change identity were stubbed, as in the project's own tests. Nothing ran against real GitHub.

## 3. 更新既有 PR 之後，如果 origin 被改掉，指令會拒絕並說明原因；拿掉這項檢查時，會有測試失敗。
- How I tried it: the runs in section 2 changed origin right after the PR update. Then, in a second disposable clone, I replaced one after-write check at a time with `0` and ran `loom-code/tests/test_loom_publish.py -q -k revalidates`.
- What came back for the refusal: rc=1 with `PR target identity changed after PR update: origin URL changed`, and, for an added pushurl, the same prefix followed by `origin redirection, transport, remote executable, pushurl, ... configuration must be removed`.
- What came back for the removal:

  ```text
  REMOVED origin_changed("after PR update") -> pytest exit 1
      FAILED loom-code/tests/test_loom_publish.py::test_publish_revalidates_head_remote_and_identity_after_existing_pr_update
      1 failed, 4 passed, 76 deselected
  ```

- Evidence: the other eight after-write checks (HEAD, origin and remote after creation, update and readiness) were removed one at a time too; each removal made one test fail. The clone's `publish.py` was restored afterwards.

## 4. 既有的開 PR 測試不修改預期結果，全部通過。
- How I tried it: read the test diff; ran the new test file; ran the old test file, copied from `63debcf91`, against the new code; ran the other test files that mention open-pr.
- What came back: new file `81 passed`; old file on new code `81 passed`; the related files below, together with the version test, `178 passed`.
- Evidence: the diff adds one fake flag, one table row and a header comment, and renames one test to include "identity". No existing expectation changed.
- Related files: `test_ship_connectivity_recovery.py`, `test_delivery.py`, `test_delivery_stop.py`, `test_loom_checker_cli.py`, `test_ship_station_text.py`, `test_loom_python_runtime.py`, `test_loom_checker_modules.py`, `test_adversarial_blocked_publish_routes.py`, `test_write_plan_station_text.py`, all in `loom-code/tests/`.

## 5. `publish.py` 的總行數比修改前少。
- How I tried it: `git show 63debcf91:<publish.py> | wc -l` and `wc -l <publish.py>`.
- What came back: 1105 before, 1041 after.
- Evidence: 64 fewer lines.

## 6. 完整測試通過。
- How I tried it: ran only the tests covering this change, listed in section 4, plus `python3 scripts/sync_codex_manifests.py --all --check` for the version bump. I did not run the full suite.
- What came back: `81 passed`, `178 passed`, manifest check exit 0.
- Suite command: `uv run --isolated --with-requirements requirements-package-tests.lock python scripts/run_package_tests.py --loom-family -q`. `finalize-review` requires it before the change is accepted.
- Recorded run, not mine: `.git/loom/suite-runs/260d1d19b9176c7fc4b6c652cd5f5f04fbecccf9.json` states `"result": "pass"` for this command at head `b7648ef4c`, ran at 2026-12-23T03:07:20Z. I read the record but did not verify its signature; the verdict does not rest on it.
