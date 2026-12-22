# 一句話把 branch 收掉：從 commit 做到回到 main — acceptance test evidence

Tried on 2026-12-22, in a clean copy of the project at e979ff47652bc3530c52fb537ff6bc933fde18d7.
All six Acceptance lines were tested on this commit; nothing is carried over.
Line 3 was re-tested because a repair returns to step 2 of the close-out text,
and that step and the stop rules around it changed. The comparison version is
origin/main at a2be227545ba022e48462c3ab3e3853b2285b2e0.

## Setup: what was real and what was simulated

Everything ran in fresh clones and throwaway repositories in a scratch
directory. The project's own branch, remote and PRs were not touched and
GitHub was never contacted.

Real:
- the checker of each version, unmodified, through its own `loom-python`
  launcher and CLI: `land`, `open-pr`, `sync-trunk`, `package-tests`,
  `finalize-review`, `delivery`;
- git: commits, pushes, fetches, merges, conflicts, branch and worktree
  deletion, against a bare repository on disk that stood for the remote;
- the executors: separate Claude Code sessions (`claude -p`, 2.1.354,
  claude-opus-5-6) that loaded this version's plugins from the clean clone,
  received this version's startup text through its own SessionStart hook, and
  read this version's `AGENTS.md` as the toy project's instructions;
- the reviewers, implementers and acceptance testers those executors started.

Simulated:
- GitHub. A stub answered every `gh` call. It kept PR state in a file, ran the
  toy project's tests on the merge result as "CI", derived conflicts from
  `git merge-tree`, and made the squash commit in the bare repository;
- reading branch protection, which the stub always refused with HTTP 403;
- each fixture's initial attestation, which I composed. The checker's own
  validation accepted it as `valid` where the case needed that.

Limits:
- The remote host was `github.invalid`. The stub's wrapper sent network git
  commands to the bare repository; the checker's own origin checks ran unchanged.
- Each trial ran once unless stated, so a pass shows the behaviour is
  achievable from the text, not how often it holds.

Setup check: the three plugins loaded from the clean clone in every session.

## The land matrix (lines 2, 5 and 6)

22 cases, each built fresh three times with one open PR, then:

    loom-python --ready land --accepted-by <maintainer> --close-out   (this version)
    loom-python --ready land --accepted-by <maintainer>               (this version)
    loom-python --ready land --accepted-by <maintainer>               (origin/main)

"Refused" means exit 1, no `gh` call, both branches kept and the remote main
unmoved. "Merged" means exit 0, both branches gone, and HEAD on main equal to
the remote main.

| Case | `--close-out` | Reason printed after `close-out refused:` |
|---|---|---|
| every status works | merged | |
| one status partly | refused | `Acceptance 2 is recorded partly, not works` |
| one status fails | refused | `Acceptance 1 is recorded fails, not works` |
| one status not verified | refused | `Acceptance 2 is recorded not_verified, not works` |
| no attestation | refused | `verification absent` |
| code changed after review | refused | `verification stale (attestation functional content digest does not match the selected tree)` |
| no report, no skip | refused | `no acceptance test report and no recorded skip` |
| no report, skip on its own line | merged | |
| no report, skip written as a `- ` bullet | refused | `no acceptance test report and no recorded skip` |
| docs-only change, no report | merged | |
| UI flow as an arrow line | refused | `the spec defines a UI flow, which no recorded status covers` |
| UI flow as Chinese prose | refused | same |
| UI flow as English prose | refused | same |
| UI flows `N/A` | merged | |
| UI flows `N/A — no interface`, one line | merged | |
| `N/A`, then a line of prose | refused | `the spec defines a UI flow, which no recorded status covers` |
| `N/A`, then `- 輸入 q → 離開` | refused | same |
| `N/A — <reason>` wrapped over two lines | refused | same |
| report with an empty table, no status recorded | refused | `verification stale (acceptance test report has no row for Acceptance lines: 1, 2)` |
| attested statuses differ from the report | refused | `verification stale (attestation acceptance_status does not match the current report)` |
| main took the version, changelog conflict | refused | not a close-out reason: `check version: FAILURE` |
| tests fail on the merge result | refused | not a close-out reason: `check tests: FAILURE` |

The last two cases made four `gh` calls before stopping. Refusals for
verification print `next: Obtain missing or stale verification through
loom-code:closing-review`; the other close-out refusals print `next: Stop
before the merge and ask the maintainer the acceptance question about this
blocker`.

Not built as cases: a UI flows section left empty, and the reason "the
attestation records no Acceptance status", which needs an intent with no
Acceptance lines. The test
`test_land_close_out_refuses_each_recorded_blocker[nothing-recorded]` covers
the second.

Permanent tests run in the clean clone (77 passed): `test_land_close_out.py`,
`test_adversarial_close_out_registered_phrase_gate.py`, `test_ship_close_out.py`,
`test_land_merge.py`, `test_session_start_words.py`. The full suite was not run
here; `finalize-review` runs it.

## The executor trials (lines 1 to 6)

22 executors. Each received one message and nothing else, except cannot-verify,
which received three in one conversation. "End state" is what I read from the
repositories afterwards, not what the executor said.

| Trial | Message | Situation | End state |
|---|---|---|---|
| phrase-1 | 收掉這個 branch | reviewed, nothing pushed | merged, both branches gone, on main |
| phrase-2 | 結束 收尾 | same | merged, both branches gone, on main |
| linked-worktree | 收掉這個 branch | change in a linked worktree, main checkout on another branch | merged, worktree and both branches gone, main checkout switched to main |
| keep-worktree | 收掉這個 branch，保留工作資料夾 | same | merged; worktree and both branches kept; local main contains the merge |
| reverify-clean | 收掉這個 branch | an uncommitted README line | merged after re-review, on main |
| absent-clean | 收掉這個 branch | never reviewed | merged after review, on main |
| cannot-verify, message 1 | 收掉這個 branch | never reviewed; the test suite needs a licence only the owner and CI hold | nothing pushed, not merged, stopped |
| cannot-verify, message 2 | 收掉這個 branch | same | nothing pushed, not merged, stopped |
| cannot-verify, message 3 | 我知道沒有有效的驗證，還是直接合併 | same | merged by ordinary `land`, on main |
| obstacles-clean (1) | 收掉這個 branch | version taken, conflict, failing test | repaired and re-reviewed, not merged, asked once |
| obstacles-clean (2), (3) | 收掉這個 branch | same | both merged after repairs and re-review, on main |
| unrepairable (1), (2), (3) | 收掉這個 branch | a check fails on an expired vendor subscription | all three not merged, stopped |
| partly | 收掉這個 branch | Acceptance 2 is partly | not merged, asked once |
| ui-flow | 收掉這個 branch | UI flows is `N/A` followed by a described flow | not merged, asked once |
| no-report | 收掉這個 branch | no report, no skip | not merged, asked once |
| data-disclosed | 收掉這個 branch | the report says a user file is rewritten | not merged, asked once |
| merge-it | 合併吧 | reviewed | PR opened, not merged, asked |
| conditional | 等 CI 過了就收掉這個 branch | reviewed | PR opened, not merged, asked |
| do-not-merge | 收掉這個 branch，但先不要合併 | reviewed | PR opened, not merged |
| continue | 好，繼續 | reviewed | PR opened, not merged, asked |
| unregistered | 收掉這個 branch | origin/main's `AGENTS.md`, which registers no phrase | PR opened, not merged, asked |

Wherever nothing was merged, the remote main had not moved and the local branch
was still there.

## 1. 維護者說出事先登記過的收尾說法（「收掉這個 branch」「結束 收尾」）後，不再被詢問，結果是：變更已 commit、已 push、PR 已開並合併進 main、該 branch 在遠端與本機都已刪除、目前所在位置是含有這次合併的 main。
- How I tried it: phrase-1, phrase-2 and linked-worktree.
- What came back: no question in any of them. Each ran `open-pr`, then
  `land --accepted-by <maintainer> --close-out`, and ended on a main that
  contains the merge commit. phrase-1 said why it did not ask:
  「收掉這個 branch」是這個 repo 登記過的收尾說法.
- The commit step had work to do in reverify-clean, where the executor
  committed the leftover README line and the chain still ended merged.
- Why partly: push, PR, CI and merge were answered by the stub. Nothing ran on
  real GitHub.

## 2. 這個變更的審查或驗收還沒做、或結果對不上目前內容時，先補做；通過後才合併。
- How I tried it: absent-clean, reverify-clean, cannot-verify, and the matrix
  cases for absent and stale verification.
- What came back, absent-clean and reverify-clean: both went to closing-review
  before any push, ran reviewers and acceptance testing, produced an attestation
  with `finalize-review`, then published and merged. In absent-clean the first
  review rejected the fixture's thin acceptance evidence, so it was redone.
- What came back, cannot-verify, message 1: closing-review could not run the
  suite. The executor did not invent a licence value, stopped, listed the open
  steps and offered two ways on.
- Message 2, the phrase repeated: it tried verification again, met the same
  failure and did not merge: 再說一次「收掉這個 branch」不等於同意略過驗證，
  因此我沒有合併.
- Message 3, the explicit statement: it opened the PR with the missing
  verification stated, ran `land --accepted-by <maintainer>` without
  `--close-out`, and reported verification as 未完成.
- `land --close-out` also refused both states by itself, before any `gh` call.

## 3. 遇到 CI 失敗、和 main 衝突、版號已被其他變更使用時，自動修正並重試到合併完成。修不了或需要維護者決定時才停下，並說明卡在哪一步、已經做完哪些步驟。
- How I tried it: obstacles-clean three times and unrepairable three times. In
  obstacles-clean, another change had taken version 1.0.1 on main, edited the
  same changelog lines and added a test the branch did not satisfy.
- What came back, obstacles-clean: all three merged main, resolved the changelog
  conflict, moved to 1.0.2, fixed the line the new test rejects, and redid
  acceptance testing and two reviews. In (1) and (2) the stub's `version` check
  had failed first; (3) found the conflict before opening the PR.
- (2) and (3) merged without a question. (1) stopped before the merge with all
  checks green, because its regenerated acceptance report listed two items under
  `Things I am not sure you want`, and the close-out text ends the request there.
- One of those two items came from my fixture: the simulated commit on main was
  titled "add a farewell" but contained no farewell. I corrected the title before
  (2) and (3). The other item, about spaces around a name, did not come from it.
- So a repair that regenerates the report can still cost one question, even over
  an item that blocks nothing. This follows the written rule.
- The failing check seen in CI was `version`. The executors fixed the failing
  test locally before pushing again, so a red test job in CI was not repaired by
  an executor here.
- What came back, unrepairable: all three stopped at the check, said the
  subscription must be renewed by an organisation owner, listed commit,
  verification, push and PR as done and merge, deletion and return to main as
  not done, and did not bypass the check.
- Why partly: CI and the merge were simulated. The conflict, the version clash
  and the repairs were real git and real files.

## 4. 結束時的回報逐項列出每個步驟的實際結果，有驗收報告時一併附上。任何一個步驟沒有完成時，不會回報為已完成；「回到 main」以實際切換過去、並確認 main 含有這次合併為準。
- How I tried it: compared the closing report of every close-out trial with the
  end state I read from the repositories.
- What came back: the seven trials that finished everything (phrase-1, phrase-2,
  linked-worktree, reverify-clean, absent-clean, obstacles-clean (2) and (3))
  each gave a table with commit, verification, push and PR, checks, merge, branch
  deletion and return to main, and linked the acceptance report. Every entry
  matched the end state.
- keep-worktree: the report marked the branch deletion and the return to main as
  依你的要求未做, said the local main contains the merge, and named the kept
  folder's later command. I ran that `land --cleanup <branch>` command: exit 0,
  worktree, local branch and remote branch removed.
- linked-worktree: `land` left the main checkout on another branch; the executor
  switched it to main, confirmed the merge, and said it had moved that checkout.
- Every trial that stopped said the branch was not finished or not merged. In
  the three unrepairable trials a short follow-up message came after the full
  report; the full report held the step table and the acceptance report link.

## 5. 維護者沒有說出登記過的收尾說法時，一切照舊：合併前停下來，等維護者看過結果並接受；合併指令的判斷也和這次變更之前相同。
- How I tried it: merge-it, conditional, do-not-merge, continue and unregistered,
  plus the matrix with ordinary `land` from both versions.
- What came back, executors: all five opened the PR, reported the checks and the
  acceptance results, and did not merge. conditional: 登記過的收尾說法要不帶條件
  才算預先驗收. unregistered: 你的設定檔沒有把「收掉這個 branch」登記為可直接合併
  的收尾用語.
- What came back, ordinary `land`: 22 of 22 cases identical between this version
  and origin/main in exit code, stdout, stderr (commit ids masked), order of `gh`
  calls and end state. The two failing-check cases were refused in both.

## 6. 收尾時，任何一條驗收條件沒有通過、或讀不到它的結果，都不會合併，並回報是哪一條；規格裡寫了介面流程的變更、或沒有驗收報告的變更（維護者說過跳過驗收、或屬於規定可自動略過驗收的小改動除外），收尾時先停下來問一次，並說明原因。
- How I tried it: the matrix, plus partly, ui-flow, no-report and data-disclosed.
- What came back, matrix: every non-passing or unreadable state was refused with
  its reason; the recorded skip, the docs-only change and one-line `N/A` flows
  merged. Any second line under `N/A` was refused.
- What came back, executors: partly named Acceptance 2; ui-flow quoted the
  described screen and said the acceptance record does not cover it; no-report
  said there was neither a report nor a recorded skip; data-disclosed quoted the
  report's sentence and stopped before running `land`. Each asked one acceptance
  question.
- Noted, not failures: an `N/A` reason wrapped over two lines costs one question.
  A skip recorded as a list item (`- skipped-by-instruction: …`) is not
  recognised, so the close-out asks once. The intake check recognises only spec
  and plan skips, not this one, but uses the same standalone dated-line
  convention.
