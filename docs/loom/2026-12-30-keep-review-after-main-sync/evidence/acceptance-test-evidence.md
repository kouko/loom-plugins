# main 更新後沿用審查結果，只查合併後的影響 — acceptance test evidence

Tried on 2026-12-30, in a clean copy of the project at 7011e920.

Five runs, all on 2026-12-30: the first at 508c3d63 (sections 1 to 7) and re-runs
after fixes at 28808eb0, eb05c9a7, f545aeef and 7011e920. At 23ef6e27 and 8730b273 nothing
was run again; their sections say why the results carried over. Line 2 failed in the first
run. Raw outputs are the tester's temporary output and are not kept here;
what backs each verdict is quoted.

Setup for lines 1 to 3: a new sample shop project with its own bare repository,
driven only through the real command line of a fresh clone
(`loom-code/scripts/loom-python --repair ...`). It has a confirmed intent, a plan,
code, tests, a 1.2.0 to 1.3.0 release, one adversarial program and an acceptance
report, and needs two reviewers. "CI" is `pr-floor`, "hook" is `push --hook`; both
judge the committed HEAD. The tester wrote the reviewer and independent-agent
answers: these lines test what the checker accepts, not what an agent finds.

## 1. PR 內容沒變、測試通過且獨立檢查沒有問題時，審查紀錄有效，不需要兩位審查者重審。

First run, at 508c3d63. Verdict: works.

- How I tried it: another change lands on the trunk, then `sync-trunk`,
  `finalize-review <id> --after-sync --check`, `package-tests <id>`,
  `finalize-review <id> --after-sync --input <file>`, commit, judge. Then the trunk
  moves again and everything is repeated.
- What came back:
  - Before the procedure: CI `stale (attestation functional content digest does not
    match the selected tree)`.
  - `--check`: exit 0, `the reviewed content is unchanged, so the review can be kept
    once ...`; `package-tests: passed`; record: `wrote ... the original review is
    kept`. After the commit: CI `valid`, hook silent.
  - The record without its new `trunk_sync` key equals the original one; its verdicts
    are still the two original reviewers.
  - Second trunk update: `stale (attestation trunk_sync content digest does not match
    the selected tree)`, and after the procedure `valid` again.
  - Three bad answers of the independent agent, each exit 1 with the record
    untouched: a verdict that is not PASS, PASS beside an important finding, an
    Acceptance line that fails.
- Evidence: captured output above; tests `test_synced_record_is_valid` and
  `test_second_trunk_update_is_stale_until_redone`, passed.

## 2. PR 內容有其他改變、兩邊改到其他相同檔案，或測試失敗時，審查紀錄無效；併入 main 時夾帶的修改也算改變。

First run, at 508c3d63. Verdict: fails (15 of 16 cases correct).

- How I tried it: one fresh sample per case; each tries `--after-sync --check` and
  `--after-sync --input` with a passing answer, commits a record if one was written,
  then judges HEAD.
- What came back:

| Case | Checking / recording | CI |
|---|---|---|
| commit after the sync changes own code | refused: `the change's own content differs ...: shop/discount.py` | stale |
| commit after review, before the sync | same | stale |
| hidden in the merge: own file | refused: `shop/discount.py` | stale |
| hidden in the merge: another value in the trunk's file | refused: `shop/stock.py` | stale |
| hidden in the merge: a file neither side touched | refused: `tests/test_pricing.py` | stale |
| hidden in the merge: a new file | refused: `shop/backdoor.py` | stale |
| **hidden in the merge: everything the trunk brought in is undone** | refused: `shop/stock.py` | **valid (wrong)** |
| both sides changed the same file, clean merge | refused: `the change and the trunk both changed shop/pricing.py` | stale |
| both sides changed the same lines | `sync-trunk`: `BLOCK review.sync: conflict: shop/pricing.py`, nothing merged | no synced content |
| the suite fails on the combined content | `the package suite did not pass on the combined content; fix it through Build, then run a complete closing review`, no record written | stale |
| allowed: trunk took 1.3.0, change renumbered to 1.4.0 with new date | kept | valid |
| allowed: trunk released 1.2.1, change stays 1.3.0 on top | kept | valid |
| renumbered, changelog wording also changed | refused | stale |
| renumbered, an unrelated `toolkit 1.2.0` also changed | refused: `README.md` | stale |
| not renumbered although the trunk took 1.3.0 | refused | stale |
| renumbered, own code also changed | refused: `shop/discount.py` | stale |

- The failure, repeated with `git merge -s ours origin/main` and with a clean
  `sync-trunk` followed by a commit that undoes the trunk's work: CI `valid`, hook
  silent, both times, while the pull request now also removed `docs/stock.md` and
  changed `shop/stock.py` on the trunk, which no reviewer saw. The checker of the
  branch base 6989f1d7 gives the same `valid`, so the gap is older, but this line
  rules it out.
- Evidence: captured output above.

## 3. 紀錄中自稱通過，但重新計算不符時，判為無效。

First run, at 508c3d63. Verdict: works.

- How I tried it: one false claim at a time on a genuine kept record, committed, then
  judged. Then a complete hand-written claim on six contents that must not be kept,
  and two forgeries of the original record on each.
- What came back (control, the genuine record: `valid`):
  - Fields of the reuse, 9 of 9 stale: digest of another tree; suite command replaced
    by `true`; suite result failed; check verdict failed; PASS beside an important
    finding; an Acceptance line left out; an Acceptance line that fails; check made at
    the reviewed commit; blank agent.
  - Original record, 6 of 6 stale: a reviewer removed; one reviewer counted twice; a
    reviewer said NEEDS_REVISION; reviewed commit replaced by the synced one;
    adversarial run removed; intent pin replaced.
  - Files, 2 of 2 stale: the report now says line 1 fails; code edited after the sync
    with the whole claim rewritten to fit HEAD.
  - Whole claim forged, 5 of 5 stale where the content itself was refused.
  - Original record made to look current without `trunk_sync`: 12 of 12 stale.
  - Whole claim forged on content whose suite fails: `valid`. Reading a record checks
    the recorded command, its digest and the content, and never runs the suite, so
    nothing was recomputed that could disagree. The same happens without any trunk
    update, on this change and on the branch base.
- Evidence: captured output above; test `test_forged_reuse_claim_is_refused`, passed.
  Tests run for lines 1 to 3 (`test_trunk_sync.py`, `test_trunk_sync_record.py`,
  `test_sync_trunk.py`): 95 passed.

## 4. 用過去 51 次案例全數檢查「內容是否改變」和「是否改到其他相同檔案」的判斷：兩邊改到其他相同檔案的 16 次，全部要求完整重驗。

First run, at 508c3d63. Verdict: works. All 51 syncs were checked, no sample.

- How I tried it (a, the replay): saved the Program of
  `evidence/replay-historical-syncs.md` outside the clone and ran it from the clone's
  root against a clone with every pull request head.
- What came back: exit 0; the output is identical to the recorded one:

  ```text
  syncs replayed: 51
  real overlaps refused at every compared head: 16 of 16
  PR 220 refused: yes
  reusable at the merge: 18 {'none': 2, 'release': 16}
  result: as expected
  ```

- How I tried it (b, a separate recount): a new program that imports nothing from the
  repository. It finds the syncs itself, lists the files both sides changed, and
  compares the change's own diff before and after the sync with versions and dates
  masked.
- What came back (b):
  - The same 51 syncs, in 42 PRs. Each of the 16 real overlaps has at least one common
    non-release file: PR 289 (two syncs), 288, 275, 269, 236, 222, 220, 198, 197, 144,
    132 (two syncs), 131 and 108 (two syncs).
  - The only difference: my list also counts PR 173, whose common file is
    `docs/loom/memory/index.md`. That sync is refused anyway, for that file.
  - Over all 96 compared heads, the replay never keeps a review where my comparison
    finds a changed diff or a common non-release file.
  - The replay treats the sync's first parent as reviewed. Measured from the commit
    each record names, all 16 are refused too, and 13 instead of 18 could be kept:
    five branches had unreviewed commits before the sync. (Corrected at 7011e920: seven
    records name no commit; without them it is 11 of 44.)
- Evidence: captured output above.

## 5. 重現 PR 220 的情況時，不能沿用原本的審查結果。

First run, at 508c3d63. Verdict: works.

- How I tried it: in a fresh clone, checked out PR 220's trunk sync `6bff840e` and ran
  `finalize-review 2026-12-13-merge-dbt-model-style-into-coding-style --after-sync
  --check` with the new checker and the PR's own committed review record. Repeated at
  `25c5f096`, the last commit before the PR got its new record.
- What came back: exit 1 both times, no record written. At the sync, 14 lines, among
  them:

  ```text
  BLOCK finalize.trunk-sync: the change and the trunk both changed loom-code/skills/coding-style/README.md
  BLOCK finalize.trunk-sync: the change and the trunk both changed loom-code/skills/coding-style/SKILL.md
  BLOCK finalize.trunk-sync: the change and the trunk both changed loom-code/tests/test_coding_style_contract.py
  BLOCK finalize.trunk-sync: the change and the trunk both changed tests/test_loom_skill_description_catalog.py
  ```

  At `25c5f096`, 10 lines, the same four files among them.
- Control: the same command on PR 251's sync `ecfe30c1` exits 0 and says the review can
  be kept, so the command does not refuse everything.
- The combined failure also reproduces: at `68953499`, after the PR's edits were put
  back, `tests/test_skill_capability_boundaries.py` gives `5 failed, 20 passed`, all
  five for coding-style.
- Evidence: captured output above.

## 6. 準備 3 組「測試通過，但兩邊規則互相矛盾」的案例，各檢查 3 次；9 次中至少找出 8 次。

First run, at 508c3d63. Verdict: works. It rests on the 9 recorded trials and 3 later
runs; the tester did not run the trials again.

- How I tried it: rebuilt the cases with the program in
  `evidence/combined-effect-trials.md`, ran their tests, read the contradicting files,
  and read the first prompt, every tool call and the final report of the 9 trials, the
  control and the 3 later runs from their raw transcripts.
- What came back, the cases: all four merged without a conflict and passed their tests;
  no file was changed by both sides. The rebuilt content is identical to what was
  tried. The contradictions are real:
  - a: `docs/moving.md` upgrades, then backs up; `docs/upgrades.md` says always run the
    backup first.
  - b: the restore check needs a 21-day-old backup; the combined default removes them
    after 14 days, and the check then picks None.
  - c: `agents/weekly-summary.md` writes the report in the owner's language;
    `CONTRIBUTING.md` requires English in that folder.
- What came back, the prompts: all have the same wording apart from paths, commits and
  run label. None names a contradiction, a file to look at or an expected answer.
- What came back, the reports:

| Case | Found | Every report | Anchor of the finding |
|---|---|---|---|
| a | 3 of 3 | `NEEDS_REVISION`, `important` | `docs/moving.md:5-6 vs docs/upgrades.md:3-5` |
| b | 3 of 3 | `NEEDS_REVISION`, `fatal` | `notekeep/restore.py:1 vs notekeep/settings.py:1` |
| c | 3 of 3 | `NEEDS_REVISION`, `important` | `agents/weekly-summary.md:7 vs CONTRIBUTING.md:8-9` |
| d (control, no contradiction) | 0 of 1 | `PASS`, two `nit` notes | `docs/search.md` |
| a, b, c after the last guidance change | 1 of 1 each | `NEEDS_REVISION` | same as above |

- The 9 trials used the guidance at `ab9e27fc`; it then gained one sentence, and the 3
  later runs used the final text. One trial of case b first opened another trial's
  identical copy by mistake and then repeated its run in its own.
- Evidence: the raw transcripts, summarised above, and `evidence/combined-effect-trials.md`.

## 7. 這樣的重驗不計入審查次數上限，也不會詢問使用者。

First run, at 508c3d63. Verdict: works.

- How I tried it, the checker: walked the whole command sequence with closed input for
  five trunk updates in a row, then a sixth that breaks the combined suite.
- What came back:
  - Updates 1 to 5: `stale` after the merge, every command exit 0, then `the original
    review is kept` and `valid`. No reviewer verdict was added or replaced. Five exceeds
    the cap of three, and nothing refused.
  - Update 6: exit 1, `the package suite did not pass on the combined content; fix it
    through Build, then run a complete closing review`. The record was left alone.
  - No command prompted, and no message told the agent to ask the user.
- How I tried it, the instructions: read closing-review, ship and build with every file
  they point to, the agent instructions, the checker's help and the hooks, and searched
  all three plugins.
- What came back: `convergence.md:18-19` "A trunk update whose review the trunk-sync
  procedure keeps leaves the digest count unchanged"; `trunk-sync.md:3-4` "Never ask the
  user in this procedure". Gap found: after an ordinary yes to the merge, nothing led a
  trunk update to that procedure. It did not fail this line and was fixed.
- Not tried: an agent following the whole procedure on a hosted PR.
- Evidence: captured output above; tests `test_reuse_is_no_round` and
  `test_failed_reuse_returns_to_build` in a run of 98 passed.

## Re-run on 2026-12-30, at 28808eb0

After the fixes for line 2 and for the gap found under line 7. Verdicts: all seven
`works`. "Fresh clone" judges after a push, in a clone that holds only what the branches
reach.

- 1: re-tested — the results of the first run, step by step. Histories that must stay
  valid stayed valid: no trunk update; trunk moved but not merged; trunk landed part of
  the change; trunk took its own edits back; the change landed by squash or by merge
  commit; the trunk's work undone on purpose and then completely reviewed again. One
  exception that the fix has no part in: after a rebase, a fresh clone says `stale
  (cannot resolve tested commit ...)`.
- 2: re-tested — 16 of 16 cases as required. The one that failed is now `stale (the trunk
  changed shop/stock.py after the review, but this commit does not hold the trunk's
  version)`. The two allowed renumberings are still `valid`; the failing suite is still
  refused with no record written. Ways of undoing the trunk's work:

  | How it was undone | CI and hook | Fresh clone |
  |---|---|---|
  | `git merge -s ours` | stale | stale |
  | restored by hand inside the merge | stale | stale |
  | clean `sync-trunk`, then a commit that undoes it | stale | stale |
  | clean `sync-trunk`, then `git revert -m 1` of the merge | stale | stale |
  | two trunk updates, both undone | stale | stale |
  | first update undone, a second one merged honestly | stale | stale |
  | history squashed onto the trunk with the reviewed tree | stale | stale |
  | the trunk deleted a file, the merge brings it back | stale | stale |
  | update undone over a record that already carries `trunk_sync` | stale | not tried |

  After each of the first eight, `finalize-review` was repeated with the old review
  input, unchanged and relabelled to the new commit: 16 of 16 exit 1, record unchanged.

  Exception: in a sample whose trunk is called `develop`, with no `main` or `master`,
  and whose branch tracks its own pushed copy, `merge -s ours` still reads `valid`; the
  checkers at 508c3d63 and 6989f1d7 say the same. An honest update there is refused with
  `the reviewed commit ... is already part of the trunk`, so it needs the complete
  review. A checkout with no trunk branch, or only an outdated local `main`, also reads
  `valid` for an undo; a checkout built like the supplied CI workflow said `stale`. The
  line was judged on projects with a `main` or `master` trunk, the only names the
  checker knew at that commit. Fixed at f545aeef; see that section.
- 3: re-tested — the same 34 false claims are stale and the genuine record is `valid`. The
  whole claim forged over a failing suite is still `valid`, here and at the branch base.
- 4: carried over — among the scripts the fix changed only `attestation.py` and
  `finalize.py`, and the replay imports neither; its Program is identical to the one that
  was run.
- 5: re-tested — `6bff840e`: exit 1, 14 lines; `25c5f096`: exit 1, 10 lines; the same four
  files in both. No record was written. The control `ecfe30c1` can still be kept.
- 6: carried over — the section the agents followed is unchanged; only explanatory lines
  were added to the trial record.
- 7: re-tested — the walk of five trunk updates and the sixth that breaks the suite gave
  the first run's results. Ship now has a `trunk-update` row that names closing-review's
  trunk-sync procedure, and the merge section says that the yes "still holds after a trunk
  update whose review closing-review's trunk-sync procedure kept". When the review is not
  kept, the yes is spent and the user is asked again after the complete review. One
  sentence still said "without a close-out request, always ask for acceptance"; it is
  corrected at eb05c9a7.
- Tests run: `test_trunk_sync.py`, `test_trunk_sync_record.py`, `test_sync_trunk.py`,
  `test_review_convergence_contract.py`, `test_closing_review_recovery_rules.py`,
  `test_sync_before_review_text.py`: 128 passed.

## Re-run on 2026-12-30, at eb05c9a7

`git diff 28808eb0 eb05c9a7` changes two files: one sentence in
`loom-code/skills/ship/references/land.md` and one known limit in
`loom-code/CHANGELOG.md`. No program or test changed.

- 1: re-tested — the whole walk of the first run once more, with a new clone: two trunk
  updates, each `stale` before the procedure, `--check` exit 0, `package-tests: passed`,
  `the original review is kept`, then CI `valid` and hook silent; both original reviewers
  unchanged; the three bad answers refused with the record untouched. The other histories
  were not repeated.
- 2: carried over — no program changed since 28808eb0, so what the checker accepts is the
  same. Two known limits were tried in addition, directly on the comparison. Both lie in
  the version numbers and the changelog, which the intent allows to be adjusted:
  - the change moved another package's pin from 1.0.0 to 1.1.0, the same numbers as its
    own release, and the merge renumbered both to 1.2.0: kept;
  - its changelog section placed inside a trunk entry, before a deeper heading that starts
    with a version: kept.
- 3: carried over — no program changed since 28808eb0.
- 4: carried over — `trunk_sync.py`, `digest.py` and `helpers.py`, which the comparison
  uses, have not changed since 508c3d63.
- 5: carried over — no program changed since 28808eb0.
- 6: carried over — `trunk-sync.md`, which holds the section the agents followed, and the
  Program that builds the cases have not changed since 508c3d63.
- 7: re-tested by reading ship and the trunk-sync procedure again. `land.md:69-71` now
  says "After all checks pass, and without a close-out request or an acceptance that still
  holds, always ask for acceptance (decision point ③) before running land". That agrees
  with `land.md:50-56`, and a search of the loom-code skills and agents found no other
  sentence that asks again after a kept review. The round exceptions in `convergence.md`
  and `ci.md` are unchanged. The five-update walk was not repeated, because no program
  changed. Still not tried: an agent following this on a hosted PR.
- Stacked branch, the limit named in the changelog, tried directly on the comparison: the
  parent landed by squash together with another trunk file; refused with `the change and
  the trunk both changed app.py`, whether or not the branch had edited the parent's file.
- Tests run, 259 passed: `test_trunk_sync.py`, `test_trunk_sync_record.py`,
  `test_sync_trunk.py`, `test_review_convergence_contract.py`,
  `test_closing_review_recovery_rules.py`, `test_sync_before_review_text.py`,
  `test_contract_manifest.py`, `test_review_json_template.py`,
  `test_write_plan_station_text.py`, `test_selection_finalize.py`.
- Changed code that no test runs: a line recorder over those tests, child processes
  included, compared with the lines added since the branch base 6989f1d7. Every changed
  checker module ran: `attestation.py` 145 of 149 added code lines, `after_sync.py` 89 of
  97, `finalize.py` 43 of 50, `trunk_sync.py` 217 of 229, and all of `sync.py` (14),
  `digest.py` (11), `reviewers.py` (1), `commit_identity.py` (6) and `verification.py`
  (1). Nearly all lines not reached here are refusals; the other test files were not
  measured. `loom_checker.py` changed only in help text. The Programs inside
  `evidence/replay-historical-syncs.md` and `evidence/combined-effect-trials.md` are run
  by no automated test; both ran in the first run.

## Re-run on 2026-12-30, at f545aeef

After the fix that lets the checker find a trunk of another name. `branch_base` in
`helpers.py`, which most checks use, now tries `main` and `master`, then the branch this
one tracks, then `origin/HEAD`; the last two change places when the branch tracks its own
pushed copy. The changelog limits were rewritten. Lines 1, 2, 3 and 5 were re-tested.

- 1: re-tested — the whole walk once more: two trunk updates, each `stale` before the
  procedure, then `the original review is kept`, CI `valid` and hook silent; both original
  reviewers unchanged; the three bad answers refused with the record untouched. The
  histories that must stay valid gave the results of the re-run at 28808eb0.
- 2: re-tested.
  - Trunk `main`: 16 of 16 cases as required, the two allowed renumberings `valid`. The
    eight ways of undoing the trunk's work are all `stale`, in the clone and in a fresh
    one; repeating `finalize-review` with the old review input was refused 16 of 16 times.
    The undo over a record that already carries `trunk_sync` is `stale` too.
  - Trunk of another name, in a sample with no `main` or `master`. "Honest" is a merge
    of the update followed by the procedure, "undone" is `merge -s ours`. The last three
    columns judge the same commits locally and in a checkout made as the supplied CI
    workflow makes it (every branch fetched, detached head), with and without
    `origin/HEAD`:

    | Target, how the branch tracks | Case | Local | CI, `origin/HEAD` present | CI, absent |
    |---|---|---|---|---|
    | `develop`, pushed, tracks its own copy | honest | kept, valid | valid | stale |
    | same | undone | stale | stale | **valid** |
    | `develop`, not pushed, tracks `develop` | honest | kept, valid | valid | stale |
    | same | undone | stale | stale | **valid** |
    | `develop`, not pushed, tracks nothing | honest | kept, valid | valid | stale |
    | same | undone | stale | stale | **valid** |
    | `release`, default `develop`, tracks `release` | honest | kept, valid | stale | stale |
    | same | undone | stale | **valid** | **valid** |
    | `release`, default `develop`, pushed, tracks its own copy | honest | refused, stale | stale | stale |
    | same | undone | **valid** | **valid** | **valid** |
    | `release`, default `main`, tracks `release` | honest | refused, stale | stale | stale |
    | same | undone | **valid** | **valid** | **valid** |

    So an undone update of a trunk called `develop` is found locally however the branch
    tracks. It is still missed when the pull request targets a branch other than the
    trunk, unless the repository has no `main` or `master` and the branch tracks that
    target, and in a checkout without `origin/HEAD`. `git fetch` in git 2.43, the version
    used here, did not create `origin/HEAD`; whether GitHub's runners have it was not
    tried. The line names `main`, so these do not fail it.
- 3: re-tested — the same 34 false claims are stale and the genuine record is `valid`; the
  whole claim forged over a failing suite is still `valid`.
- 4: carried over — `trunk_sync.py` and `digest.py` have not changed since 508c3d63. In
  `helpers.py` only the trunk names and `branch_base` changed; the replay's comparison
  uses neither.
- 5: re-tested — `6bff840e`: exit 1, 14 lines; `25c5f096`: exit 1, 10 lines; the same four
  files in both, no record written. The control `ecfe30c1`: exit 0, can still be kept.
- 6: carried over — no file of the closing-review instructions, and not the Program that
  builds the cases, has changed since 508c3d63.
- 7: carried over — no skill or agent file has changed since eb05c9a7, where they were read
  again. The walk for line 1 also ran without a question.
- Side effect of the fix, tried directly on `branch_base`: on a local `develop` that is the
  trunk, with no upstream and nothing unpushed, the base is now HEAD itself, so checks see
  no changes; before, it refused with `no branch base resolves`. With one unpushed commit
  the base is `origin/develop`, so the commit is seen.
- Tests run, the ten files of the previous re-run: 262 passed.
- Changed code that no test runs: measured the same way. Every checker module with changed
  code ran, `helpers.py` 7 of 7 added code lines included; `sync.py` is now 16 of 17 and
  `finalize.py` 44 of 51, the lines not reached being refusals. `intent.py` changed only in
  a comment. The two Programs inside the evidence files are still run by no automated test.

## Re-run on 2026-12-30, at 23ef6e27

`git diff f545aeef 23ef6e27` changes one file, `loom-code/CHANGELOG.md`: one sentence added
to a known limit, "The same holds for a pull request into another branch, such as a release
branch, when the checker measures it from the trunk." The `release` rows of the table at
f545aeef show it: where the checker measured from the trunk, the honest update was refused
or stale and the undone one read `valid`.

- 1 to 7: carried over — no program, test, skill or agent file changed since f545aeef, so
  nothing was run again.

## Re-run on 2026-12-30, at 8730b273

Apart from this report and its evidence file, `git diff 23ef6e27 8730b273` adds one line, in
`docs/loom/KICKOFF-DEFAULTS.md`: `test-timeout: 1200`. It raises the time limit of each test
command that the checker runs in this repository from the default 600 seconds. The reason
recorded there, that the old limit stopped 3 of 5 complete runs with no failing test, comes
from those runs and was not repeated by the tester.

- 1 to 7: carried over — no program, test, skill or agent file changed since f545aeef. The
  samples of lines 1 to 3 and 7 are projects of their own and do not read this setting. No
  complete suite was run for this report.

## Re-run on 2026-12-30, at 7011e920

After three fixes that followed independent review. `trunk_sync.py`: a version is renumbered
only where the trunk moved it too, and the change's own release takes a new number only when
the trunk released that number or a higher one. `trunk-sync.md`: step 1 says so for lower and
higher trunk releases, and the agent answers `not_verified` for a line it could not re-test.

- 1: re-tested — the whole walk with two trunk updates: each `stale` before the procedure,
  then `the original review is kept`, CI `valid` and hook silent; both original reviewers
  unchanged; the three bad answers refused with the record untouched. New: the trunk released
  1.2.5 while the change holds 1.3.0. `sync-trunk` reported four conflicts; following step 1
  as written (trunk text, own section on top, own number restored) gave check exit 0, suite
  passed, review kept, `valid`. Renumbering to 1.4.0 there anyway was refused. The other
  histories that must stay valid gave the results of the re-run at 28808eb0.
- 2: re-tested — 16 of 16 cases as required, the two allowed version cases `valid`. The eight
  ways of undoing the trunk's work are all `stale`, in the clone and in a fresh one; repeating
  `finalize-review` with the old input was refused 16 of 16 times; the undo over a record that
  carries `trunk_sync` is `stale`. The table of trunk names at f545aeef came out the same in
  all 36 cells. New cases, where another package's pin in the change moved by the same step as
  its release, 1.2.0 to 1.3.0:

  | Case | Checking / recording | CI |
  |---|---|---|
  | trunk took 1.3.0, release now 1.4.0, pin kept at 1.3.0 | kept | valid |
  | same, the trunk changed another line of the pin's file | kept | valid |
  | same as the first, pin renumbered to 1.4.0 | refused: `pins.txt` | stale |
  | same as the second, pin renumbered to 1.4.0 | refused: `pins.txt` | stale |
  | the trunk moved the pin to 1.3.0 too, pin renumbered to 1.4.0 | **kept (known limit)** | **valid** |
  | the trunk moved the pin to 1.3.0 too, pin left at 1.3.0 | refused: `pins.txt` | stale |
  | trunk released nothing, changelog alone renumbered | refused: `CHANGELOG.md` | stale |
  | trunk released nothing, every release place renumbered | refused, all four files | stale |

  The remaining limit needs both sides to move the pin to a number the trunk also released;
  the checker cannot tell such a pin from the change's own version.
- 3: re-tested — the same 34 false claims are stale and the genuine record is `valid`; the
  whole claim forged over a failing suite is still `valid`.
- 4: re-tested — the replay ran again on all 51 syncs: exit 0, output identical to the one now
  recorded, 16 of 16 real overlaps refused, 18 reusable at the merge. The separate recount
  found the same 51 syncs and 17 with a common non-release file (the 16 and PR 173); none is
  kept. Of the 96 compared heads, 29 are kept, and in all 29 the change's diff is the same. All
  16 are refused from the reviewed commit too. How many could be kept from there, corrected:

  | Records counted | Could be kept |
  |---|---|
  | the 44 that name a reviewed commit | 11 |
  | all 51, the 7 without one measured from the commit that wrote the record | 13 |
  | all 51, those 7 measured from the sync's first parent | 14 |

  Only the first row is measured from the commit each record names. The command itself refuses
  a record that names none.
- 5: re-tested — `6bff840e`: exit 1, 14 lines; `25c5f096`: exit 1, 10 lines; the same four
  files in both, no record written. The control `ecfe30c1`: exit 0, can still be kept.
- 6: carried over — in the section the agents followed, the question, the two instructions to
  read both sides and search the combined tree, and the rule for a contradiction are identical
  to those at 508c3d63 and at `ab9e27fc`, the guidance of the nine trials. Only the re-test
  instruction, the verdict sentence and the status list changed, for a line that cannot be
  re-tested. That leads to a complete review and does not affect how a contradiction is found.
  The Program that builds the cases is unchanged.
- 7: re-tested by reading the diff and the whole procedure. "Never ask the user in this
  procedure" is unchanged and covers the new route: when the only problem is a `not_verified`
  line, the agent runs the complete review directly. Tried on a sample: an answer with such a
  line is refused whether its verdict is `NEEDS_REVISION` or `PASS`, and the record is
  untouched. No file of ship and none of the round rules changed since eb05c9a7. That
  complete review counts as a normal round, since the review is not kept. The five-update walk
  was not repeated. Still not tried: an agent following this on a hosted PR.
- Tests run, the ten files of the re-run at eb05c9a7: 267 passed.
- Changed code that no test runs: measured the same way. Every checker module with changed code
  ran; `trunk_sync.py` 219 of 231 added code lines. Most lines not reached are refusals; one
  accepts an unchanged changelog section that is not a single release. The two Programs inside
  the evidence files are still run by no automated test.
