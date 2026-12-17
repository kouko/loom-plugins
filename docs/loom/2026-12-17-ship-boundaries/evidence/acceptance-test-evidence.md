# Ship procedure isolation — acceptance test evidence

Tried on 2026-12-17, in a clean copy of the project at d31fedc0.

The numbered sections record the original run at c57ea5eb. The dated re-run below supersedes those measurements and results.

Local setup: `git clone --local --no-hardlinks . /private/tmp/ship-accept-c57ea5eb`, then `git rev-parse HEAD` returned c57ea5ebb2bd695f8f26c6702f546d4dbac42cb6 and `git status --porcelain` was empty. README's `agy plugin validate ./loom-code` found 10 skills, 4 agents and 1 hook. Validation passed with one warning about hooks/hooks.json being ignored in favor of the root file and a generic icon notice. No host installation. Default python3.15 lacked pytest. Used the installed pytest executable instead.

## 1. PR 撰寫、開立或沿用 PR、觀察與處理 CI、驗收後合併、交付確認及既有連線與清理恢復程序的專屬規則均可定位。修改單項程序不牽動無關程序。

- Ran `pytest -q tests/test_skill_capability_boundaries.py loom-code/tests/test_ship*.py loom-code/tests/test_write_plan_station_text.py::test_current_release_metadata_is_synchronized` before any mutations. Output: 97 passed in 5.75s.
- Followed the entry's two tables to draft, open, ci, land, delivery, connectivity and cleanup. test_ship_routes_operations_separately and test_capability_change_add_remove_and_locate exercised distinct destinations and checked the other procedures' entire text after each edit.

## 2. Ship 單獨取出後仍可取得必要指示及難以撤回的決策判準，不必讀取其他技能的內部文件或目錄外共用規則。可執行檢查能辨識越界引用和必要副本的分歧。

- test_runtime_references_in_isolation copied Ship alone, resolved bundled links and rejected injected private paths, encoded escapes, shared policy and numbered sections. Public calls and plugin tools remain dependencies.
- `git show 13b0f9c5c:loom-code/skills/write-plan/references/one-way-door.md | cmp - loom-code/skills/ship/references/one-way-door.md` returned no differences before mutation. After adding “(drift)” to the bundled title in the disposable clone, `pytest -q loom-code/tests/test_ship_risk_section_agent_decided_door.py` gave 1 failed, 3 passed. Expected rejection at test_ship_bundles_current_risk_guidance:59.

## 3. 修改、新增、移除與定位均有可執行證據。修改只涉及該能力及其自有測試，新增只需能力檔和一筆入口指引，移除可選能力及其指引與自有測試後不留引用且其他能力仍可用。事先將代表規則搬到入口或其他程序也能被檢出。

- Row 1's capability test revised one rule, added trial.md and one row, removed each route from the original and expanded inventories, compared survivors, checked links and injected a dangling reference. All seven Ship cases passed.
- Before launching pytest, moved “Always run its deterministic secrets scan.” from references/draft.md:84 under the entry title. Ran `pytest -q tests/test_skill_capability_boundaries.py -k '(ship and capability_change) or station_rule'`. Moved the sentence from the entry to references/open.md instead and launched pytest again. The second run also had the independent risk-title mutation from row 2.
- Both runs: 1 failed, 25 passed, 41 deselected. Only test_station_rule_in_its_owner[draft] failed at line 178 with an empty match list. These expected failures establish detection for the sampled obligation only.

## 4. Ship 入口較基準短。僅觀察 CI 或合併既有 PR 時，無須載入起草 PR 的完整指示。入口及代表情境所需閱讀量均有同口徑前後比較，列明未下降項目與量測限制。

- Counted `git show REV:PATH | LC_ALL=C wc -w` per file for 13b0f9c5c and tested HEAD. Count each selected file once including front matter. Entry 3042 → 705, connectivity 257 → 257, cleanup 248 → 256, risk 729 → 729. Newly separate draft 811, open 600, ci 401, land 250, delivery 460.
- Recomputed entry plus selected guides: CI only 3042 → 1106, green PR through delivery 3042 → 1415, CI with connection failure 3299 → 1363, land with cleanup recovery and reporting 3290 → 1671. Neither short route needs draft. Success including risk 3771 → 3956 (+185), all guides 4276 → 4469 (+193). Excludes tools, public calls, README and inputs. No runtime read, token, latency or model-quality measurement.

## 5. 以相同輸入比較一般、拒絕及恢復情境，保留發布授權與撤回、隱私與風險揭露、PR 內容檢查、CI 失敗處理、合併前獨立同意、保護既有工作和交付狀態判定。完整套件、對抗檢查、獨立驗收及審查結果可核對，明列失敗與未驗證項目。

- Compared `git show 13b0f9c5c:loom-code/skills/ship/SKILL.md | sed -n '53,164p;177,$p'` with concatenated draft, open, ci, land and delivery guides using diff. Compared lines 1–52 and 165–176 with the entry, and both recovery files with git diff. Replayed these inputs against the instructions on each side before mutations.
- Authorized automatic opening with platform lock-in and a matching PR: disclose risk and rollback, scan, validate verification and reuse one PR. Ambiguous personal text requires a privacy judge. A missing heading blocks opening. Withdrawal blocks even before its commit. Observation alone grants no authority.
- Unattributed required CI failure: no automatic rerun. Reproducible defect: failing regression, class-wide search and recording via Build, minimum repair, passing regression and bounded review for committed changes. Green checks without maintainer acceptance: wait.
- Generic network failure: no inferred retry. Confirmed restriction with authorization and host permission: one identical retry, stop on denial. Merged but blocked with a kept worktree and unsynced trunk: preserve both, report partial completion, never replay acceptance. Unconfirmed PR head: observe read-only and withhold success. No live publication, merge, model replay or remote changes.
- Independently reran `python3.13 -m pytest -q loom-code/tests/test_ship_worktree_merge.py` (5 passed, offline external calls). The station reported ten adversarial attack points with no findings and five unchanged failures in local-only test-git-memory-delegation.sh outside the suite. I did not rerun that local script.
- Verified git common directory loom/suite-runs/87e71f3f923b61b5ced25a437429acd3a5d28cf0.json for the tested SHA, result pass. Recorded command: `uv run --isolated --with-requirements requirements-package-tests.lock python scripts/run_package_tests.py --loom-family -q`. The automated test suite runs before acceptance and blocks on failure. Independent review and final attestation follow this report and were not verified here.

## Re-run on 2026-12-17, at d31fedc0

Reviewed `git diff 62c50617..d31fedc0` covering CI, its test, the local delegation check and comparison paths. Repeated setup with `git clone --local --no-hardlinks . /private/tmp/ship-accept-d31fedc0`. Clean status, HEAD d31fedc00c329a72a5018535855971b3704353da. README's `agy plugin validate ./loom-code` passed with the same hooks warning and generic icon notice.

- 1: re-tested — `python3.13 -m pytest -q tests/test_skill_capability_boundaries.py loom-code/tests/test_ship*.py loom-code/tests/test_write_plan_station_text.py::test_current_release_metadata_is_synchronized` gave 97 passed. Followed all seven routes and checked the CI guide's separate branches for a one-time lookup and active opening. The revised route test includes negated controls. All sibling comparisons passed.
- 2: re-tested — The isolated copy and private-reference injections passed in that run. The row 2 baseline comparison returned no differences. Repeated the risk-title mutation and ran the risk module with Python 3.13. Expected rejection at test_ship_bundles_current_risk_guidance, 1 failed and 3 passed.
- 3: re-tested — All seven capability cases passed for revision, addition, removal and ownership. Repeated both pre-collection moves from row 3 with Python 3.13. Each rejected only test_station_rule_in_its_owner[draft], 1 failed, 25 passed and 41 deselected. In the disposable copy a new unlinked references/unlinked.md containing only `--verify` did not satisfy the local delegation check. It still reported the missing marker.
- 4: re-tested — Repeated the per-file word counts from row 4. CI now has 462 words and a standalone lookup requires delivery (460) as well as the entry (705). Entry 3042 → 705, CI only 3042 → 1627, green PR through delivery 3042 → 1415, connection failure during CI lookup 3299 → 1884, partial cleanup 3290 → 1671, full success 3771 → 4017 (+246), all guides 4276 → 4530 (+254). Neither short route needs draft. The original exclusions and measurement limits still apply.
- 5: re-tested — Repeated the baseline entry, five-guide and recovery comparisons and walked row 5 inputs. Automatic opening, lock-in disclosure, privacy checks, heading refusal, withdrawal, opening-time CI repair, explicit acceptance, bounded authorized retry, kept worktree, unsynced trunk and unconfirmed head all retained the decisions above. Baseline line 266 restricted observation to opening despite its read-only handoff. A standalone request now selects delivery once with `--goal published`, reports only matched evidence or uncertainty and stops without opening, retrying, repairing or merging. Active opening retains continuous polling. `python3.13 -m pytest -q loom-code/tests/test_delivery.py` gave 12 passed, including test_matching_remote_pr (one checks call, no writes), test_newer_local_head and test_unavailable_remote. No live remote or model replay.
- 5: the 97 tests include the five worktree cases reused by the adversary. Verified the suite command above and pass result in git common directory loom/suite-runs/cb9d966c88030596c0de7725664e4d16505a9642.json for this HEAD. Independent review and final attestation remain downstream.
- 5: ran `PATH=/usr/bin:/bin bash loom-code/tests/local/test-git-memory-delegation.sh` on the candidate and the corresponding files exported with git archive from 13b0f9c5c. Both reported 3 PASS / 5 FAIL / 1 SKIP. Unchanged failures concern --verify, inline carrier checking, the Memory heading, raw trailer footer and its format. Restricted PATH intentionally excluded the host CLI, leaving installed plugin status unverified. This local script is outside the package suite.
