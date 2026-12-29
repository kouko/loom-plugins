## 3. Run acceptance testing

### Decide

Run acceptance testing on every change, with two exceptions: the user's
recorded skip and the checker's narrow-change rule.

Unless the skip is recorded or a report is committed, ask the checker: put
`{"verdicts": [], "adversarial": []}` in a JSON file outside the repository, run
`"<loom-code>/scripts/loom-python" --repair finalize-review <change-id> --check --input <temporary-json>`
and read only:

- It lists `finalize.acceptance`: run acceptance testing.
- It lists `finalize.delta` or `finalize.digest`, cannot run, or is skipped: run
  it too.
- None of these: go to §4.

### Dispatch

When Build reports its complete package suite still running, start testing now.
Until the suite ends, write nothing in the worktree, make no commit and do not
move HEAD: testers write outside the repository.

Settle the split and the shared operations before you dispatch anyone. When
multiple Acceptance lines are independent, default to splitting them across
parallel fresh-context `acceptance-tester` subagents in the same turn,
instructing each per-line tester to return its results or write to a distinct
temporary file rather than writing directly to
`docs/loom/<change-id>/acceptance-test-report.md` or
`docs/loom/<change-id>/evidence/acceptance-test-evidence.md`.

When rows split across testers need the same operation (a manual action or a
test run), name one of those testers to do it and give it the text of every row
that needs it; it then counts as assigned to each of those rows. It judges its
own rows whole; for each of the others it returns a normal acceptance entry
(verdict and evidence), judged only against what that row expects from the
operation. Tell the other testers which operation to leave out.

Dispatch the `loom-code:acceptance-tester` agent fresh-context, never an agent
that touched any part of the change, with the
[report format](acceptance-test-report.md). Pass on any skip of `package-tests`
or `finalize-review`, each `important` or `fatal` finding you dismissed with its
reason and, for a re-test, the earlier report and evidence paths and the fix's
commit range.

### Assemble

Only one final assembler—either a fresh-context tester or the
orchestrator—writes those two canonical files; when the orchestrator assembles,
it transcribes per-line verdicts and evidence verbatim without altering
verdicts. The one exception, whoever assembles: a row with entries from more
than one tester takes the lowest verdict (lowest first: `fails`, `not verified`,
`partly`, `works`) and keeps the evidence of each. If a tester assigned to a row
returns neither an entry for it nor word that nothing was left to judge, the row
is `not verified`, unless another entry is `fails`.

When the suite passes, place the files at those paths and commit. On any other
end, keep them, return the change to Build with any problems testing found, and
re-test after the fix. Also re-test when a trunk sync changes the content.

Commit the report and its evidence before `finalize-review`, which reads the
tested commit from the `Tried on ... at <sha>` line. Later valid edits to the
report or directly under `evidence/` keep the functional digest; files in its
subdirectories change it.

### Fix before review

If a row is not `works`, or an `important` or `fatal` finding is open, dispatch
no reviewer. Return them all to Build in one fix round,
grouped per the fixes procedure, then have the affected rows and fixed
findings re-tested and commit the updated report. This uses no review round. If
any remains after two fix rounds, or a fix needs a changed requirement, stop and
tell the user what still fails.

Exceptions:

- A `nit` goes to the review record.
- A finding you dismiss, or leave unfixed under the fixes procedure: write
  the reason in the report. A failed row cannot be dismissed.
- A `partly` or `not verified` row no fix can settle, such as one needing a
  missing credential: re-test it if that could settle it; otherwise keep the
  verdict, tell the user what is missing and go on. Ship asks about it.

### After review

Once the reviewers return, add to the report whatever it still lacks: each
`important` or `fatal` finding dismissed or left unfixed, with its reason, each
older defect a reviewer, tester or Build's adversarial step ever reported, and
each changed program, script or hook file run by none of the package suite's
tests or kept adversarial cases. Find these by reading the tests, without a
coverage tool, even when no suite runs; they do not block the change. Commit; no
verdict changes. With no report, tell the user these items before Ship, in plain
words.

When `acceptance-test` is skipped, also tell the user, in the conversation before Ship,
what each committed `skipped-by-instruction:` step would have done, in plain words.
