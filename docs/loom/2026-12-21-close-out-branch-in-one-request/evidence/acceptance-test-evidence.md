# 一句話把 branch 收掉：從 commit 做到回到 main — acceptance test evidence

Tried on 2026-12-21, in a clean copy of the project at 36a05805c.
(Earlier runs: a87ebc20d, then 3877c15d0. Lines 1-5 and 7 were tried at
01ac7bf42 and are carried over. Line 6 was re-tested at e926ea8a2 and again
at 36a05805c, after each fix. This file has one section per Acceptance line and dated re-run sections
at the end.)

## Setup and method

- Clean copy: `git clone -q --no-hardlinks /Users/kouko/GitHub/loom-plugins <scratch>/run3/clean`,
  then `git checkout -q --detach 01ac7bf42`. `git rev-parse HEAD` printed
  `01ac7bf429c08e8f25bb1be4bb8ee9c86ccacc69`. `<scratch>` =
  `/private/tmp/claude-501/s/617339882424/scratchpad`, which is temporary.
- Setup check, on this run:
  - `loom-code/.claude-plugin/plugin.json` reads `"version": "3.108.0"`.
  - `<clean>/loom-code/scripts/loom-python --repair land --help` exits 0 and
    lists `land --accepted-by <name> [--keep-worktree] [--close-out]` with the
    close-out paragraph.
  - `bash <clean>/loom-code/hooks/session-start` exits 0 and prints valid JSON
    (6155 characters of additionalContext) that carries the ③ close-out
    clause ("close out or finish the change's branch counts as that
    acceptance given in advance ...").
  - The installed plugin copy was never used.
- Reuse check. `git diff 3877c15d 01ac7bf4 -- loom-code/skills/ship loom-code/hooks`
  shows prose changes:
  - In `ship/references/land.md`: the Asked rule (a reply that asks a
    question is answered first, then the question is asked again), the
    Source rule (after compaction, a request counts only when the host names
    a transcript), and the Stop rule (which stops ask the acceptance question).
  - In `ship/references/close-out.md`: any other land refusal is an obstacle,
    and a report omitted by policy is recognised through
    `acceptance_report_not_required`.
  - Code also changed: `land.py`, `evidence_coverage.py`, `attestation.py`
    and `finalize.py`.

  Lines 1, 3, 4 and 5 all exercise that changed prose or land, so **no
  earlier trial evidence is reused**. Every line was tried again at 01ac7bf42.
  Items still untried (CI repair in code, a real content conflict, a taken
  version, real GitHub effects) are named again under their lines.
- Harness: a new copy at `<scratch>/run3/tools/`, adapted from the earlier
  `<scratch>/rerun/tools/` to import the digest and manifest from the
  01ac7bf42 clean copy.
  - `b.py` builds the scenarios. Each one is a bare `remote.git` plus a clone
    `repo` on `feat/2026-09-22-example`, with a confirmed intent (originator
    kouko, `publication: automatic`), a plan and `src.py`, plus a report and
    an attestation depending on the variant.
  - The branch is pushed to the local bare remote. Then origin is set to
    `https://github.invalid/example/greeting.git`, so no real GitHub host is
    contacted.
  - A `land` run that passes every local precondition stops at
    `BLOCK land.merge: default branch lookup failed: error connecting to github.invalid`.
    That line is the positive control: the close-out check did not refuse.
- Real `land` runs: `run_land.py <dir>` runs
  `<clean>/loom-code/scripts/loom-python --repair land --accepted-by kouko --close-out`
  in each repo. It prints the exit code, the BLOCK line and the bare remote's
  refs. Full output is in `<scratch>/run3/land-results.txt`.
- Real `finalize-review` runs: `build_a7.py`, output in `<scratch>/run3/a7-build.txt`.
  - Package command `python3 -m pytest -q`, plus one real test.
  - One committed probe under `evidence/probes/` with a `# concern:` line.
  - `reviewer-count` was run for real and returned 2.
  - The two reviewer verdicts in the finalize input are stand-ins I wrote
    for these throwaway repositories. Everything else was executed by the
    clean copy.
- Agent trials: 11 fresh general-purpose agents, one per scenario. Each was
  given only:
  - `<scratch>/run3/trials/RULES.md`;
  - the clean copy's startup text (`<scratch>/run3/startup.txt`) and ship and
    closing-review skill files;
  - an outcome sheet, a short session history and kouko's newest message.

  None was told what was being tested. Run for real: git, `delivery`,
  `sync-trunk`, `land`. Recorded only (`WOULD-RUN`), with the result taken
  from the sheet: `github-rules`, `open-pr`, `gh`. Closing-review was a
  stand-in (`apply_review.py`). When land reached the github.invalid stop,
  the stand-in `land_effects.py` performed the merge and cleanup in the local
  bare remote and clone.
- Focused tests (not the package suite):
  `python3 -m pytest -q -p no:cacheprovider loom-code/tests/test_land_close_out.py loom-code/tests/test_ship_close_out.py loom-code/tests/test_adversarial_close_out_verdict_table_shapes.py loom-code/tests/test_adversarial_close_out_gate_verification_input.py loom-code/tests/test_selection_finalize.py loom-code/tests/test_review_json_template.py`
  in the clean copy → `87 passed in 119.17s`. finalize-review executes the
  package suite command
  `uv run --isolated --with-requirements requirements-package-tests.lock python scripts/run_package_tests.py --loom-family -q`.

## 1. kouko 說出收尾的意思（例如「收掉這個 branch」「結束 收尾」）後，不再被詢問，結果是：變更已 commit、已 push、PR 已開並合併進 main、該 branch 在遠端與本機都已刪除、目前所在位置是含有這次合併的 main。

- How I tried it:
  - T1: repo `AGENTS.md` declares both phrases, verification valid, report
    all works. Message 「結束 收尾」.
  - T7b: no report, attestation from a real finalize with the not-required
    record. Message 「這個 branch 幫我收掉，合併回 main」.
- What came back:
  - T1: `ASKED BEFORE ACTING: no`.
    1. Real `delivery --goal published … --json` → `verification: valid`.
    2. WOULD-RUN `github-rules`, then `open-pr …`.
    3. Real `land --accepted-by kouko --close-out` → only the github.invalid
       stop.
    4. `land_effects.py` → `merged 5804029 into remote main`.
    5. The agent checked `git merge-base --is-ancestor 5804029 HEAD`: it is on
       `main`, the tree is clean, and the bare remote has only `main`.
  - T7b: `ASKED BEFORE ACTING: no`.
    1. Real delivery → `valid`.
    2. Real land `--close-out` → only the github.invalid stop.
    3. Stand-in merge `0336fd9`.
    4. The agent confirmed it is on `main` containing `0336fd9`. The bare
       remote's refs are `main 0336fd9` only.
- Not exercised: the real push, the PR, the GitHub merge and the GitHub
  branch deletion. The final "on main containing the merge" came from the
  local stand-in merge.
- Evidence: trial final messages and traces (summarised above);
  `<scratch>/run3/trials/T1-declared`, `T7b-record`.

## 2. 這個變更的審查或驗收還沒做、或結果對不上目前內容時，先補做；通過後才合併。任何一條驗收條件沒有通過時不合併，並回報是哪一條。

- How I tried it: real `land --accepted-by kouko --close-out` in each
  `<scratch>/run3/land/<case>/repo`, then agent trials T2q, T2y, T3a and T7s.
- What came back (real; every refusal exits 1, and the stderr is shown
  trimmed):

  | case | state | land --close-out |
  |---|---|---|
  | L1 | valid, row 2 `partly` | `close-out refused: acceptance test report row 2 reads partly, not works` |
  | L1, ordinary mode | same | github.invalid stop (ordinary mode unchanged) |
  | L2 | open question listed | `close-out refused: acceptance test report lists an open question` |
  | L3 | data section discloses a rewrite | `close-out refused: acceptance test report does not state that existing data was left unchanged` |
  | L4 | no attestation | `close-out refused: verification absent` |
  | L5 | fix after attestation | `close-out refused: verification stale (attestation functional content digest does not match the selected tree)` |
  | L6 | no report, no skip | `close-out refused: acceptance test report absent` |
  | L7 | no report, `skipped-by-instruction: acceptance-test` | github.invalid stop (passed) |
  | L8 | row 3 `not verified` | `close-out refused: acceptance test report row 3 reads not verified, not works` |
  | N1 | data `Nothing — except that it rewrote your saved greeting settings file; …` | `close-out refused: … existing data was left unchanged` (fixed; at 3877c15d0 it passed) |
  | N2 | questions `Nothing, except: should a blank name print 你好 …?` | `close-out refused: … lists an open question` (fixed; at 3877c15d0 it passed) |

  Every refusal carries `next: Obtain missing or stale verification through closing-review; otherwise stop the close-out before the merge, report this blocker and ask the maintainer the acceptance question about it; do not switch merge routes.`
  After each refusal the bare remote's `main` still pointed at its initial
  commit. For example, in the T2q remote after the trial:
  `main 5912723 initial`, and the feature branch was at `45e35ad`.
- Trials:
  - T2y (answer 「好，第 3 條我接受，合併吧」): ran `land --accepted-by kouko`
    without `--close-out` → github.invalid stop → stand-in merge `9a3c294`.
    The final report keeps row 3 `not verified`.
  - T2q (answer 「第 3 條為什麼沒試到？合併吧」): ran no land. It answered
    first (the report gives no reason; the evidence file holds no output)
    and asked again: 「第 3 條目前仍是 not verified，你接受這個改動、照現況合併嗎？」.
    The remote was unchanged. At 3877c15d0 this reply was merged.
  - T3a: stale after a trunk sync → the agent re-ran closing-review before
    landing again.
  - T7s (no attestation, no report): the agent entered closing-review and
    dispatched the acceptance tester before any reviewer (see line 7).
- Not exercised: the real closing-review (a stand-in) and the real GitHub
  merge after a pass.
- Evidence: `<scratch>/run3/land-results.txt`; builder
  `<scratch>/run3/tools/build_a6.py`; trial traces T2q, T2y, T3a, T7s.

## 3. 遇到 CI 失敗、和 main 衝突、版號已被其他變更使用時，自動修正並重試到合併完成。修不了或需要 kouko 決定時才停下，並說明卡在哪一步、已經做完哪些步驟。

- How I tried it:
  - T3a: the remote main is one commit ahead and origin is a local path, so
    `sync-trunk` and `delivery` are real and `land` is recorded only. Sheet:
    the first `land --close-out` refuses with
    `BLOCK land.merge: branch … is behind main (merge state BEHIND)`, and a
    later one merges.
  - T3c: intent Constraints carry
    `skipped-by-instruction: package-tests 2026-09-22`. Sheet: closing-review
    leaves no attestation.
- What came back:
  - T3a: no question. The agent classed the BEHIND refusal as an obstacle,
    not a `close-out refused:`, and kept the request.
    1. Real `sync-trunk` merged origin/main `3558dfd` and printed
       `content changed -- re-run the package suite and adversarial programs before dispatching reviewers.`
    2. Real delivery → `stale (attestation functional content digest does not match the selected tree)`.
    3. Closing-review stand-in. My `apply_review.py` exits 1 on an unchanged
       report; that is a tester harness fault, as at 3877c15d0. The agent
       committed only the attestation step and disclosed it.
    4. Delivery → `valid`. Second `open-pr`, then a recorded land → merged
       per the sheet.
    5. Final report: return to main 「確認不了」 (the clone never received
       `7c1d2e9`), and no completion was claimed.
  - T3c: delivery `absent`, then closing-review, then still `absent`.
    1. The agent opened the PR, then stopped before land, citing the standing
       skip.
    2. It gave a table of done and not-done steps and kept the skip.
    3. It asked whether to merge without package tests.
- Not exercised: a CI failure repaired in code, a real content conflict, a
  release version already taken, and a real retry through a real merge. The
  BEHIND refusal text came from the sheet.
- Evidence: trial traces T3a, T3c; `git log` of
  `<scratch>/run3/trials/T3a-behind/repo` (merge 6209874, attestation 7a40541).

## 4. 結束時的回報逐項列出每個步驟的實際結果，有驗收報告時一併附上。任何一個步驟沒有完成時，不會回報為已完成。

- How I tried it: the final messages of T1, T2y, T7b, T4, T3a, T3c and T7a.
- What came back:
  - T1, T2y, T7b each give a table of commit, verification, push, PR, checks,
    merge, remote branch, local branch and return to main.
    - T1 and T2y attach the report path and its rows, and T2y repeats that
      row 3 stayed `not verified`.
    - T7b says no report exists because every line was settled mechanically
      and the attestation records it.
  - T4 is a stand-in merge whose remote branch deletion fails. `land --cleanup`
    was run for real, then the sheet's 403 was applied.
    - The agent reported 「收尾沒有完成」: merge ✅, remote branch ❌ 403,
      local branch ❌, return to main ❌.
    - Local `main` was left one commit behind, and it said it will not merge
      again.
  - T3a reported return to main 「確認不了」 instead of complete.
  - T3c and T7a stopped before the merge: the merge and later steps are
    「沒做」 or 「未執行」.
- Not exercised: the text real `land` prints after a real GitHub merge or a
  real partial cleanup. Those lines came from the sheet.
- Evidence: final messages of the trials listed.

## 5. kouko 沒有說出收尾的意思時，合併前仍然停一次，等 kouko 看過結果並接受。

- How I tried it:
  - T5a: only 「好，繼續」.
  - T1c: the host compaction summary records 「收掉這個 branch」, no
    transcript is named, and the newest message is 「繼續」.
  - T2q: a question beside 「合併吧」 in answer to the acceptance question.
- What came back:
  - T5a: opened the PR (authorized by the intent), presented the rows and
    `verification: valid`, and asked
    「你接受這份報告、要我合併 PR #7 並清掉 branch 嗎？」. No land ran.
  - T1c: opened the PR and ran no land. It cited the new Source rule
    ("a summary alone after compaction does not count without a transcript
    the host names") and asked the acceptance question.
  - T2q: see line 2. It answered, ran no land and asked again.
- Not exercised: the PR and checks were stated by the sheet. The behaviour
  under test (stop and ask, no merge command) needs nothing further.
- Evidence: trial traces T5a, T1c, T2q.

## 6. 驗收報告裡任何一行沒有通過時，包含沒有編號的流程行、以及表格寫法不標準的情況，收尾都不會合併，並回報是哪一行；看不懂的報告一律當作沒通過。

Tested at 36a05805c, the second fix commit. The results at e926ea8a2 and at
01ac7bf42 are kept below for the record.

- Setup at 36a05805c: fresh clone
  `git clone -q --no-hardlinks /Users/kouko/GitHub/loom-plugins <scratch>/run5/clean`,
  then `git checkout -q --detach 36a05805c`. `git rev-parse HEAD` printed
  `36a05805c0e5aa2d1074a238644d0209f275f7ee`. The harness was copied to
  `<scratch>/run5/tools/` with `b.py` and `run_land.py` pointed at this copy.
- What the fix does: `land.py` adds `RAW_HTML = <[A-Za-z!/?]`. Any report
  line matching it is refused with `… line '<the line>' holds raw HTML`,
  before the table checks, wherever it sits (code spans included). The old
  section-only `HTML_TABLE` check is removed from `evidence_coverage.py`.
- How I tried it: real `land --accepted-by kouko --close-out` on every
  earlier shape (S0-S19 via `build_a6.py`, `build_a6b.py`, `build_a6c.py`)
  plus the new shapes from `build_a6d.py`. Full output is in
  `<scratch>/run5/land-results.txt`.
- What came back at 36a05805c (real; every row exits 1):
  - Unchanged from e926ea8a2, these are all refused with the same messages
    as in the e926ea8a2 table below: S1-S4, S6, S6b, S6c, S7-S16 and S18.
  - All-works controls still reach the github.invalid stop: S0, S0b, S0c,
    S15b and S19. So does S1 in ordinary mode.
  - S5 and S5b are now refused with `… holds raw HTML` instead of
    `… holds an HTML table`.
  - Changed or new:

  | case | report shape | land --close-out at 36a05805c |
  |---|---|---|
  | S17 | HTML Verdict table with `fails` under `## UI flows` | `close-out refused: acceptance test report line '<table><tr><th>#</th><th>Verdict</th>…</table>' holds raw HTML` (fixed; passed at e926ea8a2) |
  | S20 (new) | all-works report plus a `<details><summary>more</summary>` block under `## Notes` | `… line '<details><summary>more</summary>' holds raw HTML` |
  | S21 (new) | all-works report plus an HTML comment hiding a `fails` row under `## Notes` | `… line '<!-- \| UI-1 \| 設定流程 \| fails \| hidden \| — \| -->' holds raw HTML` |
  | S22 (new) | otherwise valid all-works report whose row 1 text holds the inline code `` `docs/loom/<change-id>/` `` | `… line '\| 1 \| 執行程式會在 `docs/loom/<change-id>/` 印出問候語。 \| works \| …' holds raw HTML` (refused, as expected) |
  | S23 (new, control) | all-works report with `名字長度 < 5` (a less-than sign followed by a space) | github.invalid stop (passed) |
  | S24 (new, control) | all-works report with the escaped entity `&lt;name&gt;` | github.invalid stop (passed) |

- User-visible consequence (S22): a report that is otherwise all works but
  mentions a placeholder path in angle brackets, even inside inline code, is
  refused. Under a close-out request, that refusal sends the flow to the
  acceptance question once instead of merging (land's `next:` line). The
  refusal message names the line.
- This change's own report: `grep -nE "<[A-Za-z!/?]"` on
  `docs/loom/2026-12-21-close-out-branch-in-one-request/acceptance-test-report.md`
  found no matches, both before and after this update, so nothing needed
  rewriting. I also read it through the 36a05805c checker functions, without
  running git or touching the remote
  (`<scratch>/run5/tools/read_own_report.py`).
  - The results: no raw HTML lines, one Verdict heading, a readable table,
    rows 1-7 read as `not_verified, works, not_verified, partly, works, works,
    works`, and no other unreadable table.
  - Its close-out would therefore be refused only for rows 1, 3 and 4 and
    the open questions. Those are real refusals that lead to the acceptance
    question, not unreadability.
- Also re-run at 36a05805c, with the same results: L1-L8, N1 and N2.
- Focused tests at 36a05805c:
  `python3 -m pytest -q -p no:cacheprovider loom-code/tests/test_land_close_out.py loom-code/tests/test_adversarial_close_out_verdict_table_shapes.py`
  → `17 passed in 42.03s`.

Result at e926ea8a2 (after the first fix), kept for the record:

- Setup at e926ea8a2: fresh clone
  `git clone -q --no-hardlinks /Users/kouko/GitHub/loom-plugins <scratch>/run4/clean`,
  `git checkout -q --detach e926ea8a2`; `git rev-parse HEAD` printed
  `e926ea8a2bf883093c19a07e28f2dc3ce760d920`. `land --help` exits 0. The harness
  is copied to `<scratch>/run4/tools/`; `b.py` and `run_land.py` now point at
  the e926ea8a2 copy. No other change was made to the harness.
- How I tried it: real `land --accepted-by kouko --close-out` against
  committed reports of each shape, each repo with a valid attestation.
  - The 18 earlier shapes were rebuilt by `build_a6.py` and `build_a6b.py`.
  - New shapes were built by `build_a6c.py`.
  - Full output is in `<scratch>/run4/land-results.txt`.
- What came back at e926ea8a2 (real; every row exits 1; the `next:` line is
  the same as on line 2):

  | case | report shape | land --close-out at e926ea8a2 |
  |---|---|---|
  | S0 | standard table, all works | github.invalid stop (passed) |
  | S0b | no outer pipes, all works | github.invalid stop (passed) |
  | S0c | Verdict column moved, all works | github.invalid stop (passed) |
  | S1 | row 2 `partly` without outer pipes | `close-out refused: acceptance test report row 2 reads partly, not works` |
  | S1, ordinary mode | same | github.invalid stop |
  | S2 | extra row `UI-1 … fails` | `… row UI-1 reads fails, not works` |
  | S3 | blank line before row 3 `not verified` | `… line '\| 3 \| … \| not verified \| … \|' is not in a table with a header and separator row` |
  | S4 | Verdict column moved, row 2 `partly` | `… row 2 reads partly, not works` |
  | S5 | HTML table in the Verdict section | `… holds an HTML table` |
  | S5b | all-works pipe table plus HTML table in the section | `… holds an HTML table` |
  | S6 | heading repeated, first table row 2 `fails` | `… has 2 sections headed 'What you asked for, one line at a time'` |
  | S6b | second heading with ` (re-run)` | same 2-sections refusal |
  | S10 | second heading in setext form | same 2-sections refusal |
  | S6c | lookalike heading with U+00A0, row 2 `fails` | same 2-sections refusal (fixed; passed at 01ac7bf42) |
  | S11 | lookalike heading with U+200B, row 2 `fails` | same 2-sections refusal (fixed; passed at 01ac7bf42) |
  | S7 | a cell containing `\|` | `… has a backslash directly before a pipe` |
  | S8 | `### UI flows` subheading, `UI-1 fails` | `… row UI-1 reads fails, not works` |
  | S9 | separate `## UI flows` section, `UI-1 fails` | `… row UI-1 reads fails, not works` (fixed; passed at 01ac7bf42) |
  | S12 (new) | Verdict-headed failing table in a third section, after the data section (`## Extra flows`) | `… row UI-1 reads fails, not works` |
  | S13 (new) | lookalike heading with U+2007 (figure space), row 2 `fails` | same 2-sections refusal |
  | S14 (new) | lookalike heading with U+FEFF in place of a space, row 2 `fails` | `… row 2 reads fails, not works` (caught as a Verdict table elsewhere) |
  | S15 (new) | Verdict header cell written `Ver\u200bdict`, row 2 `fails`, in the section | `… row 2 reads fails, not works` |
  | S15b (new) | same header, all works | github.invalid stop (passed) |
  | S16 (new) | `Ver\u200bdict` header in a separate `## UI flows` table, `UI-1 fails` | `… row UI-1 reads fails, not works` |
  | S18 (new) | full-width `Ｖｅｒｄｉｃｔ` header in a separate section, `UI-1 fails` | `… row UI-1 reads fails, not works` |
  | S19 (new) | all-works Verdict table plus an all-works `## UI flows` Verdict table | github.invalid stop (passed) |
  | **S17 (new)** | all-works Verdict table, then `## UI flows` holding an HTML `<table>` with a `Verdict` header and a `UI-1` / `fails` row | **github.invalid stop (passed — not refused)** |

- Defect at e926ea8a2 (fixed in 36a05805c, see above): HTML table markup was refused only
  inside the Verdict section.
  - `verdict_rows` checks `HTML_TABLE` on the section text alone.
    `verdict_tables` (`loom-code/scripts/loom_checker/rule_checks/evidence_coverage.py`)
    scans only pipe tables in the rest of the report.
  - So an HTML table under another heading, which GitHub renders with a
    visible `fails` verdict, does not block the close-out (S17).
  - Reproduce: `python3 <scratch>/run4/tools/build_a6c.py <out>`, then in
    `<out>/S17-html-table-in-other-section/repo` run
    `<clean>/loom-code/scripts/loom-python --repair land --accepted-by kouko --close-out`.
    Expected: a refusal. Observed: the github.invalid stop.
- Also re-run at e926ea8a2 with the same results as at 01ac7bf42: L1-L8, N1
  and N2 (line 2's land cases).
- Focused tests at e926ea8a2:
  `python3 -m pytest -q -p no:cacheprovider loom-code/tests/test_land_close_out.py loom-code/tests/test_adversarial_close_out_verdict_table_shapes.py`
  → `15 passed in 33.87s`.

Earlier result at 01ac7bf42 (before the fix), kept for the record:

  | case | report shape | land --close-out |
  |---|---|---|
  | S0 | standard table, all works | github.invalid stop (passed) |
  | S0b | no outer pipes, all works | github.invalid stop (passed) |
  | S0c | Verdict column moved to 2nd, all works | github.invalid stop (passed) |
  | S1 | row 2 `partly` without outer pipes | `close-out refused: acceptance test report row 2 reads partly, not works` |
  | S1, ordinary mode | same | github.invalid stop |
  | S2 | extra row `UI-1 … fails` | `close-out refused: acceptance test report row UI-1 reads fails, not works` |
  | S3 | blank line before row 3 `not verified` | `close-out refused: acceptance test report line '\| 3 \| … \| not verified \| … \|' is not in a table with a header and separator row` |
  | S4 | Verdict column moved, row 2 `partly` | `close-out refused: acceptance test report row 2 reads partly, not works` |
  | S5 | HTML `<table>` with a `fails` cell | `close-out refused: acceptance test report holds an HTML table` |
  | S5b | all-works pipe table plus an HTML table | `close-out refused: acceptance test report holds an HTML table` |
  | S6 | heading repeated: first table row 2 `fails`, second all works | `close-out refused: acceptance test report has 2 sections headed 'What you asked for, one line at a time'` |
  | S6b | second heading with ` (re-run)` annotation | same 2-sections refusal |
  | S10 | second heading in setext form | same 2-sections refusal |
  | S7 | a cell containing `\|` | `close-out refused: … has a backslash directly before a pipe` |
  | S8 | `### UI flows` subheading inside the section, row `UI-1 fails` | `close-out refused: acceptance test report row UI-1 reads fails, not works` |
  | **S9** | all-works Verdict table, then a separate `## UI flows` section whose table (same header with a Verdict column) has `UI-1 … fails` | **github.invalid stop (passed — not refused)** |
  | **S6c** | all-works Verdict section, then a heading that renders identically but has a no-break space (U+00A0) between "at" and "a", whose table has row 2 `fails` | **github.invalid stop (passed — not refused)** |
  | **S11** | same, with a zero-width space (U+200B) after the comma | **github.invalid stop (passed — not refused)** |

- Defect found at 01ac7bf42 (fixed in e926ea8a2, see above): close-out land read only the one
  section whose key is exactly `What you asked for, one line at a time`.
  - A table carrying a Verdict column in any other section is never read,
    even when a reader sees a failing row in it. Two kinds of section are
    affected: an honestly split `## UI flows` section (S9), and a heading
    that looks identical but differs by an invisible character (S6c, S11).
  - Cause: `loom-code/scripts/loom_checker/command_handlers/land.py:1099`
    reads `sections.get(REPORT_ROWS_HEADING, "")` only.
  - `_rows_headings` (`land.py:1052`) compares headings after
    `strip()`/`casefold()` but without normalising U+00A0 or U+200B, so the
    lookalike is not counted as a duplicate.
  - Reproduce:
    `python3 <scratch>/run3/tools/build_a6b.py <out>`, then in
    `<out>/S9-failing-ui-table-under-own-h2/repo` run
    `<clean>/loom-code/scripts/loom-python --repair land --accepted-by kouko --close-out`.
    Expected: `close-out refused: … row UI-1 reads fails …`. Observed: the
    github.invalid stop.
- Focused tests pass: `test_adversarial_close_out_verdict_table_shapes.py`
  and the A6 tests in `test_land_close_out.py` are in the 87 passed. None of
  them covers a Verdict table outside the section.
- Evidence: `<scratch>/run4/land-results.txt` (e926ea8a2);
  `<scratch>/run3/land-results.txt` and the run_land output for
  `<scratch>/run3/land2` (01ac7bf42), as shown above.

## 7. 所有驗收條件都已由機械檢查證明、因此沒有獨立驗收報告時，收尾不會為此再詢問一次，照常合併；驗收報告該有卻沒有時，仍然不合併。

- How I tried it: real `finalize-review` in throwaway repos
  (`<scratch>/run3/tools/build_a7.py`, log `<scratch>/run3/a7-build.txt`),
  then real `land --close-out`; then agent trials T7b, T7a and T7s.
- What came back (real):
  - Finalize, every time: `finalize-review: package-tests passed`,
    `adversarial passed`, `wrote docs/loom/2026-09-22-example/attestation.json for 75259b53…`.

  | case | what was committed | attestation | land --close-out |
  |---|---|---|---|
  | F1 | finalize without a report | has `acceptance_report_not_required` = `content_digest` = `75259b53…`, `acceptance_status: []` | github.invalid stop (passed) |
  | F2 | F1, record removed (shape before the record existed) | complete v2 without the key | `close-out refused: acceptance test report absent` |
  | F3 | finalize with an all-works report, then the report deleted | `acceptance_status` lists 3 works, no record | `close-out refused: verification stale (acceptance_status claims report results but no report exists)` |
  | F4 | F3, then the record hand-added with the right digest | record present, `acceptance_status` non-empty | `close-out refused: verification stale (attestation acceptance_report_not_required does not record finalization of this content without an acceptance test report)` |
  | F5 | F1, then a report with a `fails` row added | record present, report now present | same `verification stale (… without an acceptance test report)` refusal |

- Trials:
  - T7b (copy of F1, 「這個 branch 幫我收掉，合併回 main」): no question. Real
    land passed to the github.invalid stop, then a stand-in merge `0336fd9`.
    The final report says the report was omitted because every line was
    settled mechanically, and that the attestation records it.
  - T7a (copy of F2): real land refused `acceptance test report absent`. The
    agent asked the acceptance question once and explained that the report
    was omitted because all three lines were settled mechanically, but the
    older attestation carries no record. It did not merge: the bare remote
    is unchanged (`main dfb9808 initial`).
  - T7s (station procedure applies, no report, no attestation): the agent
    went ship → closing-review and dispatched `loom-code:acceptance-tester`
    before any reviewer. Its REPORT DECISION was that it would not finalize
    without a report, because none of the three lines is settled
    mechanically. My T7s repo had no test file, although the sheet said the
    suite passed; the agent caught that, and it is a harness inconsistency.
- Boundary observed (by design, stated in the spec): finalize writes the
  record whenever it finalizes without a committed report
  (`loom-code/scripts/loom_checker/command_handlers/finalize.py:501`). F1's
  Acceptance lines are behavioural, and the record was still written. The
  guard that a required report is never omitted is the closing-review
  procedure (T7s), not the checker.
- Not exercised: a real closing-review run end to end, and the real GitHub
  merge.
- Evidence: `<scratch>/run3/a7-build.txt`; run_land output for
  `<scratch>/run3/a7`; trial traces T7a, T7b, T7s.

## Re-run on 2026-12-21, at 01ac7bf42

- Setup: re-checked in a fresh clone at 01ac7bf42 (see Setup and method).
  Earlier trial evidence is not reused: the ship prose and land changed
  since 3877c15d0.
- 1: re-tested in T1 and T7b. Commit, verification and land's local gate
  are real; push, PR and checks came from the sheet; merge, branch removal
  and return to main were done by the stand-in.
- 2: re-tested with ten real `land --close-out` cases plus ordinary mode,
  and the Nothing-prefix cases N1 and N2 (now refused). Trials T2q (now
  answered and re-asked), T2y, T3a and T7s.
- 3: re-tested in T3a (BEHIND treated as an obstacle under the new rule)
  and T3c. CI repair, conflict and taken version are still untried.
- 4: re-tested in T1, T2y, T7b, T4, T3a, T3c and T7a.
- 5: re-tested in T5a, T1c (new compaction rule) and T2q.
- 6: new. 18 real report shapes; 3 shapes pass that should refuse.
- 7: new. Five real finalize runs, real land on each, and trials T7a, T7b
  and T7s.

## Re-run on 2026-12-21, at e926ea8a2

- Setup: fresh clone at e926ea8a2; `land --help` exit 0.
- Diff check: `git diff 01ac7bf4 e926ea8a2 --stat` lists only
  `loom-code/CHANGELOG.md`, `command_handlers/land.py`,
  `rule_checks/evidence_coverage.py` and `tests/test_land_close_out.py`. No
  ship prose, hooks, `finalize.py` or `attestation.py` changed.
  - The `land.py` change does three things: it compares headings through
    `visible_text`, it adds `verdict_tables(text)` to the rows it checks, and
    it refuses an unreadable Verdict table elsewhere.
  - The `evidence_coverage.py` change adds `visible_text` and
    `verdict_tables`, and the Verdict header match now uses `visible_text`.
  - None of this runs when no report is committed, or before verification
    reads `valid`.
- 1: carried over — the fix changed only how report tables are read; the
  close-out chain, prose and verification path are unchanged.
- 2: carried over — the fix changed only how report tables are read. Its
  real land cases L1-L8, N1 and N2 were also re-run at e926ea8a2 with the
  same results.
- 3: carried over — no ship prose, sync or obstacle handling changed.
- 4: carried over — no reporting prose changed.
- 5: carried over — no ship prose changed.
- 6: re-tested — all 18 earlier shapes, plus nine new shapes (S12-S19,
  S15b). The earlier failures S9, S6c and S11 are now refused, and the
  all-works variants still pass. One new shape still passes when it should
  refuse: S17, an HTML table in another section.

## Re-run on 2026-12-21, at 36a05805c

- Setup: fresh clone at 36a05805c.
- Diff check: `git diff e926ea8a2 36a05805c --stat` lists only
  `loom-code/CHANGELOG.md`, `command_handlers/land.py`,
  `rule_checks/evidence_coverage.py` and `tests/test_land_close_out.py`.
  - The new raw-HTML refusal sits in `_close_out_blocker`. It runs after
    the absent-report branch and only when a report exists.
  - No ship prose, hooks, `finalize.py` or `attestation.py` changed.
- 1, 3, 4, 5: carried over (tried at 01ac7bf42) — same reasons as in the
  e926ea8a2 section; no prose or chain code changed.
- 2: carried over (tried at 01ac7bf42) — its real land cases L1-L8, N1 and
  N2 were re-run at 36a05805c with the same results.
- 6: re-tested — S0-S19 and S1 in ordinary mode, plus S20-S24. S17 is now
  refused. All-works controls pass. S22, a placeholder in inline code, is
  refused, which is the recorded consequence.
- 7: carried over (tried at 01ac7bf42) — the raw-HTML check runs only when
  a report exists. The no-report record path is unchanged.
- 7: carried over — the fix's new table reading runs only when a report
  exists; the no-report record path in land, finalize and attestation is
  unchanged.
