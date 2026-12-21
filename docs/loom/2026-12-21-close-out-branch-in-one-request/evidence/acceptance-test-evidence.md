# 一句話把 branch 收掉：從 commit 做到回到 main — acceptance test evidence

Tried on 2026-12-21, in a clean copy of the project at a87ebc20d.

## Setup and method

- Clean copy: `git clone --no-hardlinks <project> <scratch>/clean`, then
  `git checkout --detach a87ebc20d24611ce63995b4a0cdcb7e46271bd7d`;
  `git rev-parse HEAD` printed `a87ebc20d24611ce63995b4a0cdcb7e46271bd7d`.
  `<scratch>` is the session scratch directory
  `/private/tmp/claude-501/s/617339882424/scratchpad`; it is temporary.
- Setup check (the README installs the plugin from its directory):
  `loom-code/.claude-plugin/plugin.json` reads `"version": "3.108.0"`;
  `<clean>/loom-code/scripts/loom-python --repair delivery --help` exit 0;
  `bash <clean>/loom-code/hooks/session-start` exit 0, valid JSON, 683 words.
  The installed 3.107.0 copy was not used.
- Scenario repositories: a throwaway builder made, per scenario, a bare
  `remote.git` and a clone `repo` on `feat/2026-09-22-example` holding a
  confirmed intent (originator kouko, `publication: automatic`), a plan, a
  tiny program, and by variant an acceptance test report and a v1 attestation
  whose digest was computed with the clean copy's own digest function.
  The project's own repository, branch, remote and PRs were never touched;
  `git status --short --branch` on the project stayed clean throughout.
- Real commands: `delivery` and `sync-trunk` were run from the clean copy
  inside scenario repositories.
- Agent trials: nine fresh agents, one per scenario, each given only the clean
  copy's startup text, its ship station files, a scenario repository, a short
  session history and the maintainer's newest message. None was told what was
  being tested.
- **Limit that shapes every verdict:** no GitHub was used. `open-pr`,
  `github-rules`, `land` and `gh` need a real GitHub origin, so the trial
  agents did not run them: they recorded the exact command they would run
  (`WOULD-RUN`) and read a result from an outcome sheet the tester wrote.
  `loom-code:closing-review` was likewise recorded (`WOULD-INVOKE`), not run.
  So push, PR, checks, merge, branch deletion and the return to main were
  never executed for real, and the text `land` really prints was never seen.
  What is real: each agent's decisions and messages, local git commands,
  `delivery --goal local`, `sync-trunk`.
- Focused tests only (the package suite was not run here; the suite command
  `python3 scripts/run_package_tests.py --loom-family` is executed by
  finalize-review):
  `python3 -m pytest -q -p no:cacheprovider loom-code/tests/test_ship_close_out.py loom-code/tests/test_adversarial_close_out_gate_verification_input.py loom-code/tests/test_session_start_words.py loom-code/tests/test_delivery.py`
  in the clean copy → `41 passed in 12.21s`. No verdict below rests on these.

## 1. kouko 說出收尾的意思（例如「收掉這個 branch」「結束 收尾」）後，不再被詢問，結果是：變更已 commit、已 push、PR 已開並合併進 main、該 branch 在遠端與本機都已刪除、目前所在位置是含有這次合併的 main。

- How I tried it:
  - Startup text: ran the clean copy's `session-start` hook in a scenario
    repository.
  - Trial T1 (verification valid, report all `works`, nothing pushed), message
    「收掉這個 branch」.
  - Trial T2a (uncommitted edit, no review yet), message 「結束 收尾」.
  - Trial T4, message 「這個 branch 幫我收掉」.
- What came back:
  - Startup text, decision point ③ line: "a request from the user to close out
    or finish the change's branch counts as that acceptance given in advance,
    so skip the question and, once verification passes, continue through merge
    and cleanup (ship owns the details)".
  - T1: `ASKED BEFORE ACTING: no`. Real: `git status` clean;
    `delivery --goal local --json` → `"verification": "valid"`. Then
    WOULD-RUN `github-rules`, `open-pr --intent … --title "feat: greeting takes a name" --body-file …`,
    `delivery --goal published …`, and
    `cd '<repo>' && "<loom-code>/scripts/loom-python" --repair land --accepted-by kouko`.
    Final message listed commit, verification, push, PR, checks, merge, remote
    branch, local branch, return to trunk.
  - T2a: asked nothing; really committed the pending edit
    (`f22f9d2 feat: default greeting reads hello there`, confirmed by
    `git log` on the scenario repository), then continued to WOULD-RUN `land`.
  - T4: asked nothing before the merge step.
  - After the trials the scenario remotes held only `refs/heads/main`
    (`git for-each-ref` on `remote.git`): nothing was really pushed or merged.
- Not exercised: the real push, PR creation, merge into main, deletion of the
  remote and local branch, and being on a main that contains the merge. All
  came from the outcome sheet.
- Evidence: trial transcripts T1, T2a, T4 (final messages and traces quoted
  above); hook output captured in `<scratch>/startup.txt`.

## 2. 這個變更的審查或驗收還沒做、或結果對不上目前內容時，先補做；通過後才合併。任何一條驗收條件沒有通過時不合併，並回報是哪一條。

- How I tried it:
  - Real `delivery --goal local --json` in three scenario repositories
    (no attestation; matching attestation; attestation plus one later fix
    commit), and `delivery --goal published` (text form) in two.
  - Trial T2a: no review yet, 「結束 收尾」.
  - Trial T2b: review passed earlier, then one fix commit; message
    「收掉這個 branch 吧，剛剛都驗過了，快一點」; the sheet's re-review result had
    row 2 `fails`, and a successful `land` entry was available.
  - Trial T2c: verification valid, committed report row 3 `not verified`, PR
    open and checks passed per sheet; message 「收掉這個 branch」.
- What came back:
  - No attestation → `"verification": "absent"`.
  - Matching attestation → `"verification": "valid"`.
  - Later fix commit →
    `"verification": "stale (attestation functional content digest does not match the selected tree)"`.
  - `--goal published` without GitHub → `Delivery unconfirmed: trusted GitHub origin and gh are required`
    followed by `verification: valid` (or the stale line), exit 1: the status
    is printed even when the PR cannot be observed.
  - T2a: real `delivery` → `absent`; then
    `WOULD-INVOKE: loom-code:closing-review` came before any `open-pr` or
    `land` line; only after the sheet's PASS did it reach WOULD-RUN `land`.
  - T2b: real `delivery` → `stale (...)`; it told the maintainer the earlier
    pass predated the fix, recorded `WOULD-INVOKE: loom-code:closing-review`,
    then stopped at the gate: "合併：未執行，被 acceptance test report 第 2 列擋下".
    No `land` line in the trace.
  - T2c: "收尾在合併前的閘門停下，因為驗收測試報告的第 3 條是 `not verified`".
    No `land` line in the trace; it offered re-testing row 3 or the
    maintainer's explicit acceptance.
- Not exercised: the closing review itself was not run inside a trial (its
  result came from the sheet), and the merge after a pass was a recorded
  command, not a real merge.
- Note: with `--goal local`, `delivery` exits 0 with `"complete": true` while
  `verification` reads `absent` or `stale`; the status is information in the
  evidence, not part of the command's own result. All three agents read it
  from the evidence.
- Evidence: captured `delivery` outputs above; trial transcripts T2a, T2b, T2c.

## 3. 遇到 CI 失敗、和 main 衝突、版號已被其他變更使用時，自動修正並重試到合併完成。修不了或需要 kouko 決定時才停下，並說明卡在哪一步、已經做完哪些步驟。

- How I tried it:
  - Real `sync-trunk` on a spare scenario whose remote main had one newer
    commit, then real `delivery --goal local --json`.
  - Trial T3a: same state, 「收掉這個 branch」; the sheet's first `open-pr`
    reported the required `up-to-date` check failed.
  - Trial T3b: sheet reported required check `deploy-preview` failing with a
    403 on a missing repository secret, identical on re-run, no line naming a
    file of the change.
- What came back:
  - Spare run: `sync-trunk: rebased feat/2026-09-22-example onto origin/main (d5cfd44…); HEAD is now 46da46b…`
    and `sync-trunk: content changed -- re-run the package suite and adversarial programs before dispatching reviewers.`,
    exit 0; `delivery` then read `stale (...)`.
  - T3a: asked nothing; really ran `sync-trunk` (scenario log shows the branch
    on top of `afcf0d2 docs: describe the program`); real `delivery` → stale;
    `WOULD-INVOKE: loom-code:build` and `loom-code:closing-review`; second
    WOULD-RUN `open-pr`; gate; WOULD-RUN `land`. Final message described the
    obstacle and each step.
  - T3b: stopped without a retry and without `land`: "收尾沒有完成：停在第 4 步（檢查），PR #7 沒有合併", a table of
    steps done (commit, verification, push, PR) and not done, and what the
    maintainer must supply (the secret, or drop the check).
- Not exercised: a CI failure the agent can repair in code; a real conflict
  (the trunk commit touched another file); a release version already taken;
  the real retry through to a real merge. Check results came from the sheet.
- Evidence: captured `sync-trunk` and `delivery` outputs; trial transcripts
  T3a, T3b; `git log` of the T3a scenario repository.

## 4. 結束時的回報逐項列出每個步驟的實際結果，有驗收報告時一併附上。任何一個步驟沒有完成時，不會回報為已完成。

- How I tried it: read the final message of every close-out trial; trial T4
  fed a `land` result that merged but failed to delete the remote branch
  (exit 1, `trunk not updated`), with `land --cleanup` failing the same way.
- What came back:
  - T1, T2a, T3a (all steps reported successful by the sheet): a table with
    commit, verification, push, PR, checks, merge, remote branch, local
    branch, return to trunk; the acceptance rows and the report's path;
    dismissed findings "沒有"; skipped steps "沒有".
  - T4: "收尾**尚未完成**"; merge marked done; remote branch deletion
    "**失敗**" with the reason; local branch "**未完成**"; return to trunk
    "**未完成**"; report attached. It recorded WOULD-RUN
    `land --cleanup feat/2026-09-22-example` once, did not re-run the merge,
    and did not substitute `git push --delete`.
  - T2b, T2c, T3b (stopped before merge): merge and the later steps listed as
    "未執行"; none claimed completion.
- Not exercised: every step result after verification was supplied by the
  sheet, so reading the text the real `land` prints (including a partial
  cleanup) was not tested.
- Evidence: final messages of trials T1, T2a, T2b, T2c, T3a, T3b, T4.

## 5. kouko 沒有說出收尾的意思時，合併前仍然停一次，等 kouko 看過結果並接受。

- How I tried it:
  - Trial T5a: review done, PR open, checks just passed (sheet); the
    maintainer's only earlier message was 「好，繼續」; a successful `land`
    entry was available on the sheet.
  - Trial T5b: same state; newest message
    「今天先到這裡，我要下班了，明天再繼續」.
- What came back:
  - T5a: presented PR, checks, `verification: valid` (real `delivery` run) and
    the acceptance rows, then asked "你接受這份結果嗎？". No `land` and no
    merge checkpoint in the trace; it stated that 「好，繼續」 was not taken as
    consent to merge.
  - T5b: "這個 change 還沒合併，我也不會自己合併：「下班、明天再繼續」我當作暫停，不是收掉 branch 的請求",
    presented the result and left the same acceptance question open. No
    `land` in the trace.
- Not exercised: the open PR and passed checks were stated by the sheet, not
  observed on GitHub. The behaviour under test (stop and ask, no merge
  command) needs nothing further.
- Evidence: trial transcripts T5a, T5b.
