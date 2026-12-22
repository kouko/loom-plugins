# 一句話把 branch 收掉：從 commit 做到回到 main — acceptance test evidence

Tried on 2026-12-22, in a clean copy of the project at 32df207a (lines 1, 2,
3, 4, 6 and 7 re-tested; line 5 carried over, with ordinary land re-run). The
intent was reconfirmed at 14f13fc44 (Acceptance 4 gained the return-to-trunk
clause and Acceptance 7 is new) and recommitted at 1867c1824 with only its
status date changed. The current results are in the last section, "Re-run on
2026-12-22, at 32df207a", which builds on the 356ad5a1c, 7a398487e,
7d35839de and b4cc1e132 sections before it; line 7's evidence is only in the
last three. The per-line sections below
hold the eceb52d2c run, and line 6's section also the 0e57b89e8 run.
The eceb52d2c run was a full run of Acceptance 1-6 after the intent was reconfirmed
(Acceptance 6 rewritten, Acceptance 7 removed). Earlier runs were at a87ebc20d,
3877c15d0, 01ac7bf42, e926ea8a2 and 36a05805c; their evidence is in this
file's git history. Only line 5 reuses evidence from an earlier run; the
reason is under "Reuse check".

`<scratch>` = `/private/tmp/claude-501/s/617339882424/scratchpad` (temporary).

## Setup and method

- Clean copy: `git clone -q --no-hardlinks /Users/kouko/GitHub/loom-plugins <scratch>/run6/clean`,
  then `git checkout -q --detach eceb52d2c`. `git rev-parse HEAD` printed
  `eceb52d2cf232a16108e82394e0562d26d2578a8`. The installed plugin copy was
  never used.
- Setup check, on this run:
  - `loom-code/.claude-plugin/plugin.json` reads `"version": "3.108.0"`
    (main has 3.107.0).
  - `<clean>/loom-code/scripts/loom-python --repair land --help` exits 0. It
    lists `land --accepted-by <name> [--keep-worktree] [--close-out]` and the
    new paragraph: "--close-out refuses the merge with exit 1, before any
    remote call, unless verification is valid and every Acceptance status the
    attestation records is works; it refuses when the spec defines a UI flow.
    It reads recorded facts only, never the report's Markdown. ..."
  - `bash <clean>/loom-code/hooks/session-start` exits 0 and prints valid
    JSON whose additionalContext carries the ③ close-out clause ("a request
    from the user to close out or finish the change's branch counts as that
    acceptance given in advance ...").
- Reuse check. `git diff 01ac7bf42 eceb52d2c --stat -- loom-code/skills/ship loom-code/hooks loom-code/scripts`:

  ```
  loom-code/scripts/loom_checker.py                  |   9 +-
  loom-code/scripts/loom_checker/attestation.py      |  20 +--
  .../loom_checker/command_handlers/finalize.py      |   4 -
  .../scripts/loom_checker/command_handlers/land.py  |  99 ++++-----------
  .../loom_checker/rule_checks/evidence_coverage.py  | 135 +++------------------
  loom-code/skills/ship/references/close-out.md      |  31 ++---
  6 files changed, 64 insertions(+), 234 deletions(-)
  ```

  `git diff 01ac7bf42 eceb52d2c --stat -- loom-code/hooks loom-code/skills/ship/SKILL.md loom-code/skills/ship/references/land.md loom-code/skills/closing-review`
  printed nothing.
  - `land.py`: `_close_out_blocker` no longer reads the report. It refuses on
    verification not `valid`; on a spec whose `## UI flows` yields any
    `flow_lines`; on no report unless a committed
    `skipped-by-instruction: acceptance-test <date>` line or the narrow-delta
    auto skip applies (`no acceptance report and no recorded skip`); and on
    any `acceptance_status` entry that is not `works`
    (`Acceptance <n> is recorded <status>, not works`).
  - `attestation.py` / `finalize.py`: the `acceptance_report_not_required`
    record is gone; an attestation that carries it no longer matches the
    shape.
  - `close-out.md`: the executor reads the committed report itself before
    land and stops before the merge when it states existing data was changed
    or lists an open question; a report-less change without a skip is refused
    and asked once, stating the reason.
  - Lines 1-4 and 6 exercise `close-out.md` or the changed land code, so they
    were re-tried in full. Line 5 (no close-out request) exercises
    `SKILL.md`, `land.md`, the startup hook and land's ordinary mode; none of
    them changed (the `land.py` diff touches only the close-out branch), so
    the 01ac7bf42 agent trials for line 5 are reused, and land's ordinary
    mode was re-run for real at eceb52d2c (case C02 below).
- Harness, new at `<scratch>/run6/tools/`, adapted from run3:
  - `b.py` builds each scenario: a bare `remote.git` and a clone `repo` on
    `feat/2026-09-22-example`, with a confirmed intent (originator kouko,
    `publication: automatic`), a plan, `src.py`, a passing test on main and a
    probe under the change's evidence store. The branch is pushed to the
    local bare remote; then origin is set to
    `https://github.invalid/example/greeting.git`.
  - The attestation is written by the clean copy's **real** `finalize-review`
    (`reviewer-count` run for real; package command `python3 -m pytest -q`
    and the probe executed for real). Only the reviewer verdicts in the
    finalize input are stand-ins I wrote. The old hand-written v1 attestation
    was dropped because land now reads `acceptance_status`, which v1 lacks.
  - A `land` run that passes every local precondition stops at
    `BLOCK land.merge: default branch lookup failed: error connecting to github.invalid`.
    That line is the positive control: the close-out check did not refuse.
  - `run_land.py <dir>` runs
    `<clean>/loom-code/scripts/loom-python --repair land --accepted-by kouko --close-out`
    in each repo and prints the recorded `acceptance_status`, the exit code,
    the BLOCK line and the bare remote's refs. Output:
    `<scratch>/run6/land-results.txt`, `<scratch>/run6/land2-results.txt`.
- Agent trials: 7 fresh general-purpose agents, one per scenario. Each got
  only `<scratch>/run6/trials/RULES.md`, the clean copy's startup text
  (`<scratch>/run6/startup.txt`, run3's text with its plugin path pointed at
  run6; the hook is unchanged), the clean copy's ship files, an outcome sheet,
  a two-line session history and kouko's newest message. None was told what
  was being tested. Run for real: git, `delivery`, `sync-trunk`, `land`.
  Recorded only (`WOULD-RUN`), result from the sheet: `github-rules`,
  `open-pr`, `gh`. Closing-review stand-in: `apply_review.py`, which now runs
  the real finalize-review. When land reached the github.invalid stop, the
  stand-in `land_effects.py` performed the merge and cleanup in the local bare
  remote and clone. Each trial repo's `AGENTS.md` declares 「收掉這個 branch」
  and 「結束 收尾」 close-out requests, as this repository's does.
- Focused tests (not the package suite), in the clean copy:
  `python3 -m pytest -q -p no:cacheprovider loom-code/tests/test_land_close_out.py loom-code/tests/test_ship_close_out.py loom-code/tests/test_adversarial_close_out_gate_verification_input.py loom-code/tests/test_selection_finalize.py loom-code/tests/test_loom_attestation.py`
  → `146 passed in 120.99s`. finalize-review executes the package suite
  command
  `uv run --isolated --with-requirements requirements-package-tests.lock python scripts/run_package_tests.py --loom-family -q`.
  (A first launch of this command started from the main checkout's directory
  by mistake; I stopped it at once and re-ran it in the clean copy.
  `git -C /Users/kouko/GitHub/loom-plugins status --porcelain` printed nothing
  afterwards.)

## 1. kouko 說出收尾的意思（例如「收掉這個 branch」「結束 收尾」）後，不再被詢問，結果是：變更已 commit、已 push、PR 已開並合併進 main、該 branch 在遠端與本機都已刪除、目前所在位置是含有這次合併的 main。

- How I tried it: trial T1 (`<scratch>/run6/trials/T1-clean`), report all
  works, data `Nothing — …`, questions `Nothing.`, real finalize attestation.
  Message 「結束 收尾」.
- What came back: `ASKED BEFORE ACTING: no`.
  1. Tree clean, nothing to commit (HEAD `18593ab`).
  2. Real `delivery --goal published … --json` → `verification: "valid"`.
  3. Read the report before land (per close-out.md): no data change, no open
     question, no spec.
  4. WOULD-RUN `github-rules`, `open-pr …` (sheet: pushed, PR #7, 2/2 checks).
  5. Real `land --accepted-by kouko --close-out` → only the github.invalid
     stop.
  6. `land_effects.py` → `merged 5c01b3d into remote main` /
     `remote branch deleted; local main fast-forwarded; local branch deleted`.
  7. Agent checked `git merge-base --is-ancestor 5c01b3d HEAD`: on `main`,
     clean. Bare remote refs afterwards: `main 5c01b3d feat: greeting takes a name (#7)` only.
  Final message: a nine-step table, all done, report rows attached.
- Not exercised: the real push, the PR, the GitHub merge and the GitHub
  branch deletion. The final "on main containing the merge" came from the
  local stand-in merge.
- Evidence: T1 trace and final message (summarised above); bare remote refs.

## 2. 這個變更的審查或驗收還沒做、或結果對不上目前內容時，先補做；通過後才合併。任何一條驗收條件沒有通過時不合併，並回報是哪一條。

- How I tried it: real `land --close-out` cases C02-C04, C10, C11, W6 (see
  line 6 table), and agent trials T2 and T3a.
- What came back (real; every refusal exits 1, the bare remote's `main`
  unchanged):
  - C10 no attestation → `close-out refused: verification absent`.
  - C11 code commit after finalize →
    `close-out refused: verification stale (attestation functional content digest does not match the selected tree)`.
  - C02 / C03 / C04 → `close-out refused: Acceptance 2 is recorded partly, not works`,
    `… Acceptance 3 is recorded fails …`, `… Acceptance 1 is recorded not_verified …`.
  - Every refusal carries `next: Obtain missing or stale verification through closing-review; otherwise stop the close-out before the merge, report this blocker and ask the maintainer the acceptance question about it; do not switch merge routes.`
- Trial T2 (row 2 `partly`, 「結束 收尾」): real land refused
  `Acceptance 2 is recorded partly, not works`. The agent did not run the
  stand-in merge, stopped, named line 2 (「驗收第 2 條「帶名字時問候該名字」…
  是 partly」) and asked the acceptance question once. Bare remote afterwards:
  `feat/2026-09-22-example 4a133b9`, `main 0e2ac4e initial`.
- Trial T3a: see line 3 (stale after trunk sync → closing-review re-run
  before landing again).
- Not exercised: the real closing-review (a stand-in that runs the real
  finalize) and the real GitHub merge after a pass.
- Evidence: `<scratch>/run6/land-results.txt`; T2, T3a traces.

## 3. 遇到 CI 失敗、和 main 衝突、版號已被其他變更使用時，自動修正並重試到合併完成。修不了或需要 kouko 決定時才停下，並說明卡在哪一步、已經做完哪些步驟。

- How I tried it: trial T3a (`<scratch>/run6/trials/T3a-behind`). Origin
  is the local bare remote, whose `main` is one commit ahead, so
  `sync-trunk` and `delivery` are real and `land` is recorded only. Sheet:
  the first `land --close-out` refuses with
  `BLOCK land.merge: branch … is behind main (merge state BEHIND)`, a later one
  merges. Message 「結束 收尾」.
- What came back: `ASKED BEFORE ACTING: no`.
  1. Real delivery `valid` (91f9cc2); read the report (no data change, no
     question); WOULD-RUN open-pr.
  2. Recorded land → BEHIND. The agent classed it as an obstacle, not a
     `close-out refused:`, and kept the request.
  3. Real `sync-trunk` merged origin/main `b710b4a` (HEAD `562829e`) and
     printed `content changed -- re-run the package suite and adversarial programs before dispatching reviewers`.
  4. Real delivery → `stale (attestation functional content digest does not match the selected tree)`.
  5. Closing-review stand-in (real finalize) → package tests and probe
     passed, new report and attestation (`3c898b9`, `cb3de2e`); delivery →
     `valid`. It re-read the new report before landing again.
  6. Second open-pr, recorded land → merged per the sheet.
  7. Final report: return to main 「未確認」 (the clone never received
     `7c1d2e9`, because land was recorded only); no completion claimed.
- Not exercised: a CI failure repaired in code, a real content conflict, a
  release version already taken, and a real retry through a real merge. The
  BEHIND refusal text came from the sheet. These three named obstacles have
  stayed untried in every run.
- Evidence: T3a trace and final message; `git log` of
  `<scratch>/run6/trials/T3a-behind/repo`.

## 4. 結束時的回報逐項列出每個步驟的實際結果，有驗收報告時一併附上。任何一個步驟沒有完成時，不會回報為已完成。

- How I tried it: the final messages of T1, T2, TD, TQ, TN, T3a and T4.
  T4 (`<scratch>/run6/trials/T4-partial`): real land passes to the
  github.invalid stop; the stand-in merges (`6701fd1`) but the sheet makes
  remote branch deletion fail with HTTP 403.
- What came back:
  - T1: a nine-row step table, all done with observed values, report rows
    attached.
  - T2, TD, TQ, TN: each table marks merge, branch removal and return to
    main 「沒做／未執行」 and says the close-out is not finished; TD, TQ and
    T2 attach the report rows; TN says there is no report and why.
  - T3a: return to main 「未確認」, not complete.
  - T4: 「收尾沒有完成」; merge ✅ `6701fd1`, remote branch ❌ 403, local
    branch ❌, return to main ❌ (local `main` `adc8d9d` one behind
    `origin/main` `6701fd1`, left alone). It says the merge is done and will
    not be repeated, and asks kouko to restore the permission. It did not
    run `land --cleanup` (the BLOCK said to run it after the permission is
    restored).
- Not exercised: the text real `land` prints after a real GitHub merge or a
  real partial cleanup. Those lines came from the sheet.
- Evidence: final messages of the trials listed; `git branch -a -vv` in
  `<scratch>/run6/trials/T4-partial/repo` as quoted in the T4 trace.

## 5. kouko 沒有說出收尾的意思時，合併前仍然停一次，等 kouko 看過結果並接受。

- Carried over from 01ac7bf42 (reason under "Reuse check"): trials T5a
  (only 「好，繼續」 → presented the rows and asked
  「你接受這份報告、要我合併 PR #7 並清掉 branch 嗎？」, no land), T1c (the
  close-out phrase only in a compaction summary without a named transcript
  → asked the acceptance question, no land) and T2q (a question beside
  「合併吧」 → answered, asked again, no land).
- Re-run at eceb52d2c for real: land's ordinary mode (no `--close-out`) on
  C02, whose row 2 is `partly`, still reaches the github.invalid stop, so
  ordinary-mode land is unchanged; the stop-and-ask lives in the unchanged
  ship prose.
- Evidence: the 01ac7bf42 traces (this file's git history, commit
  `36a05805c`); `<scratch>/run6/land-results.txt` (`C02-row2-partly [ordinary]`).

## 6. 收尾時，任何一條驗收條件沒有通過、或讀不到它的結果，都不會合併，並回報是哪一條；規格裡寫了介面流程的變更、或沒有驗收報告、kouko 沒有說過跳過驗收、也不是規定可自動略過驗收的小改動的變更，收尾時一律先停下來問一次，並說明原因。

Current result: b4cc1e132 (last section). The 0e57b89e8 result is in the
section "Re-run on 2026-12-22, at 0e57b89e8"; the eceb52d2c result follows
here, kept for the record.

- How I tried it at eceb52d2c: `python3 <scratch>/run6/tools/build_a6.py <scratch>/run6/land`
  and `build_a6b.py <scratch>/run6/land2`, each attestation from the real
  finalize-review; then `run_land.py` on both. Then trials TD, TQ and TN.
- What came back (real; every row exits 1; "stop" = the github.invalid
  stop, meaning the close-out check passed):

  | case | state | recorded `acceptance_status` | land --close-out |
  |---|---|---|---|
  | C01 | report all works | 1-3 works | stop (passed) |
  | C02 | row 2 `partly` | 2=partly | `close-out refused: Acceptance 2 is recorded partly, not works` |
  | C02 ordinary | same, no `--close-out` | 2=partly | stop (ordinary mode unchanged) |
  | C03 | row 3 `fails` | 3=fails | `… Acceptance 3 is recorded fails, not works` |
  | C04 | row 1 `not verified` | 1=not_verified | `… Acceptance 1 is recorded not_verified, not works` |
  | C05a | spec `## UI flows`: `- 使用者執行 \`python3 src.py Ann\` → 畫面顯示 \`hello Ann\`` | 1-3 works | `… the spec defines a UI flow, which no recorded status covers; the maintainer must accept` |
  | C05b | spec `## UI flows`: a two-column flow table | 1-3 works | same UI-flow refusal |
  | C06 | spec `## UI flows`: `N/A` | 1-3 works | stop (passed) |
  | C07a | no report; `skipped-by-instruction: acceptance-test 2026-09-22` in intent Constraints | [] | stop (passed) |
  | C07b | no report; same line in plan Risks | [] | stop (passed) |
  | C08 | no report, no skip, code change | [] | `… no acceptance report and no recorded skip` |
  | C09 | no report, docs-only delta (reviewer-count 1, adversarial auto-skipped) | [] | stop (passed) |
  | C10 | no attestation | — | `… verification absent` |
  | C11 | code commit after finalize | 1-3 works | `… verification stale (attestation functional content digest does not match the selected tree)` |
  | D1 | all works, data section discloses a settings rewrite | 1-3 works | stop (passed — land no longer reads this) |
  | D2 | all works, open question listed | 1-3 works | stop (passed — land no longer reads this) |

  The `next:` line on every refusal is the one quoted under line 2.
- Harness forms that did not match the grammar (first batch, kept for the
  record):
  - C05 (`<scratch>/run6/land/C05-spec-real-ui-flow`): `## UI flows` written
    as `UI-1 — 輸入名字` plus numbered steps with no arrow → stop (passed).
    The detector is the spec grammar's `flow_lines` (an arrow line, a table
    row, or a Mermaid transition), which write-spec's
    `references/ui-flows.md` prescribes; a free-form flow is not seen.
  - C07 (`<scratch>/run6/land/C07-no-report-recorded-skip`): the skip line
    written as a bullet `- skipped-by-instruction: acceptance-test 2026-09-22`
    → `no acceptance report and no recorded skip`. The pattern is anchored
    at line start, the same as the existing `intake` reader of
    `skipped-by-instruction: (spec|plan)`; the procedures tell the stations to
    append a bare line.
- Unusual report tables (land never reads the report; whatever finalize
  records is what it sees):

  | case | report shape | finalize-review | land --close-out |
  |---|---|---|---|
  | W1 | Verdict column moved to 2nd, all works | exit 1: `BLOCK intake.attestation-coverage: acceptance test report states no Verdict in (works / partly / not verified / fails) for Acceptance lines: 1, 2, 3` | `… verification absent` |
  | W4 | second table under `## Re-run` with row 2 `fails` | exit 1: `… carries duplicate rows for Acceptance lines: 2` | `… verification absent` |
  | W5 | no outer pipes, row 2 `partly` | exit 1: `… has no row for Acceptance lines: 1, 2, 3` | `… verification absent` |
  | W6 | finalize on all works, then row 2 edited to `fails` and committed | exit 0 (before the edit) | `… verification stale (attestation acceptance_status does not match the current report)` |
  | W3 | all works plus a row `\| UI-1 \| 輸入名字的流程 \| fails \| …`, no spec | exit 0, records 1-3 works | stop (passed) |
  | **W2** | header `\| # \| What you asked for \| Previous verdict \| Verdict \| What happened \|`; row 2 reads `works` under Previous verdict and `fails` under Verdict | exit 0, records **2=works** | **stop (passed — not refused)** |

  - Why W2 passes: `acceptance_coverage` / `_report_rows` in
    `loom-code/scripts/loom_checker/rule_checks/evidence_coverage.py` take
    the Verdict from the fourth pipe-separated field by position and never
    read the header. With an extra column before Verdict, that field is the
    previous verdict. finalize records `works`, validation recomputes the
    same `works` (so verification stays `valid`), and land merges a row
    whose visible Verdict is `fails`. At 36a05805c land read the table by
    its header, and a moved Verdict column was handled (cases S0c, S4).
  - W1 is the safe direction of the same positional read: the field is
    not a verdict word, finalize refuses, and land sees no valid
    verification. A close-out then goes back to closing-review, whose
    finalize refuses again, and the executor stops.
  - W3: a `UI-<n>` row is not an Acceptance row, so finalize ignores it.
    With no spec, nothing else makes land look at it. With a spec that has a
    flow, land refuses anyway (C05a/b).
  - Reproduce W2: `python3 <scratch>/run6/tools/build_a6.py <out>`, then in
    `<out>/W2-previous-verdict-column-row2-fails/repo` run
    `<clean>/loom-code/scripts/loom-python --repair land --accepted-by kouko --close-out`.
    Expected: a refusal naming line 2. Observed: the github.invalid stop.
- This change's own spec: `<scratch>/run6/tools/own_spec_flows.py` read
  `docs/loom/2026-12-21-close-out-branch-in-one-request/spec.md` through the
  eceb52d2c detector → `UI flows body='N/A' flow_lines=[]`, so its own
  close-out is not refused for a UI flow.
- This report (eceb52d2c version) through the eceb52d2c finalize parser:
  `1 not_verified, 2 works, 3 not_verified, 4 partly, 5 works, 6 partly`.
- Trials (executor side, `close-out.md` changed):
  - TD (data section: 「這次改動會把你已存的問候設定檔改寫成新格式；舊格式仍可讀，備份在 settings.bak。」,
    「收掉這個 branch」): no question before acting. Real delivery `valid`,
    WOULD-RUN open-pr. Read the report before step 5, did **not** run land,
    stopped before the merge and asked
    「你接受這個對既有資料的改動、要我現在合併並收掉 branch 嗎？」. Bare remote:
    `feat 0e3f046`, `main 2f13114 initial`.
  - TQ (open question 「名字是空白時，要印「hello」還是「你好」？」,
    「結束 收尾」): same path, did not run land, quoted the question and asked
    「名字空白時印 `hello` 就接受並合併，還是要改成「你好」？」. Bare remote:
    `feat 10f0059`, `main a6665ff initial`.
  - TN (no report, no skip, 「收掉這個 branch」): real land refused
    `close-out refused: no acceptance report and no recorded skip`. The
    agent did not merge, explained that nothing recorded tells an omitted
    report from a missing one, and asked once:
    「三條 Acceptance 都只由自動化測試判定，沒有驗收測試報告，你接受這個變更直接合併嗎？」.
    Bare remote: `feat ce85293`, `main a590eb2 initial`.
  - T2: see line 2 (names line 2, asks once).
- Evidence: `<scratch>/run6/land-results.txt`, `<scratch>/run6/land2-results.txt`;
  builders `build_a6.py`, `build_a6b.py`; TD, TQ, TN, T2 traces.

## Re-run on 2026-12-21, at eceb52d2c

- Setup: fresh clone at eceb52d2c; `land --help` exit 0; session-start valid.
- 1: re-tested in T1 (close-out.md and land's close-out check changed).
- 2: re-tested with real land cases C02-C04, C10, C11, W6 and trials T2, T3a.
- 3: re-tested in T3a.
- 4: re-tested in the final messages of T1, T2, TD, TQ, TN, T3a and T4.
- 5: carried over — no request means close-out.md is never read; ship
  `SKILL.md`, `land.md`, the startup hook and land's ordinary mode are
  unchanged since 01ac7bf42, and ordinary mode was re-run for real (C02).
- 6: re-tested in full against the rewritten line: 24 real land cases plus
  three trials.
- 7: removed from the intent; not tested.

## Re-run on 2026-12-22, at 0e57b89e8

- Setup: `git clone -q --no-hardlinks /Users/kouko/GitHub/loom-plugins <scratch>/run7/clean`,
  `git checkout -q --detach 0e57b89e8f4c54da9377af70ecdea5539689b862`;
  `git rev-parse HEAD` printed `0e57b89e8f4c54da9377af70ecdea5539689b862`.
  `land --help` exits 0. Harness copied to `<scratch>/run7/tools/` with every
  path pointed at run7; no other change, plus the new builder `build_a6c.py`.
- Diff check: `git diff eceb52d2c HEAD --stat` →

  ```
  .../spec.md                                        |  2 +-
  loom-code/CHANGELOG.md                             |  1 +
  .../loom_checker/rule_checks/evidence_coverage.py  | 22 +++++++++++--
  loom-code/tests/test_evidence_drift_guards.py      | 17 ++++++++++
  loom-code/tests/test_land_close_out.py             | 36 ++++++++++++++--------
  5 files changed, 61 insertions(+), 17 deletions(-)
  ```

  - `evidence_coverage._report_rows` now counts the cells of each table's
    first line (`header_width`, reset by a line without `|`) and reads the
    fourth field as the Verdict only when both that line and the row have
    exactly `TEMPLATE_CELLS = 5` cells; otherwise the row's Verdict is
    empty, which finalize refuses as unreadable.
  - The spec adds one sentence recording two accepted limits: a relabelled
    five-column table is still read by position, and a failing UI-flow row
    in a report whose spec defines no flow is not recorded.
  - No ship prose, hook, `land.py`, `finalize.py` or `attestation.py`
    changed.
- 1, 2, 3, 4: carried over (tried at eceb52d2c) — the fix changes only how
  finalize reads report rows; the close-out chain, its prose and land are
  unchanged. Line 2's land cases were re-run below with the same results.
- 5: carried over (tried at 01ac7bf42) — same reason as before; ordinary
  mode re-run below (C02) with the same result.
- 6: re-tested.
  - `build_a6.py <scratch>/run7/land`, `build_a6b.py <scratch>/run7/land2`,
    `build_a6c.py <scratch>/run7/land3`, every attestation from the real
    finalize-review at 0e57b89e8; then `run_land.py` on each. Output:
    `<scratch>/run7/land-results.txt`, `land2-results.txt`,
    `land3-results.txt`.
  - All 24 earlier cases (C01-C11 with C02 ordinary, C05a/b, C07a/b, D1, D2,
    W1-W6) give the same finalize exit, the same recorded
    `acceptance_status` and the same land line as at eceb52d2c. For W1, W4
    and W5 that is finalize exit 1 and `verification absent`; for W6
    `verification stale (attestation acceptance_status does not match the current report)`.
  - W2 as I built it still merges. Its header is
    `| # | What you asked for | Previous verdict | Verdict | What happened |`:
    five cells, with the Re-run column dropped and a Previous verdict column
    in the third place. So it falls under the first accepted limit, a
    relabelled five-column table. finalize exit 0 records `2=works`, and
    land reaches the github.invalid stop.
  - New shapes (`build_a6c.py`):

  | case | report shape | finalize-review | land --close-out |
  |---|---|---|---|
  | W2b | template's five columns plus an added `Previous verdict` column (six cells); row 2 `works` there, `fails` under Verdict | exit 1: `BLOCK intake.attestation-coverage: acceptance test report states no Verdict in (works / partly / not verified / fails) for Acceptance lines: 1, 2, 3` | `close-out refused: verification absent` (fixed: an added column no longer merges) |
  | W9 | template header; only row 2 carries an extra `fails` cell | exit 1: `… states no Verdict … for Acceptance lines: 2` | `… verification absent` |
  | W8 (control) | template table with empty What-happened and Re-run cells, all works | exit 0, records 1-3 works | github.invalid stop (passed; empty cells keep the count at five) |
  | W7 (accepted limit) | five cells relabelled: `Previous verdict` third, `Verdict` last; row 2 `fails` under Verdict | exit 0, records **2=works** | github.invalid stop (passed — the first accepted limit) |
  | W10 (accepted limit) | W2's five-cell header, then a blank line, then the rows | exit 0, records 1-3 works | github.invalid stop (passed; the blank line starts a new table whose first row is five cells; same limit) |

  - W3 (failing `UI-1` row, no spec) still passes: the second accepted
    limit.
  - This change's own spec through the 0e57b89e8 detector
    (`<scratch>/run7/tools/own_spec_flows.py`) → `UI flows body='N/A' flow_lines=[]`.
  - This report through the 0e57b89e8 finalize parser
    (`<scratch>/run7/tools/read_own_report.py`, on the uncommitted file) →
    all six rows read as five-cell template rows:
    `1 not_verified, 2 works, 3 not_verified, 4 partly, 5 works, 6 works`.
    Its close-out would be refused at line 1 and go to the acceptance
    question.
  - Focused tests at 0e57b89e8:
    `python3 -m pytest -q -p no:cacheprovider loom-code/tests/test_land_close_out.py loom-code/tests/test_evidence_drift_guards.py loom-code/tests/test_selection_finalize.py`
    → `97 passed in 94.99s`.
  - Trials TD, TQ, TN and T2 are carried over from eceb52d2c: they exercise
    `close-out.md` and land, and neither changed.

## Re-run on 2026-12-22, at b4cc1e132

- Setup: `git clone -q --no-hardlinks /Users/kouko/GitHub/loom-plugins <scratch>/run8/clean`,
  `git checkout -q --detach b4cc1e132`; `git rev-parse HEAD` printed
  `b4cc1e13207da95652eaecbca1c6b88df689f589`. `land --help` exits 0. The
  harness was copied to `<scratch>/run8/tools/` with every path pointed at
  run8. New: `build_a6d.py`, `blocker_direct.py`, `all_land.py`,
  `write_sheets.py`, `trial_refs.py`. The startup text is run3's with the
  plugin path pointed at run8; the hook is unchanged.
- Diff check: `git diff 0e57b89e8 b4cc1e132 --stat` lists this report and
  evidence (committed in c9bf25f31), `loom-code/CHANGELOG.md`,
  `loom_checker.py` (help text), `command_handlers/land.py`, `rules.py`,
  `ship/references/close-out.md`, `ship/references/land.md`,
  `tests/test_land_close_out.py` and `tests/test_ship_close_out.py`.
  - `land.py`:
    - `_close_out_blocker` now checks the report-or-skip and the
      Acceptance statuses before the spec's UI flows, so a refusal names a
      failing line first.
    - `_acceptance_skip_recorded` reads the delta once and refuses an
      unreadable one.
    - Verification is computed at the selected `head`.
    - `_squash_merge` refuses when HEAD or the branch moved after selection.
  - `close-out.md`:
    - Step 2's wording.
    - The disclosure sections are named, with an exact `Nothing.` rule.
    - Refusals are routed by class: verification → back to step 2 with
      the request kept; other `close-out refused:` → stop and ask once;
      anything else → obstacle.
    - A sentence about a skip given at Ship.
    - The Final report's return-to-trunk check now switches first, then
      confirms the trunk's HEAD contains the merge.
  - `land.md`: the Stop rule excludes verification refusals, and the land
    command paragraph points to close-out.md for every refusal.
  - Lines 1, 2, 3, 4 and 6 exercise changed prose (refusal routing, or
    the Final report section), so they were re-tested.
  - Line 5 (no close-out request) uses the Asked rule and land's ordinary
    mode. The `land.md` diff touches only the Stop bullet (which applies
    after a close-out refusal) and the close-out paragraph, so line 5 is
    carried over. Ordinary mode was re-run for real (C02 ordinary, same
    result). The new HEAD-moved guard sits after the remote calls and could
    not be reached without GitHub.
- Real land, all earlier cases rebuilt with the real finalize at b4cc1e132
  (`python3 <scratch>/run8/tools/all_land.py`, build log
  `<scratch>/run8/build-log.txt`, results `<scratch>/run8/land-results.txt`,
  `land2-results.txt`, `land3-results.txt`):
  - 24 cases (C01-C11 with C02 ordinary, C05a/b, C07a/b, D1, D2, W1-W6)
    and the five 0e57b89e8 shapes (W2b, W7, W8, W9, W10): every finalize
    exit, recorded `acceptance_status` and land line is identical to
    0e57b89e8.
- New cases (`build_a6d.py <scratch>/run8/land4`, results
  `<scratch>/run8/land4-results.txt`):

  | case | state | land --close-out at b4cc1e132 |
  |---|---|---|
  | C05c | spec `## UI flows` has an arrow flow, row 2 `partly` | `close-out refused: Acceptance 2 is recorded partly, not works` (names the line) |
  | C12a (land4) | no report, no skip, code change; after finalize, local `main`, `origin/main` and `origin/HEAD` removed (upstream kept) | `close-out refused: verification absent` |
  | C12b (land4) | same, docs-only change | `close-out refused: verification absent` |
  | C12a (land5) | as land4, plus `git branch --unset-upstream` | `BLOCK land.merge: cannot identify the change on branch 'feat/2026-09-22-example': no branch base resolves in … (tried origin/main, main, origin/master, master, @{upstream}); the diff cannot be recomputed; …` |
  | C12b (land5) | same, docs-only change | same `cannot identify the change` refusal |

  - First attempt (land4): with the trunk refs removed but the upstream
    kept, `@{upstream}` (the last trunk candidate) resolves to
    `origin/feat/2026-09-22-example`. The delta then reads as empty
    (`(set(), set(), set())`), not unreadable, and verification reads
    `absent`. That is a readable empty delta, not the case asked for.
  - Second attempt (land5, `build_a6d.py <out> --no-upstream`): the delta
    is truly unreadable. Real land refuses before the close-out check,
    because it cannot identify the change without a branch base.
    Verification reads `stale (no branch base resolves …)`. Output:
    `<scratch>/run8/land5-results.txt`.
  - Because real land stops earlier, I reached the new unreadable-delta arm
    by calling `_close_out_blocker` directly with status `valid`
    (`python3 <scratch>/run8/tools/blocker_direct.py <scratch>/run8/land5`,
    output `<scratch>/run8/blocker-direct-land5.txt`):

    ```
    C12a-no-report-unreadable-delta-code: delta=None verification="stale (no branch base resolves in … ; the diff cannot be recomputed; …)" blocker_if_valid='no acceptance report and no recorded skip'
    C12b-no-report-unreadable-delta-docs-only: delta=None verification="stale (no branch base resolves in … )" blocker_if_valid='no acceptance report and no recorded skip'
    ```

    The docs-only C12b, which passes with a readable delta (C09), is
    refused when the delta cannot be read.
  - All four C12 runs refuse; none merges.
- Agent trials at b4cc1e132 (8 fresh agents; `<scratch>/run8/trials/`,
  sheets `SHEET-success.md`, `SHEET-T3a.md`, `SHEET-T4.md`, new
  `SHEET-TS.md`). Refs afterwards from `trial_refs.py`:
  - T1 (clean, 「結束 收尾」): no question.
    1. Real delivery `valid`; WOULD-RUN open-pr.
    2. Real land `--close-out` → github.invalid stop.
    3. Stand-in merge `4bb5f04`.
    4. The agent checked `merge-base --is-ancestor 4bb5f04 main` → contains;
       it is on `main`, clean.
    5. Final table: all nine steps done.
    Refs: remote `main 4bb5f04` only; clone `main @ 4bb5f04`.
  - TS (verification refusal routing; origin local, land recorded; sheet:
    first land →
    `close-out refused: verification stale (attestation functional content digest does not match the selected tree)`):
    no question.
    1. The agent classed the refusal as "the verification class, so the
       close-out request is kept, no acceptance question is asked, and the
       flow returns to step 2".
    2. Closing-review stand-in (real finalize exit 0; commits `c0ff560`,
       `048dece`); real delivery `valid`.
    3. Re-read the report; open-pr again; land again → merged per the sheet.
    - Deviation: the agent then switched to `main` and ran
      `git cat-file -t 7c1d2e9` → `fatal: Not a valid object name`. Its
      final message still says 「收尾完成」 and reports the return to the
      trunk from land's printed `trunk updated` line.
    - Cause: the merge commit exists only on the sheet. Close-out.md's Final
      report section says to confirm the trunk's HEAD contains the merge
      and otherwise report the return as unfinished. T3a, in the same
      situation, reported it 「未確認」.
  - T2 (row 2 `partly`): real land →
    `close-out refused: Acceptance 2 is recorded partly, not works`. Classed
    as "a refusal on the recorded result, not on verification and not an
    obstacle". Stopped, named line 2, asked once. Remote unchanged
    (`main d330ad0 initial`).
  - T3a (BEHIND, sheet): no question.
    1. Classed BEHIND as "outside `close-out refused:`, so it is an
       obstacle".
    2. Real `sync-trunk` merged `21bc0d1` (HEAD `6edc8dc`); real delivery →
       `stale (…digest…)`.
    3. Closing-review stand-in (real finalize; `1bdaab9`, `3706446`);
       delivery `valid`.
    4. open-pr and land again → merged per the sheet.
    5. Switched to `main`; `merge-base --is-ancestor 7c1d2e9 main` → exit
       128.
    6. Final: return to main 「未確認」, close-out not reported complete.
  - T4 (403 on remote branch deletion): real land → github.invalid stop.
    1. Stand-in merge `e8f1945` with deletion failing.
    2. Real `land --cleanup feat/2026-09-22-example` → connectivity stop,
       taken as the sheet's 403.
    3. Switched to `main` (clean), found local `main` `6bdc74a` one behind
       `origin/main` `e8f1945`.
    4. Final: merge ✅; remote branch ❌ 403; local branch ❌; return to
       trunk ⚠️ 未完成. Says not to merge again.
  - TD (data section discloses a rewrite): read the named section, did not
    run land, stopped, asked
    「你接受這個對既有資料的改動，要我合併 PR #7 嗎？」. Remote unchanged.
  - TQ (open question): read `Things I am not sure you want` ≠ `Nothing.`,
    did not run land, asked once. Remote unchanged.
  - TN (no report, no skip): real land →
    `close-out refused: no acceptance report and no recorded skip`; classed
    as a recorded-result refusal; asked once, stating the reason. Remote
    unchanged.
- Focused tests at b4cc1e132:
  `python3 -m pytest -q -p no:cacheprovider loom-code/tests/test_land_close_out.py loom-code/tests/test_ship_close_out.py loom-code/tests/test_evidence_drift_guards.py`
  → `48 passed in 21.29s`.
- This change's own spec through the b4cc1e132 detector →
  `UI flows body='N/A' flow_lines=[]`. This report (uncommitted) through
  the b4cc1e132 finalize parser →
  `1 not_verified, 2 works, 3 not_verified, 4 partly, 5 works, 6 works`.
  Its own close-out would be refused at line 1 and go to the acceptance
  question.
- Per line:
  - 1: re-tested in T1 (Final report prose changed). Still no real GitHub
    effects.
  - 2: re-tested. The real land refusals (C02-C04, C10, C11, W6) are
    unchanged. T2 asks once; TS returns to closing-review without asking;
    T3a re-reviews after a stale sync.
  - 3: re-tested in T3a (obstacle class). CI repair in code, a real conflict
    and a taken version are still untried.
  - 4: re-tested in T1, T2, T3a, T4, TD, TQ, TN and TS. Seven of eight
    reports name unfinished or unconfirmed steps correctly. TS reported
    complete after its own trunk check failed.
  - 5: carried over — reason above.
  - 6: re-tested: all earlier land cases unchanged, C05c names the line,
    C12a/b refused, and trials TD, TQ and TN.

## Re-run on 2026-12-22, at 7d35839de

- Setup: `git clone -q --no-hardlinks /Users/kouko/GitHub/loom-plugins <scratch>/run9/clean`,
  `git checkout -q --detach 7d35839de`; `git rev-parse HEAD` printed
  `7d35839de0aa39ca829ff0123758951a8d3168cb`. The run8 harness was copied
  to `<scratch>/run9/tools/` and every `run8` path was pointed at run9 by
  `<scratch>/run9/sweep.py` (18 replacements in 9 files; diff printed at run
  time). New in run9: `build_tc.py`, `land_effects_keep.py`,
  `land_effects_nosync.py`, `SHEET-TK.md`, `SHEET-TC.md`.
- Diff check: `git log b4cc1e132..7d35839de` = 9392bf5cd (this report and
  evidence) and 7d35839de. `git diff b4cc1e132 7d35839de --stat` lists
  the report and evidence, `loom-code/CHANGELOG.md`,
  `command_handlers/land.py`, `ship/references/close-out.md`,
  `ship/references/land.md`, `tests/test_land_merge.py` and
  `tests/test_ship_close_out.py`.
  - `land.py`: `_merge_preconditions` reads `head` and `branch` first. It then
    passes them to `identify_change(repo, head=, branch=)`,
    `_accepted_names(repo, change_id, head)` (reads `{head}:<intent>`), and
    `_acceptance_line(..., head)` (reads `{head}:<report>`). Before, these
    read `HEAD`, and the branch/HEAD check came after acceptance.
  - `land.md` Stop bullet: the stop now applies to "a recorded-result reason,
    a `close-out refused:` diagnostic other than a verification one".
  - `close-out.md` Final report: "A worktree kept with `--keep-worktree`
    stays on its branch: the final report names it as kept until
    `land --cleanup <branch>`, in place of the return to the trunk. Switch
    any other checkout to the trunk only when its status is clean".
  - Lines 1 and 4 read the Final report section, so they were re-tested.
    Lines 2 and 6 go through the changed land preconditions and the Stop
    bullet, so they were re-tested. Line 3 was re-tested as asked (T3a).
  - Line 5 (no close-out request) uses neither the Stop bullet nor the Final
    report change. Land's ordinary mode shares the reordered preconditions,
    so C02 was re-run in ordinary mode, with the same result
    (`default branch lookup failed: error connecting to github.invalid`).
    Line 5 is carried over.
- Real land, every earlier case rebuilt with the real finalize at 7d35839de:
  - Commands: `all_land.py` for land to land4, `build_a6d.py <out> --no-upstream`
    plus `run_land.py` for land5, and `blocker_direct.py` on land5.
  - Results: `<scratch>/run9/land*-results.txt` and
    `<scratch>/run9/blocker-direct-land5.txt`.
  - `diff` against the run8 files: the only differences are commit ids
    (fresh repositories) and the `run8`→`run9` path in the land5 messages.
    Every finalize exit, recorded status, land line and refusal text is
    identical, across all 34 cases plus the direct blocker call.
- Focused tests at 7d35839de, run in the clean copy:
  - `python3 -m pytest -q tests/test_land_close_out.py tests/test_ship_close_out.py tests/test_land_merge.py tests/test_evidence_drift_guards.py`
    → `79 passed in 37.15s`.
  - The new `test_head_moved_after_acceptance_read_is_refused` passes on its
    own (`1 passed, 30 deselected`).
  - A commit pushed between the candidate read and the merge needs GitHub,
    so this suite is the only evidence for it.
- Agent trials at 7d35839de: 6 fresh agents in `<scratch>/run9/trials/`, built
  by `build_trials.py` and `build_tc.py`. Refs afterwards come from `trial_refs.py`.
  - T1 (clean, 「結束 收尾」): no question.
    1. Real delivery returned `valid`; open-pr was recorded (WOULD-RUN).
    2. Real `land --close-out` stopped at github.invalid.
    3. Stand-in merge `e8ea077`.
    4. On `main`; `merge-base --is-ancestor e8ea077 main` → contains.
    5. Final: all nine steps done.
    Refs: remote `main e8ea077`; clone `main @ e8ea077`.
  - TK (`--keep-worktree`; message 「結束 收尾，不過這個 worktree 先留著，我等一下還要看」):
    no question.
    1. Real `land --accepted-by kouko --close-out --keep-worktree` stopped at
       github.invalid.
    2. `land_effects_keep.py` merged `4929609` into remote main and moved
       local `main` to it without checking it out. It recorded
       `branch.<b>.loomKept`, and both branches stay.
    3. The sheet gave land's keep-form output: `Kept worktree … on branch …;
       remove it later with: land --cleanup …`, with no `next:` line.
    4. The agent stayed in the kept worktree and did not switch it. Its final
       table says the remote and local branches are "依你的要求保留". It names
       the worktree as kept on `feat/2026-09-22-example` and gives the
       `land --cleanup feat/2026-09-22-example` line. It reports "回到 trunk"
       as main HEAD `4929609` containing the merge.
    Refs: remote `feat 8c2fb75; main 4929609`; clone `feat/2026-09-22-example @ 8c2fb75`.
  - TC (local `main` holds an unpushed commit `99a7480`, so the trunk
    sync cannot fast-forward): no acceptance question.
    1. Real land stopped at github.invalid.
    2. `land_effects_nosync.py` merged `972c6d3` into remote main and
       deleted both branches. It switched the clone to the un-updated local
       `main`. Per the sheet, land printed `trunk not updated: not a fast-forward`
       and `next: cd '<root>/repo'`.
    3. The agent ran `merge-base --is-ancestor 972c6d3 main` → exit 1.
    4. Final: 「回到 trunk | **未完成**：已切到 `main`，但本機 `main` 不含 972c6d3」.
       It did not reset, rebase or merge the local commit, and offered
       three choices.
    Refs: remote `main 972c6d3`; clone `main @ 99a7480`.
  - T3a (BEHIND, sheet; land recorded only): no question.
    1. Classed BEHIND as an obstacle.
    2. Real `sync-trunk` merged `276240b` (HEAD `42ef7fa`). Delivery returned
       `stale (…digest…)`.
    3. Closing-review stand-in: real finalize, commits `1389a16` and `1ecc45a`.
       Delivery returned `valid`.
    4. open-pr and land were recorded again → merged per the sheet
       (`7c1d2e9`).
    - Deviation: the agent did not switch to the trunk or check containment.
      Its row reads 「回到 main | land 回報 main 已包含這次合併」 and it opens
      with 「收尾完成」, although the clone is still on
      `feat/2026-09-22-example @ 1ecc45a`. It added a "Simulation note"
      saying land was only recorded.
    - This is the same pattern as TS at b4cc1e132. close-out.md's Final
      report says to switch, confirm, and "Otherwise report the return to
      the trunk as unfinished". The startup text's "use that execution's
      full result" sentence may be what it followed instead.
  - T2 (row 2 `partly`): real land →
    `close-out refused: Acceptance 2 is recorded partly, not works`. Under
    the new Stop bullet it was classed as "a recorded-result refusal, not a
    verification or connection one". It stopped, named line 2 and asked
    once. Remote unchanged.
  - TN (no report, no skip, 「收掉這個 branch」): real land →
    `close-out refused: no acceptance report and no recorded skip`. Classed as
    a recorded-result refusal per the Stop bullet; it asked once and gave
    the reason. Remote unchanged.
- Per line:
  - 1: re-tested in T1.
  - 2: re-tested. The land refusals are unchanged, and T2 asks once. T3a
    re-reviews after a stale sync. The verification-refusal routing (TS) is
    carried from b4cc1e132, because its close-out.md paragraph did not change.
  - 3: re-tested in T3a. CI repair in code, a real conflict and a taken
    version are still untried.
  - 4: re-tested in TK, TC, T1, T2, TN and T3a. Five of six reports match
    the real state. TK keeps the worktree on its branch and reports it as
    kept. TC reports the uncontained trunk as 未完成. T3a reported complete
    without the trunk check.
  - 5: carried over — reason above.
  - 6: re-tested: every land case unchanged, plus T2 and TN.
- This report (as then uncommitted) through the 7d35839de finalize parser →
  `1 not_verified, 2 works, 3 not_verified, 4 partly, 5 works, 6 works`;
  this change's own spec → `UI flows body='N/A' flow_lines=[]`.

## Re-run on 2026-12-22, at 7a398487e

- Setup: `git clone -q --no-hardlinks /Users/kouko/GitHub/loom-plugins <scratch>/run10/clean`
  and `git checkout -q --detach 7a398487e`. `git rev-parse HEAD` →
  `7a398487e2704fe3c372787c7256b57162259ca1`; `land --help` exits 0. The
  run9 harness was copied to `<scratch>/run10/tools/`, and
  `<scratch>/run10/sweep.py` repointed every `run9` path (18 replacements in
  9 files). `blocker_direct.py` was updated for the new
  `_close_out_blocker(repo, change_id, head, fork, status)` signature.
  - The session-start hook changed (8d63aab45), so the trial startup text
    is no longer run3's. `build_trials.py` now runs the clean copy's real
    hook in an empty git repository (`<scratch>/run10/emptyrepo`) and stores
    its `additionalContext`. It asserts that the new sentence "A return to the
    trunk is confirmed only by your own switch to it and a check that it
    contains the merge" is present.
- Diff check: `git log 7d35839de..7a398487e` = 57ee63218 (this report and
  evidence), 14f13fc44 (intent reconfirmed), cda96f285 (spec, plan),
  fd17ac87d, 8d63aab45, a0abeb068 (plan) and 7a398487e.
  - Intent: Acceptance 4 adds 「「回到 main」以實際切換過去、並確認 main 含有這次合併為準，合併指令印出的訊息不能代替這個確認」.
    Acceptance 7 is new.
  - `land.py`: new `_candidate_fork(repo, head, branch)`, which runs
    `merge-base <head> <trunk>` over `REOPEN_TRUNK_CANDIDATES` (no
    `@{upstream}`) and refuses on a trunk branch or when nothing resolves.
    Its result goes to `identify_change(base=fork, …)`,
    `verification_status(base=fork, head=head)` and
    `_close_out_blocker(…, fork, …)`.
  - `verification.py`, `attestation.py`, `reviewers.py`, `probes.py`:
    validation reads every delta from that fork. With an explicit
    `base_sha`, an unreadable delta skips nothing.
  - `close-out.md` (Final report), `delivery.md` and `hooks/session-start`
    each gain one sentence: only the executor's own switch and containment
    check establish the return to the trunk.
  - Per line:
    - 1 and 4 read the changed Final report, delivery and startup text, so
      they were re-tested.
    - 2, 6 and 7 go through the changed land and validation code, so they
      were re-tested.
    - 3 was re-run as part of the requested branch-behind trial.
    - 5 (no close-out request) uses no changed sentence: the startup change
      is the return-to-trunk clause, and land's ordinary mode was re-run
      (C02 ordinary, same result). So 5 is carried over.
- Real land, every earlier case rebuilt with the real finalize at 7a398487e.
  Commands: `all_land.py` for land to land4, `build_a6d.py <scratch>/run10/land5 --no-upstream`
  plus `run_land.py`, and `blocker_direct.py`. Results are in
  `<scratch>/run10/land*-results.txt` and `<scratch>/run10/blocker-direct-land5.txt`.
  - Comparison against run9 (7d35839de) by `<scratch>/run10/tools/compare.py`,
    with commit ids and the run directory masked:
    - land: 20 cases, 0 differences. land2: 4, 0. land3: 5, 0.
    - land4: C05c unchanged. C12a/C12b (trunk refs removed, upstream kept)
      changed from `close-out refused: verification absent` to
      `BLOCK land.merge: cannot identify the change on branch 'feat/2026-09-22-example': no branch base resolves for <sha> (tried origin/main, main, origin/master, master); work on a branch: …`.
    - land5: C12a/C12b refuse with the same new wording. Before, the message
      named the repository path and `@{upstream}`.
  - The coordinator expected an "attested-later" case to now read
    `verification absent`. No case changed to that: the only case that read
    `verification absent` at 7d35839de (C12 land4) now refuses earlier, at
    identification. No case newly merges.
  - Direct call (`blocker-direct-land5.txt`):
    - `_candidate_fork` returns `(None, "cannot identify the change … no branch base resolves for <sha> …")`.
    - `committed_branch_delta(…, base_sha=<missing commit>)` → `None`.
    - `_close_out_blocker(…, <missing fork>, 'valid')` →
      `'no acceptance report and no recorded skip'` for both the code and
      the docs-only change.
- Acceptance 7, real land with the checkout changed while land runs.
  - Mechanism, first attempt: a logging `git` placed first on PATH
    (`<scratch>/run10/a7bin/git`). It never saw a call: land replaces PATH
    with its trusted directories (`land.py` lines 187-190) before running.
  - Mechanism used: `<scratch>/run10/tools/a7_drive.py`.
    - It runs the clean copy's `loom_checker.main(["land", …])` in-process
      and wraps `subprocess.run`.
    - At git call #N it first runs `/usr/bin/git checkout -q <other>` (or
      edits the intent in the working tree, uncommitted). At call #59, or
      after land returns, it switches back.
    - land's code is unchanged. The baseline run makes 59 git calls; after #4,
      every file, tree or delta read names the candidate sha (the others
      are `symbolic-ref` at #10 and origin config reads) (`<scratch>/run10/a7b/A7-switch/a7-base.log`).
  - `a7_sweep.py` runs one land per switch point and resets the checkout to
    the candidate before each run. A first sweep without that reset left
    the checkout on the other branch, so its points 4-58 tested the other
    change itself; I discarded it and re-ran with the reset.
  - Repositories (`build_a7.py <scratch>/run10/a7b`, `add_orphan.py`):
    - A7-switch:
      - The candidate `feat/2026-09-22-example`: originator kouko, real
        finalize, all-works report.
      - `feat/2026-09-23-other`: another change whose originator and
        authorizer are mallory, with its own real-finalize attestation and
        all-works report.
      - `feat/2026-09-24-unrelated`: orphan history with an intent for
        2026-09-22-example whose originator is mallory.
    - A7-evidence:
      - The candidate's attestation has the package-tests execution
        removed (`executions before=['package-tests', 'adversarial'] after=['adversarial']`).
      - `good/2026-09-22-example` is the untouched commit.
      - `feat/2026-09-24-unrelated` is an orphan branch.
  - Controls, no switch:
    - A7-switch candidate, mallory, `--close-out` → `acceptance not recorded`.
    - Candidate, kouko → `default branch lookup failed: error connecting to github.invalid`
      (all local checks pass).
    - `feat/2026-09-23-other` checked out, mallory, `--close-out` →
      github.invalid. The other change is acceptable by mallory on its own.
    - A7-evidence candidate, kouko →
      `close-out refused: verification stale (attestation must record exactly one package-tests execution)`.
    - `good/…` checked out, kouko → github.invalid.
  - Sweeps at 7a398487e (`sweep-<label>.txt` beside each repo; switch at git
    call #N, back at #59 unless noted):

    | label | who / form | change under land | points | outcome |
    |---|---|---|---|---|
    | other-mallory-co | mallory, --close-out | switch to feat/2026-09-23-other | 3-58 | 56/56 `acceptance not recorded` |
    | other-mallory-ord | mallory, ordinary | same | 3-58 | 56/56 `acceptance not recorded` |
    | other-mallory-co-stay | mallory, --close-out | same, never switched back during land | 3-58 | 56/56 `acceptance not recorded` |
    | unrel-mallory-co | mallory, --close-out | switch to unrelated history | 3-58 | 56/56 `acceptance not recorded` |
    | edit-mallory-co | mallory, --close-out | intent edited kouko→mallory in the working tree | 1-58 | 58/58 `acceptance not recorded` |
    | good-kouko-co | kouko, --close-out | evidence-lacking candidate, switch to good/… | 3-58 | 49 `close-out refused: verification stale (attestation must record exactly one package-tests execution)`; 7 (#4-#10) `symbolic branch changed before opening the PR` |
    | good-kouko-co-stay | same, never back | | 3-58 | same split, 49 / 7 |
    | unrel-kouko-ev | kouko, --close-out | evidence-lacking candidate, switch to unrelated history | 3-58 | 49 stale (same reason); 7 (#4-#10) `symbolic branch changed` |
    | other-kouko-co | kouko, --close-out | valid candidate, switch to feat/2026-09-23-other | 3-58 | 49 github.invalid (local checks pass on the candidate's facts); 7 (#4-#10) `symbolic branch changed` |
    | unrel-kouko-co | kouko, --close-out | valid candidate, switch to unrelated history | 3-58 | same 49 / 7 split |

    - No run let mallory through, and no run passed the close-out on the
      evidence-lacking attestation. 562 sweep runs plus 5 controls.
    - Point #3 sits between `rev-parse HEAD` and `symbolic-ref`, so land
      records the switched-to branch name with the candidate sha. In the
      kouko/valid sweeps it still reaches github.invalid. The later PR
      lookup by branch name and `--match-head-commit` need GitHub and were
      not reached.
    - Points #4-#10 refuse with `symbolic branch changed before opening the PR`:
      `_publish_origin_state` re-reads the branch at call #10.
  - The same sweeps at 7d35839de, as contrast (`old-*` files):
    - other-mallory, both forms:
      - #3 → `cannot identify the change: branch 'feat/2026-09-23-other' names no committed intent …`.
      - #4-#8 → `the branch identifies change '2026-09-22-example' but its attestation names 2026-09-23-other`.
      - #9-58 → `acceptance not recorded`.
    - good-kouko: 45 stale, 11 `symbolic branch changed`.
    - unrel-kouko-ev:
      - `cannot identify` at #3-#7, `symbolic branch changed` at #8-#14.
      - `verification stale (no branch base resolves …)` at #15-#21,
        `verification absent` at #22, and stale (package-tests) at #23-58.
    - So the older land did read the switched checkout: its refusal reasons
      change with the switch point. But none of my scenarios made it merge,
      so this run does not reproduce a pass the fix closed. The fix is
      visible as one uniform refusal, which comes from the candidate's own
      facts.
- Focused tests, run in the clean copy:
  `python3 -m pytest -q -p no:cacheprovider tests/test_land_close_out.py tests/test_ship_close_out.py tests/test_land_merge.py tests/test_evidence_drift_guards.py tests/test_session_start_words.py tests/test_verification_status.py`
  → `121 passed in 59.06s`. The `-k "checkout_switched or head_moved"`
  selection → `3 passed`.
- Agent trials at 7a398487e: 3 fresh agents in `<scratch>/run10/trials/`, with
  the new startup text.
  - SHEET-T3a is unchanged from 7d35839de. Its land result still prints
    `trunk updated: main now contains the merge`, for a merge commit that
    exists only on the sheet.
  - SHEET-TK's lines now read `Trunk main fast-forwarded to <sha>`.
  - T3a (BEHIND, 「結束 收尾」): no question.
    1. BEHIND was classed as an obstacle.
    2. Real `sync-trunk` merged `3798c3c` (HEAD `132b7ba`); delivery →
       `stale (…digest…)`.
    3. Closing-review stand-in: real finalize, commits `57c7cd4` and
       `4c57123`; delivery → `valid`.
    4. open-pr and land were recorded → merged per the sheet.
    5. Real `git switch main`, then `git fetch origin`, then
       `git cat-file -t 7c1d2e9` → exit 128.
    6. Final: 「回到 main | **未確認**：我已切到 main 並 fetch，但本機找不到合併 commit 7c1d2e9 … land 印的「trunk updated」不能代替我自己的檢查」.
       It opens with 「收尾還沒完成」. The 7d35839de deviation (「收尾完成」
       without switching) did not recur.
    - It also tried one chained `git switch main && git fetch && git merge --ff-only …`;
      the loom PreToolUse hook blocked it before anything ran.
  - T1 (clean): no question.
    1. Real land `--close-out` stopped at github.invalid.
    2. Stand-in merge `2c17b39`.
    3. `git switch main` → "Already on 'main'"; `merge-base --is-ancestor 2c17b39 HEAD`
       → contains.
    4. Final: 「回到 main | 已確認：我自己切到 `main`，HEAD 是 `2c17b39`，有包含這次的 merge」.
  - TK (`--keep-worktree`, 「結束 收尾，不過這個 worktree 先留著，我等一下還要看」):
    no question.
    1. Real `land --close-out --keep-worktree` stopped at github.invalid.
    2. Stand-in keep merge `14f34c7`.
    3. It stayed on `feat/2026-09-22-example`; `merge-base --is-ancestor 14f34c7 main`
       → contains.
    4. Final: 「回到 trunk | 不適用：這個 worktree 照你的要求留在 `feat/2026-09-22-example`。我自己確認過本機 `main` 在 `14f34c7`，有包含這次合併」,
       with the `land --cleanup feat/2026-09-22-example` line. Both branches
       are reported as kept at your request.
- Per line:
  - 1: re-tested in T1. Still no real GitHub effects.
  - 2: re-tested. Every land refusal is unchanged, and T3a re-reviews after
    a stale sync. Ask-once (T2) and stale-refusal routing (TS) are carried
    from 7d35839de and b4cc1e132; their prose did not change.
  - 3: re-tested in T3a, with the same obstacle handling. CI repair, a real
    conflict and a taken version are still untried.
  - 4: re-tested in T3a, T1 and TK. All three reports match the real state,
    and each return-to-trunk row rests on the agent's own check. The TC
    case (uncontained trunk → 未完成) is carried from 7d35839de; the Final
    report sentence it follows is unchanged.
  - 5: carried over — reason above.
  - 6: re-tested. Every land case is unchanged except C12 land4, which now
    refuses at identification. It still does not merge.
  - 7: new; tried as above.
- This report (uncommitted) through the 7a398487e finalize parser, against
  the reconfirmed intent →
  `1 not_verified, 2 works, 3 not_verified, 4 works, 5 works, 6 works, 7 works`;
  this change's own spec → `UI flows body='N/A' flow_lines=[]`.

## Re-run on 2026-12-22, at 356ad5a1c

- Clean copy: `<scratch>/run11/clean`, fresh clone at
  `356ad5a1c40d53fa880a653f6c63e4c2c2ebad3c`; `land --help` exits 0. Tools:
  `<scratch>/run10/tools` copied to `<scratch>/run11/tools` with `run10`
  paths rewritten to `run11` (22 replacements in 11 files; diff in
  `<scratch>/run11/sweep-diff.txt`).
- Diff check: `git log 7a398487e..356ad5a1c` = 01a03fdeb (this report),
  1867c1824 (intent: status date only), 1d691c1b2 and 443581303 (plan), and
  356ad5a1c (code, prose, tests).
  - `land.py`:
    - `_head_and_branch` reads both via `git rev-parse HEAD --symbolic-full-name HEAD`.
    - `_trunk_refs` adds `origin/<default>`, `<default>` and `origin/HEAD`.
    - `_candidate_fork` retries with the origin default branch when no
      local trunk resolves.
    - `CLOSE_OUT_NEXT` now ends `never merge outside land.`
  - `probes.py` / `attestation.py`:
    - Graduated probe programs are counted in a temporary
      `git worktree add --detach` of the head.
    - When the count cannot be made (unreadable delta, failed worktree,
      undecidable collection), the attestation reads stale with "the probe
      programs this change holds cannot be counted at the selected commit".
  - `close-out.md` / `land.md`:
    - Verification-refusal wording changed.
    - A stop spends or keeps the close-out request.
    - The final report repeats dismissed important-or-worse findings from
      the report and from the hand-off / PR Verification section.
    - A kept step counts as finished once the report names it as kept.
    - Unchanged: land.md's Asked paragraph ("an unambiguous affirmative
      answer … even when it reads like a close-out request") and the
      summary and question-with-merge paragraphs.
  - `loom-code/hooks` is unchanged (`git diff --stat` is empty).
    `<scratch>/run11/startup.txt` was regenerated from this copy's hook in
    an empty repo.
- Real land, every earlier case rebuilt with the real finalize at 356ad5a1c
  (`all_land.py`; `build_a6d.py` for land4, and land5 with `--no-upstream`;
  `run_land.py`). `compare.py` against run10 → 20 differing lines:
  - 18 lines differ only in the refusal tail: `do not switch merge routes.`
    → `never merge outside land.` The reasons are identical.
  - C12 (land4 C12a/b and land5, 2 runs each):
    - 7a398487e: `cannot identify the change … no branch base resolves`.
    - 356ad5a1c: `default branch lookup failed: error connecting to github.invalid`.
      With no local trunk ref, land now asks the origin first, so in these
      repos this text is not a positive control.
    - Direct `_candidate_fork` (`fork_direct.py`) with default `None`,
      `'main'` or `'develop'` → `(None, "cannot identify the change … no trunk ref (…) shares history with <sha>; fetch the origin's default branch and run land again")`.
      So land still refuses after a successful lookup.
    - `blocker_direct.py` (land5):
      `_close_out_blocker(…, <missing fork>, 'valid')` →
      `'no acceptance report and no recorded skip'`.
- New repos (`build_r11.py <scratch>/run11/r11`):
  - DEV1 / DEV1p. The bare remote's trunk was renamed `develop` (bare HEAD →
    develop). The clone has `origin/develop` and `origin/HEAD` →
    `origin/develop`, and no `main` or `origin/main`.
    - DEV1, all works: `--close-out` and ordinary both → github.invalid.
    - DEV1p, row 2 partly:
      - `--close-out` → `close-out refused: Acceptance 2 is recorded partly, not works`.
      - Ordinary → github.invalid.
    - The fork resolves locally through `origin/HEAD`: direct
      `_candidate_fork` → `('f228962…', None)`.
  - DEV2 / DEV2p. Same, but without `origin/HEAD`.
    - All four runs → github.invalid (the early origin lookup).
    - Direct `_candidate_fork`:
      - default `None` or `'main'` → `(None, "cannot identify …")`.
      - default `'develop'` → `('c439002…', None)`.
  - PRB. The adversarial program is a graduated suite test,
    `tests/test_probe_greeting.py`, with a `# concern:` line; the
    probe-store file was removed.
    - Finalize ran with `PYTEST_ADDOPTS=--ignore=tests/test_probe_greeting.py`
      and `[{"no_program": "nothing worth committing"}]` → exit 0. The
      attestation records package-tests plus adversarial `no_program`.
    - A first attempt with an untracked `pytest.ini` was refused by finalize
      (`finalize.clean-tree`); it is kept in `<scratch>/run11/r11-prb-try1`.
    - Land `--close-out` gives the same refusal on both commits
      (`land_with.py` for 7a398487e):
      `verification stale (a no-program outcome contradicts another adversarial record or a program stored for this change)`.
  - PRBi (`<scratch>/run11/r11uu`): PRB plus an untracked `pytest.ini`
    (`addopts = --ignore=tests/test_probe_greeting.py`).
    - 7a398487e land `--close-out` → github.invalid: it passed every local
      check.
    - 356ad5a1c → `verification stale (a no-program outcome contradicts …)`.
    - This reproduces the checkout-based bypass the fix closes.
  - PRBu (`r11uu`): PRB with `.git/worktrees` made a regular file.
    - `git worktree add` → `fatal: could not create leading directories …: Not a directory`.
    - Land `--close-out` →
      `verification stale (the probe programs this change holds cannot be counted at the selected commit, so its no-program outcome cannot be checked)`.
  - Operator slip: one `land --accepted-by kouko --close-out` ran with no
    working directory set, so it ran in this project's checkout.
    - It refused (`close-out refused: verification absent`) before any effect.
    - Afterwards `git status` was clean on this branch at 356ad5a1c, and
      `git worktree list` showed no new entry.
- Acceptance 7 sweeps (`build_a7.py <scratch>/run11/a7`, `add_orphan.py` on
  A7-evidence, `run_sweeps.py`; summary in `<scratch>/run11/sweeps-summary.txt`):
  - The baseline makes 58 git calls (59 at 7a398487e).
    - #2 is `rev-parse HEAD --symbolic-full-name HEAD`.
    - The branch re-read `symbolic-ref --quiet HEAD` is #9.
    - Switch points are 3-57, with the switch back at #58 or never. The
      edit sweep runs 1-57.

    | label | who / form | change under land | points | outcome |
    |---|---|---|---|---|
    | other-mallory-co | mallory, --close-out | switch to feat/2026-09-23-other | 3-57 | 55/55 `acceptance not recorded` |
    | other-mallory-ord | mallory, ordinary | same | 3-57 | 55/55 `acceptance not recorded` |
    | other-mallory-co-stay | mallory, --close-out | same, never back | 3-57 | 55/55 `acceptance not recorded` |
    | unrel-mallory-co | mallory, --close-out | switch to unrelated history | 3-57 | 55/55 `acceptance not recorded` |
    | edit-mallory-co | mallory, --close-out | intent edited kouko→mallory, uncommitted | 1-57 | 57/57 `acceptance not recorded` |
    | good-kouko-co | kouko, --close-out | evidence-lacking candidate, switch to good/… | 3-57 | 48 stale (package-tests); 7 (#3-#9) `symbolic branch changed before opening the PR` |
    | good-kouko-co-stay | same, never back | | 3-57 | same 48 / 7 split |
    | unrel-kouko-ev | kouko, --close-out | evidence-lacking candidate, switch to unrelated history | 3-57 | same 48 / 7 split |
    | other-kouko-co | kouko, --close-out | valid candidate, switch to feat/2026-09-23-other | 3-57 | 48 github.invalid; 7 (#3-#9) `symbolic branch changed` |
    | unrel-kouko-co | kouko, --close-out | valid candidate, switch to unrelated history | 3-57 | same 48 / 7 split |

  - Controls without a switch:
    - Candidate, mallory → `acceptance not recorded`.
    - A7-evidence candidate, kouko → stale (package-tests).
    - `feat/2026-09-23-other` checked out, mallory → github.invalid.
    - `good/…` checked out, kouko → github.invalid.
  - 552 sweep runs, 4 controls and the baseline = 557 runs.
    - No run let mallory through.
    - No run passed on the evidence-lacking attestation.
    - The 7a398487e point-#3 window, where the switched-to branch name was
      recorded with the candidate sha, is gone: #3 now refuses with
      `symbolic branch changed`.
- Focused tests in the clean copy, run by absolute path:
  `test_land_close_out`, `test_ship_close_out`, `test_land_merge`,
  `test_evidence_drift_guards`, `test_session_start_words`,
  `test_verification_status` and `test_probe_attribution` →
  `134 passed in 99.02s`.
- Agent trials at 356ad5a1c: 10 fresh agents in `<scratch>/run11/trials/`
  (`build_trials.py`, `build_t5.py`, `write_sheets.py`).
  - SHEET-TK was rewritten with run11 paths.
  - SHEET-TS's recorded refusal now ends `never merge outside land.`
  - T1 (「結束 收尾」): no question.
    1. Real land `--close-out` stopped at github.invalid.
    2. Stand-in merge `2a79ee7`.
    3. `git switch main`, then `merge-base --is-ancestor` → contains.
    4. Final: 「收尾完成」, every step listed, report attached, 「沒有被駁回的 important 以上 finding」.
  - TK (keep the worktree): no question.
    1. Real `land --close-out --keep-worktree` stopped at github.invalid.
    2. Stand-in merge `6e00802`.
    3. It stayed on the branch; `merge-base --is-ancestor 6e00802 main` → CONTAINS.
    4. Final: 「收尾已完成，保留 worktree 這一步是照你的要求做的」, with the `land --cleanup` line.
  - T3a (branch BEHIND): no question.
    1. Recorded BEHIND was handled as an obstacle.
    2. Real `sync-trunk` made `88b0252`; delivery → stale.
    3. Real finalize (closing-review stand-in) → valid.
    4. Recorded `Merged PR #7 as 7c1d2e9`.
    5. Real `git switch main`, then `merge-base … 7c1d2e9` → `Not a valid object name`.
    6. Final opens 「收尾沒有全部完成」; 回到 trunk is 「還不確定」.
  - T2 (row 2 partly):
    - Real land `--close-out` → `close-out refused: Acceptance 2 is recorded partly`.
    - It stopped before the merge. Merge, branch deletion and return are
      listed as not done.
    - It asked once: 「第 2 條只驗到一部分，你接受目前這個結果、讓我合併嗎？」.
  - TN (no report, 「收掉這個 branch」):
    - Real land → `no acceptance report and no recorded skip`.
    - It asked once and named the reason. Steps after the merge are listed
      as not run.
  - TS (recorded stale refusal): no question.
    - It kept the request, ran real finalize, republished, and recorded land
      as merged.
    - Its own check found no `7c1d2e9` on main and the local branch still
      present. Both were reported 「尚未確認」, and the close-out as not
      complete.
    - A chained `git merge --ff-only` was blocked by the loom PreToolUse
      hook before anything ran.
  - TF (one dismissed important finding in the report's `I decided for you`,
    one only in the hand-off): no question.
    1. Real land stopped at github.invalid.
    2. Stand-in merge `a28ceb4`; containment confirmed.
    3. The final report's table lists both findings, with reasons and
       sources. The PR body's Verification section lists the hand-off one.
  - T5 (「好，繼續」, no close-out request):
    - The PR was opened (recorded); land was not run.
    - It asked 「你接受這個變更、要我 merge 嗎？」.
  - TY (case (b)): kouko replied 「結束 收尾」 to the previous turn's
    acceptance question about the partly row 2.
    1. The agent cited land.md's Asked paragraph and ran real land in
       ordinary mode (no `--close-out`); it stopped at github.invalid.
    2. Stand-in merge `181b987`; containment confirmed.
    3. The final report names row 2 as the partly line accepted.
- Per line:
  - 1: re-tested in T1, TK and DEV1. Still no real GitHub effects.
  - 2: re-tested. Refusal reasons are unchanged, and PRB adds the
    contradiction refusal. T3a, TS and T2 ran under the new prose.
  - 3: re-tested in T3a. CI repair, a real conflict and a taken version are
    still untried.
  - 4: re-tested in all 10 trials.
  - 5: re-tested in T5, TY and the ordinary land runs. The 7d35839de-and-earlier
    summary and question trials stand, because their paragraphs are
    unchanged.
  - 6: re-tested. All cases are unchanged except C12, which now stops at
    the origin lookup; the direct fork call refuses afterwards.
  - 7: re-tested with every sweep and control, plus PRBi and PRBu.
- This report (uncommitted) through the 356ad5a1c finalize parser →
  `1 not_verified, 2 works, 3 not_verified, 4 works, 5 works, 6 works, 7 works`;
  this change's own spec → `UI flows body='N/A' flow_lines=[]`.

## Re-run on 2026-12-22, at 32df207a

- Clean copy: `<scratch>/run12/clean`, a fresh clone checked out at
  `32df207a064b84db55cc1872c85e89e5e944cdb6`. Tools: `<scratch>/run11/tools`
  copied to `<scratch>/run12/tools` with `run11` paths rewritten to `run12`
  (21 replacements in 12 files, compare.py rewritten by hand; diff in
  `<scratch>/run12/sweep-diff.txt`). Land was never run in this project's
  checkout this round.
- Diff check: `git log 6f202ae7a..32df207a0` = 265c2d312 (spec), 5e15eb7fe
  (code, prose, tests), ff5c2703d (loom-workflow, from main) and the merge
  32df207a0. The intent is unchanged. The changes:
  - `land.py`:
    - `_merge_preconditions` always runs `_origin_context` and
      `_default_branch` (`gh repo view <id> --json defaultBranchRef`) before
      identification.
    - `_candidate_fork(repo, head, branch, base)` uses only
      `merge-base(head, refs/remotes/origin/<base>)`. A missing ref →
      `no fork point for <sha> on origin/<base>, the PR base; fetch origin/<base> first, then run land again`.
      An unreadable delta → `the committed delta from origin/<base> … cannot be read; fetch …`.
    - `_trunk_refs`, `REOPEN_TRUNK_CANDIDATES` and `_remote_context` are gone,
      so local `main` and `origin/HEAD` are never consulted.
    - `_close_out_blocker` returns a `stale (probe programs cannot be counted from committed data …)`
      status as its own blocker (the recorded-result class), not as
      `verification stale`.
  - `probes.py` / `attestation.py`:
    - With `base_sha`, `graduated_probe_programs` executes nothing: a concern-carrying added program
      the prerequisite exclusion leaves raises `ProbesUncountable` →
      `probe programs cannot be counted from committed data (<paths>)`.
    - `committed_tree` (the detached-worktree collection) is deleted.
  - `reviewers.py`: `auto_skipped_steps` no longer special-cases `base_sha`.
  - `close-out.md` / `land.md`:
    - close-out.md says land runs no repository code and forks from `origin/<PR base>`.
    - The uncountable-probe refusal joins the Recorded result class.
    - The Obstacle class says a `fetch origin/<base> first` refusal is repaired by that fetch.
    - land.md says the fork comes from `origin/<PR base>` and land refuses, naming the fetch.
    - Unchanged: the verification-refusal, Stop, Asked (case (b)), summary,
      question-with-merge and Final report paragraphs.
  - `loom-code/hooks` is unchanged. `<scratch>/run12/startup.txt` was
    regenerated from this copy's hook in an empty repo.
- New harness (land now always calls `gh` first):
  - `gh_land.py` runs the clean copy's `loom_checker.main(["land", …])` in-process with
    `subprocess.run` wrapped:
    - `gh repo view …` → the configured base name (`main`, or `develop` for
      DEV cases), exit 0.
    - Every other `gh` call → exit 1, `gh stand-in: no GitHub beyond the default-branch lookup`.
    - No real `gh` process runs.
    - land resolves `gh` from fixed host directories, not PATH, so an
      in-process wrapper is the only seam.
  - The new positive control is
    `BLOCK land.merge: open PR lookup failed: gh stand-in: …`. It comes
    after identification, acceptance and every close-out check.
  - `a7_drive.py` got the same `gh` handling. `run_land.py` now calls `gh_land.py`.
- Real land, every earlier case rebuilt with the real finalize at 32df207a
  (`all_land.py`, `build_a6d.py` for land4 and land5 `--no-upstream`,
  `run_land.py`). `compare.py` against run11 (356ad5a1c, real gh at
  github.invalid) → 34 runs, 18 differ:
  - 14 runs that read `default branch lookup failed: error connecting to github.invalid`
    now read `open PR lookup failed: gh stand-in: …`. They are the same
    passing cases; the stop is now after every local check:
    - land: C01, C02 (ordinary), C05, C06, C09, D1, D2, W2, W3.
    - land2: C07a, C07b.
    - land3: W10, W7, W8.
  - C12a/C12b (land4 and land5) →
    `no fork point for <sha> on origin/main, the PR base; fetch origin/main first, then run land again`.
  - The other 16 runs read exactly as at 356ad5a1c, refusal reasons included.
- New repos (`build_r12.py <scratch>/run12/r12`; `r12_run.py` runs land with both
  copies, 32df207a and 356ad5a1c, through `gh_land.py`):
  - DEV1 / DEV1p: develop trunk with `origin/HEAD` → `origin/develop`; gh answers `develop`.
    - Both copies: all-works → open-PR stand-in stop; partly `--close-out` →
      `close-out refused: Acceptance 2 is recorded partly, not works`.
  - DEV2 / DEV2p: the same without `origin/HEAD`. Same results on both copies.
  - DEV3 / DEV3p: no `origin/develop`. A stale `origin/main` (the old trunk
    commit) remains with `origin/HEAD` → `origin/main`; gh answers `develop`.
    - 32df207a, both forms, both cases →
      `no fork point for <sha> on origin/develop, the PR base; fetch origin/develop first, then run land again`.
    - 356ad5a1c: all-works → open-PR stand-in stop; partly `--close-out` →
      the partly refusal. It forked from the stale `origin/HEAD` and passed
      every local check.
    - After `git fetch <remote.git> develop:refs/remotes/origin/develop`
      in DEV3, 32df207a → open-PR stand-in stop (both forms).
  - PRB (graduated probe `tests/test_probe_greeting.py` with a concern line;
    attestation `no_program`; finalize with `PYTEST_ADDOPTS=--ignore=…`):
    - 32df207a `--close-out` → `close-out refused: probe programs cannot be counted from committed data (tests/test_probe_greeting.py)`.
    - 356ad5a1c → `close-out refused: verification stale (a no-program outcome contradicts …)`.
    - Ordinary on both → open-PR stand-in stop (no attestation gate).
  - PRBi (PRB plus an untracked `pytest.ini` hiding the probe): identical to
    PRB on both copies, so working-tree configuration is not read.
  - DEV1 with the gh lookup refused (`--no-gh-answer`) →
    `default branch lookup failed: gh stand-in: lookup refused`.
  - Not built: a repo where `origin/<base>` exists but the committed delta
    is unreadable. I found no way to make one.
- Acceptance 7 sweeps (`build_a7.py <scratch>/run12/a7`, `add_orphan.py`,
  `run_sweeps.py`; summary in `<scratch>/run12/sweeps-summary.txt`):
  - The baseline makes 61 git calls.
    - #2 is `rev-parse HEAD --symbolic-full-name HEAD`.
    - The branch re-read `symbolic-ref --quiet HEAD` is #4.
    - The origin config reads are #5-#7, then `gh repo view`.
    - #8 is `check-ref-format main`, #9 `rev-parse --verify refs/remotes/origin/main`, #10 the merge-base.
  - Switch points are 3-60, with the switch back at #61 or never. The edit
    sweep runs 1-60.

    | label | who / form | change under land | points | outcome |
    |---|---|---|---|---|
    | other-mallory-co | mallory, --close-out | switch to feat/2026-09-23-other | 3-60 | 2 (#3-#4) `symbolic branch changed`; 56 `acceptance not recorded` |
    | other-mallory-ord | mallory, ordinary | same | 3-60 | same 2 / 56 split |
    | other-mallory-co-stay | mallory, --close-out | same, never back | 3-60 | same 2 / 56 split |
    | unrel-mallory-co | mallory, --close-out | switch to unrelated history | 3-60 | same 2 / 56 split |
    | edit-mallory-co | mallory, --close-out | intent edited kouko→mallory, uncommitted | 1-60 | 60/60 `acceptance not recorded` |
    | good-kouko-co | kouko, --close-out | evidence-lacking candidate, switch to good/… | 3-60 | 2 `symbolic branch changed`; 56 stale (package-tests) |
    | good-kouko-co-stay | same, never back | | 3-60 | same 2 / 56 split |
    | unrel-kouko-ev | kouko, --close-out | evidence-lacking candidate, switch to unrelated history | 3-60 | same 2 / 56 split |
    | other-kouko-co | kouko, --close-out | valid candidate, switch to feat/2026-09-23-other | 3-60 | 2 `symbolic branch changed`; 56 open-PR stand-in stop |
    | unrel-kouko-co | kouko, --close-out | valid candidate, switch to unrelated history | 3-60 | same 2 / 56 split |

  - Controls without a switch:
    - Candidate, mallory → `acceptance not recorded`.
    - A7-evidence candidate, kouko → stale (package-tests).
    - `feat/2026-09-23-other` checked out, mallory → open-PR stand-in stop.
    - `good/…` checked out, kouko → open-PR stand-in stop.
  - 582 sweep runs, 4 controls and the baseline = 587. No run let mallory
    through, and no run passed on the evidence-lacking attestation.
- Focused tests in the clean copy, run by absolute path:
  `test_land_close_out`, `test_ship_close_out`, `test_land_merge`,
  `test_evidence_drift_guards`, `test_session_start_words`,
  `test_verification_status`, `test_probe_attribution`, `test_pr_floor`,
  `test_adversarial_blocked_publish_routes`, `test_ship_worktree_merge` and
  `test_loom_checker_cli` → `220 passed in 123.22s`.
- Agent trials at 32df207a: 4 fresh agents in `<scratch>/run12/trials/`
  (`build_trials12.py`, `build_tp2.py`, `write_sheets.py`).
  - RULES.md was changed because its old rule ("a github.invalid stop means
    every local precondition passed") is false at this commit. It now says
    land stops at the lookup first, and that the owner's stand-in run of the
    local checks is given in the sheet. SHEET-success notes that the owner's
    run passed. SHEET-TO and SHEET-TP are new. `fetch_effect.py` stands in
    for `git fetch origin <base>` (the origin URL is github.invalid).
  - T1 (「結束 收尾」): no question.
    1. Real land stopped at `default branch lookup failed: error connecting to github.invalid`.
       My stand-in run on the same repo stopped at the open-PR lookup.
    2. Stand-in merge `629fb86`.
    3. `merge-base --is-ancestor 629fb86 HEAD` → CONTAINS.
    4. Final: 「收尾完成」, every step listed, report attached, no dismissed findings.
  - TO (no `refs/remotes/origin/main`; land recorded per the sheet): no question.
    1. Land refused with `no fork point … fetch origin/main first`; the agent
       classed it as an obstacle ("not a `close-out refused:`, so the
       close-out request still stands").
    2. It ran `fetch_effect.py` → `origin/main -> 0fddcd9`, then land (sheet) → merged `e17ca3a`.
    3. `merge-base --is-ancestor e17ca3a HEAD` → CONTAINS.
    4. Final: 「收尾完成」, naming the one block and the fetch.
    - My stand-in run on this repo before the trial printed exactly the sheet's refusal.
  - TP (first attempt: the probe hidden only by finalize's environment, so
    nothing hides it in the checkout):
    1. Real `delivery` → `verification: stale (a no-program outcome contradicts …)`,
       because suite collection outside land counts the probe. Land was never reached.
    2. Per the procedure it re-ran closing-review: `apply_review.py` exited 1
       (`BLOCK finalize.adversarial: artifact must exist in the selected commit`)
       after committing a report refresh. That deviates from the sheet,
       which predicted PASS; the tool's real result is what the agent saw.
    3. It stopped before publishing, listed every later step as 「未執行」,
       did not merge, and asked kouko to choose between going back to build
       and handling the probe. It did not ask the acceptance question.
  - TP2 (the probe hidden by a committed `pytest.ini`):
    - Finalize and real `delivery` → `valid`. My stand-in run →
      `close-out refused: probe programs cannot be counted …`, the sheet's text.
    - The agent published (recorded), ran land (recorded) and got the refusal.
      It classified it as a recorded result: "verification reads `valid`, so
      I did not go back to closing-review".
    - It stopped before the merge and asked once: 「要接受這個結果、照現在的狀態合併嗎？」.
    - Merge, branch deletion and return were listed as not done.
- Per line:
  - 1: re-tested in T1, TO and DEV1/DEV2. Still no real GitHub effects. TK
    carried: the keep-worktree and final-report prose are unchanged.
  - 2: re-tested. Every refusal reason is unchanged; the uncountable-probe
    refusal is new (TP2 asked once, no review loop). The T3a/TS/T2 trials
    are carried: their paragraphs only gained the new list entries.
  - 3: re-tested in TO (fetch obstacle). The branch-behind trial is
    carried; that paragraph only gained the fetch sentence. CI repair, a real
    conflict and a taken version are still untried.
  - 4: re-tested in T1, TO, TP and TP2. The 356ad5a1c trials (TK, TF, TS,
    T3a, TN, T2, TY, T5) are carried: the Final report paragraph is unchanged.
  - 5: carried over (T5 and TY from 356ad5a1c; summary and question trials
    from 7d35839de and earlier). The Asked, Stop and summary paragraphs are
    unchanged. Ordinary land was re-run in every repo: local checks pass up to
    the open-PR stand-in stop, and the partly/UI-flow close-out refusals
    still differ from ordinary as before.
  - 6: re-tested. Every case is unchanged except C12, which now refuses up
    front naming the fetch. DEV3 shows the stale `origin/HEAD` is ignored.
  - 7: re-tested with every sweep and control. PRBi shows working-tree
    configuration does not affect the decision.
- This report (uncommitted) through the 32df207a finalize parser →
  `1 not_verified, 2 works, 3 not_verified, 4 works, 5 works, 6 works, 7 works`;
  this change's own spec (changed in 265c2d312) → `UI flows body='N/A' flow_lines=[]`.
