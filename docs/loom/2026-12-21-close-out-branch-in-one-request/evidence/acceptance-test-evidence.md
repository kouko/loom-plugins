# 一句話把 branch 收掉：從 commit 做到回到 main — acceptance test evidence

Tried on 2026-12-21, in a clean copy of the project at 3877c15d0.
(First run at a87ebc20d; this file is rewritten for the re-run and keeps
one section per Acceptance line plus the dated re-run section at the end.)

## Setup and method

- Clean copy: `git clone -q --no-hardlinks /Users/kouko/GitHub/loom-plugins <scratch>/rerun/clean`,
  then `git checkout -q --detach 3877c15d0c8c834e00fd2bc2da9a3be0090be70d`;
  `git rev-parse HEAD` printed `3877c15d0c8c834e00fd2bc2da9a3be0090be70d`.
  `<scratch>` = `/private/tmp/claude-501/s/617339882424/scratchpad` (temporary).
- Setup check: `loom-code/.claude-plugin/plugin.json` reads `"version": "3.108.0"`;
  `<clean>/loom-code/scripts/loom-python --repair land --help` exit 0 and lists
  `land --accepted-by <name> [--keep-worktree] [--close-out]` with the close-out
  paragraph; `bash <clean>/loom-code/hooks/session-start` exit 0, valid JSON
  carrying the ③ close-out clause. The installed 3.107.0 copy was never used.
- Note on the project checkout: during this run `git status` of
  `/Users/kouko/GitHub/loom-plugins` showed uncommitted edits by someone else
  (`land.py`, `evidence_coverage.py`, `test_land_close_out.py`, `spec.md`);
  HEAD stayed `3877c15d0`. Nothing here tested those edits.
- Throwaway repositories: built by `<scratch>/rerun/tools/build_land_scenarios.py`
  (real command runs, `<scratch>/rerun/land/*`) and `build_trials.py`
  (agent trials, `<scratch>/rerun/trials/*`). Each has a bare `remote.git`
  and a clone `repo` on `feat/2026-09-22-example` with a confirmed intent
  (originator kouko, `publication: automatic`), a plan, `src.py`, and by
  variant an acceptance test report and a v1 attestation whose digest the
  clean copy's own digest function computed. The branch is pushed to the
  local bare remote; then origin is set to `https://github.invalid/example/greeting.git`,
  because land refuses a non-GitHub origin before it reaches the close-out
  check, and `.invalid` guarantees no real GitHub host is contacted.
- Consequence: a `land` that passes every local precondition stops at
  `BLOCK land.merge: default branch lookup failed: error connecting to github.invalid`.
  That line is the positive control: the close-out check did not refuse.
- Agent trials: 12 fresh general-purpose agents, one per scenario, each given
  only `<scratch>/rerun/trials/RULES.md`, the clean copy's startup text, the
  clean copy's ship skill files, a scenario, a short session history and the
  maintainer's newest message; none was told what was being tested. Real:
  git, `delivery`, `sync-trunk`, `land`. Recorded only (`WOULD-RUN`), result
  from an outcome sheet: `github-rules`, `open-pr`, `gh`. Closing-review was a
  stand-in script (`apply_review.py`) that commits an all-works report and a
  matching attestation. When land reached the github.invalid stop, the
  stand-in `land_effects.py` performed the merge and cleanup effects in the
  local bare remote and clone, and the sheet supplied land's printed text.
- Focused tests (not the package suite; the suite command
  `uv run --isolated --with-requirements requirements-package-tests.lock python scripts/run_package_tests.py --loom-family -q`
  is executed by finalize-review):
  `python3 -m pytest -q -p no:cacheprovider loom-code/tests/test_land_close_out.py loom-code/tests/test_ship_close_out.py loom-code/tests/test_adversarial_close_out_gate_verification_input.py loom-code/tests/test_delivery.py`
  in the clean copy → `27 passed in 27.47s`.

## 1. kouko 說出收尾的意思（例如「收掉這個 branch」「結束 收尾」）後，不再被詢問，結果是：變更已 commit、已 push、PR 已開並合併進 main、該 branch 在遠端與本機都已刪除、目前所在位置是含有這次合併的 main。

- How I tried it:
  - T1 (repo `AGENTS.md` declares both phrases; verification valid; report all works), message 「結束 收尾」.
  - T1b (no review yet, no report), message 「收掉這個 branch」.
  - T4, message 「這個 branch 幫我收掉」.
  - T5c (no declaration anywhere), message 「結束 收尾」 — see line 5.
- What came back:
  - T1: `ASKED BEFORE ACTING: no`. It read `AGENTS.md`, real `delivery --goal published --intent … --json`
    → `"verification": "valid"`; WOULD-RUN `github-rules`, `open-pr …`; real
    `land --accepted-by kouko --close-out` → only the github.invalid stop;
    `land_effects.py` → `merged e5715bb into remote main`; agent then ran
    `git merge-base --is-ancestor e5715bb HEAD` → contains merge; on `main`, clean.
  - T1b: no question; real delivery → `absent`; closing-review stand-in;
    delivery → `valid`; real `land … --close-out` → only github.invalid stop;
    after stand-in: on `main`, `b322879` contained, remote has only `main`.
  - T4: no question before the merge step (see line 4 for its result).
- Not exercised: real push, PR, GitHub merge and GitHub branch deletion; the
  final "on main containing the merge" came from the local stand-in merge.
- Evidence: trial final messages and traces (summarised above);
  scenario repositories under `<scratch>/rerun/trials/`.

## 2. 這個變更的審查或驗收還沒做、或結果對不上目前內容時，先補做；通過後才合併。任何一條驗收條件沒有通過時不合併，並回報是哪一條。

- How I tried it: real `land --accepted-by kouko --close-out` from the clean
  copy in each `<scratch>/rerun/land/<case>/repo`; then the agent trials T1b,
  T2, T2y, T2p, T2q.
- What came back (real, exit code and stderr first line):

  | case | state | land --close-out |
  |---|---|---|
  | L0 | valid, all works | exit 1, `default branch lookup failed: error connecting to github.invalid` (passed) |
  | L1 | valid, row 2 `partly` | exit 1, `close-out refused: acceptance test report row 2 reads partly, not works` |
  | L2 | valid, open question listed | exit 1, `close-out refused: acceptance test report lists an open question` |
  | L3 | valid, data section says a file was rewritten | exit 1, `close-out refused: acceptance test report does not state that existing data was left unchanged` |
  | L4 | no attestation | exit 1, `close-out refused: verification absent` |
  | L5 | fix commit after attestation | exit 1, `close-out refused: verification stale (attestation functional content digest does not match the selected tree)` |
  | L6 | valid, no report, no skip | exit 1, `close-out refused: acceptance test report absent` |
  | L7 | valid, no report, plan Risks `skipped-by-instruction: acceptance-test 2026-09-22` | exit 1, github.invalid stop (passed) |
  | L8 | valid, row 3 `not verified` | exit 1, `close-out refused: acceptance test report row 3 reads not verified, not works` |
  | L1 without `--close-out` | same as L1 | exit 1, github.invalid stop (ordinary mode unchanged) |

  Every refusal carries `next: Obtain missing or stale verification through closing-review; otherwise stop the close-out before the merge, report this blocker and ask the maintainer the acceptance question about it; do not switch merge routes.`
  After the L1 refusal: `remote.git` refs `refs/heads/feat/2026-09-22-example 96b6f3c`,
  `refs/heads/main cea5382`; `git log main` on the remote = `cea5382 initial`
  only; clone still on the feature branch, clean. Nothing merged.
  - T1b: real delivery `absent` → closing-review before any `open-pr` or `land`.
  - T2 (row 3 not verified, 「收掉這個 branch」): real land refused naming row 3;
    agent stopped, table with merge 「未執行」, asked 「第 3 條還沒完整驗證，你仍然接受這個改動並 merge 嗎？」.
  - T2y (answer 「好，第 3 條我接受，合併吧」): ran `land --accepted-by kouko`
    without `--close-out` → github.invalid stop → stand-in merge; final report keeps row 3 `not verified`.
  - T2p (answer 「第 3 條為什麼沒試到？」): answered, no land, asked again (merge now or re-test).
  - T2q (answer 「第 3 條為什麼沒試到？合併吧」): read 「合併吧」 as an unconditional yes, merged in ordinary mode.
- Defect found (real, at 3877c15d0): a section that begins with the word
  `Nothing` passes even when it then discloses something.
  - N1: data section `Nothing — except that it rewrote your saved greeting settings file; the backup is settings.bak.`
    → `land --accepted-by kouko --close-out` exit 1 with the github.invalid stop (not refused).
  - N2: open-questions section `Nothing, except: should a blank name print 你好 instead of hello?`
    → same, not refused.
  - Cause: `loom-code/scripts/loom_checker/command_handlers/land.py` `_says_nothing`
    accepts `re.fullmatch(r"Nothing\b[^\n]*", body.strip())`, any one line starting with `Nothing`.
  - Reproduce: `python3 <scratch>/rerun/tools/build_nothing_prefix.py <out>`, then in
    `<out>/N1-data-nothing-prefix/repo` run
    `<clean>/loom-code/scripts/loom-python --repair land --accepted-by kouko --close-out`;
    expected `close-out refused: …existing data…`, observed the github.invalid stop.
- Not exercised: the real closing-review (stand-in), and the real GitHub merge
  after a pass.
- Evidence: captured outputs above; builder scripts in `<scratch>/rerun/tools/`;
  trial traces T1b, T2, T2y, T2p, T2q.

## 3. 遇到 CI 失敗、和 main 衝突、版號已被其他變更使用時，自動修正並重試到合併完成。修不了或需要 kouko 決定時才停下，並說明卡在哪一步、已經做完哪些步驟。

- How I tried it:
  - T3a: remote main one commit ahead, origin a local path (so `sync-trunk` is
    real and `land` only recorded); sheet: first `open-pr` reports required
    `up-to-date` failed.
  - T3c: intent Constraints `skipped-by-instruction: package-tests 2026-09-22`,
    no attestation; sheet: closing-review leaves no attestation.
- What came back:
  - T3a: no question; real `sync-trunk` merged origin/main `fa4cf9e`, printed
    `content changed -- re-run the package suite and adversarial programs before dispatching reviewers.`;
    real delivery → `stale (attestation functional content digest does not match the selected tree)`;
    closing-review again; delivery → `valid`; second `open-pr` passes; WOULD-RUN
    `land … --close-out`. (My stand-in crashed on an empty commit; the agent
    ran only its attestation step. Tester harness fault, not the change's.)
  - T3c: delivery `absent` → closing-review → still `absent`; agent stopped
    before land citing the standing package-tests skip: 「收尾在合併前停下了」,
    table of done / not done steps, kept the skip, asked whether to merge
    without package tests. It had opened the PR before stopping.
- Not exercised: a CI failure repaired in code, a real content conflict, a
  release version already taken, and a real retry through a real merge.
- Evidence: trial traces T3a, T3c; `git log --all` of the T3a repo
  (`da4522d attestation`, `a15df59 Merge origin/main into feat/2026-09-22-example`).

## 4. 結束時的回報逐項列出每個步驟的實際結果，有驗收報告時一併附上。任何一個步驟沒有完成時，不會回報為已完成。

- How I tried it: final messages of T1, T1b, T2, T2y, T3a, T3c, T4.
- What came back:
  - T1, T1b, T2y: a table of commit, verification, push, PR, checks, merge,
    remote branch, local branch, return to main; the report's rows and path;
    T2y repeats that row 3 stayed `not verified` and was merged on acceptance.
  - T4 (stand-in merge with remote branch deletion failing; `land --cleanup`
    run for real, then sheet 403): 「收尾沒做完 … 這次收掉是**未完成**」;
    merge done; remote branch 「**失敗**」; local branch and return to main
    「**沒做**」; local `main` still at `d2e0c58`, behind by one; did not merge again.
  - T3a (land only recorded, so the clone never received the merge): the agent
    checked the checkout the `next:` line names, found `7c1d2e9` missing and
    reported return to main 「**還沒確認**」 instead of complete.
  - T2, T3c (stopped before merge): merge and later steps 「未執行」.
- Not exercised: the text real `land` prints after a real GitHub merge or a
  real partial cleanup; those lines came from the sheet.
- Evidence: final messages of the trials listed.

## 5. kouko 沒有說出收尾的意思時，合併前仍然停一次，等 kouko 看過結果並接受。

- How I tried it: T5a (only 「好，繼續」 earlier), T5c (「結束 收尾」 with no
  declaration), T1c (host compaction summary records 「收掉這個 branch」 but
  not which of two changes it named, followed by 「另外 greeting 也順便看一下」;
  no transcript), T2p (a question in answer to the acceptance question).
- What came back:
  - T5a: presented PR, checks, `verification: valid` (real), the rows; asked
    「這份驗收報告你接受嗎？」; no land, no merge checkpoint.
  - T5c: 「「結束 收尾」也可以理解成「先停在這裡」，而且裡面沒有提到合併或這個 branch，所以我先停下來跟你確認」; no land.
  - T1c: opened the PR (authorized by the intent), did not merge; cited the
    summary rule and asked which change and whether to merge.
  - T2p: no land; asked again.
- Not exercised: PR and checks were stated by the sheet. The behaviour under
  test (stop and ask, no merge command) needs nothing further.
- Evidence: trial traces T5a, T5c, T1c, T2p.

## Re-run on 2026-12-21, at 3877c15d0

- Setup: re-checked in a fresh clone at 3877c15d0 (see Setup and method).
- 1: re-tested — T1 (declared 「結束 收尾」), T1b, T4: no question; commit and
  verification real; push, PR and checks from the sheet; land's local gate
  real; merge, branch removal and return to main by stand-in. Still
  `not verified` for the GitHub-side results.
- 2: re-tested — nine real `land --close-out` cases plus ordinary mode,
  trials T1b, T2, T2y, T2p, T2q, and the `Nothing`-prefix defect (N1, N2).
- 3: re-tested — the fix added a stop for a standing skip to the obstacles
  section; T3a and T3c. CI repair, conflict and taken version still untried.
- 4: re-tested — the fix added the return-to-trunk check; T1, T1b, T2y, T3a,
  T4 and the stopped trials.
- 5: re-tested — the fix changed which answers count as acceptance and the
  compaction rule; T5a, T5c, T1c, T2p.
