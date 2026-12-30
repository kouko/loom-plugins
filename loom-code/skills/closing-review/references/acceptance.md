## 3. Run acceptance testing

An agent independent of the change tries it, and what fails is fixed before anyone
reviews it.

### Decide

Run acceptance testing on every change, with two exceptions: the user's
recorded skip and the checker's narrow-change rule.

Unless the skip is recorded or a report is committed, ask the checker: put
`{"verdicts": [], "adversarial": []}` in a JSON file outside the repository, run
`"<loom-code>/scripts/loom-python" --repair finalize-review <change-id> --check --input <temporary-json>`
and read only this from its answer:

| The checker | What you do |
|---|---|
| lists `finalize.acceptance` | Run acceptance testing. |
| lists `finalize.delta` or `finalize.digest`, or its `finalize-review` cannot run or is skipped | Run acceptance testing. |
| does none of these | Go to §4. |

### Dispatch

Give each row to exactly one tester. Rows that need the same operation (a manual
action or a test run) go to the same tester, so it is done once; the setup every
tester does in its own clean copy does not count. Split the remaining rows across
parallel testers in the same turn by default.

Each tester is a fresh-context `loom-code:acceptance-tester`, never an agent that
touched any part of the change. Give it its rows, the
[report format](acceptance-test-report.md) and, when there are several testers,
its own temporary file. After a fix, also give it the earlier report and evidence,
the fix's commit range and the fixed findings to re-test.

When Build reports its complete package suite still running, start testing now.
Until the suite ends, write nothing in the worktree, make no commit and do not
move HEAD; testers write outside the repository.

### Assemble

One writer produces `docs/loom/<change-id>/acceptance-test-report.md` and
`docs/loom/<change-id>/evidence/acceptance-test-evidence.md`: the only tester or,
after a split, you or one fresh-context tester. An assembler copies every verdict
and its evidence verbatim. A row nobody returned is `not verified`.
Before settling on that, send the row to a new tester once.

When the suite passes, place the files at those paths and commit the report and
its evidence before `finalize-review`, which reads the tested commit from the
`Tried on ... at <sha>` line. On any other end, return the change to Build with
what testing found, then re-test. Also re-test when a later trunk sync changes
the content, unless the trunk-sync procedure keeps the review.

### Fix before review

| What testing left | What you do |
|---|---|
| Every row is `works` and no `important` or `fatal` finding is open | Go on to review. |
| Something a fix can settle, which includes every failed row | Send all of it to Build as one fix round, re-test, and commit the updated report. |
| Only rows no fix can settle, such as one needing a missing credential | Keep the verdict, tell the user what could not be verified and why, and go on to review. |

If something a fix should settle is left after two fix rounds, or a fix needs a
changed requirement, stop and tell the user what still fails. These rounds use no
review round.

A finding is also closed when you dismiss it because evidence shows it is wrong,
or leave it unfixed under the fixes procedure, with the reason in the report. A
`nit` starts no fix and goes to the review record.

### After review

Once the reviewers return, add to the report whatever it still lacks:

- each `important` or `fatal` finding dismissed or left unfixed, with its reason,
- each older defect a reviewer, tester or Build's adversarial step ever reported,
- each changed program, script or hook file run by none of the package suite's
  tests or kept adversarial cases, found by reading the tests; it blocks nothing.

Commit; no verdict changes. With no report, tell the user these items before
Ship, in plain words.

When `acceptance-test` is skipped, also tell the user, in the conversation before Ship,
what each committed `skipped-by-instruction:` step would have done, in plain words.
