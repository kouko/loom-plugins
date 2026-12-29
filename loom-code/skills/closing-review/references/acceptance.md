## 3. Run acceptance testing

Run acceptance testing on every change, with two exceptions: the user's
recorded skip and the checker's narrow-change rule. Never omit it on your own
judgement, even when tests already cover every Acceptance line.

Unless the user's skip is recorded or a report is already committed, ask the
checker whether the narrow-change rule applies. Put
`{"verdicts": [], "adversarial": []}` in a JSON file outside the repository, run
`"<loom-code>/scripts/loom-python" --repair finalize-review <change-id> --check --input <temporary-json>`
and read only these results:

- It lists `finalize.acceptance`: run acceptance testing.
- It lists `finalize.delta` or `finalize.digest`, or cannot run, or
  `finalize-review` is skipped: exemption is unproven, so run it too.
- It lists none of them: no report is required; go to §4.

On every dispatch, tell the acceptance tester whether `package-tests` or
`finalize-review` is skipped. Also hand it every finding of severity
`important` or worse that the main agent dismissed. On a re-dispatch after a
fix, also pass the earlier report and evidence file paths and the fix's commit range. The
tester's steps 3 and 4 govern what is re-tested and how each row is tried,
including a row the suite settles.

When Build's hand-off reports its complete package suite still running, start
testing now. Until the suite ends, write nothing in the worktree, make no
commit and do not move HEAD: hand the tester a directory outside the
repository for its files. When the suite passes, place them at the paths below
and commit them. On any other end, return the change to Build, keep them, and
re-dispatch after the fix as a re-test against them. Re-test in the same way
when a later trunk sync changes the content.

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
[report format](acceptance-test-report.md). A tester that is not one of a split
writes the report and evidence files itself. Only one final assembler—either a
fresh-context tester or the orchestrator—writes those two canonical files; when
the orchestrator assembles, it transcribes per-line verdicts and evidence
verbatim without altering verdicts. The one exception, whoever assembles: a row
with entries from more than one tester takes the lowest verdict (lowest first:
`fails`, `not verified`, `partly`, `works`) and keeps the evidence of each. If a
tester assigned to a row returns neither an entry for it nor word that nothing
was left to judge, the row is `not verified`, unless another entry is `fails`.

Commit the report and its evidence before `finalize-review`, which reads the
tested commit from the report's `Tried on ... at <sha>` line. Later valid edits to the
report or to files directly under the change's `evidence/` keep the functional
digest; files in its subdirectories, such as probe programs, change it.

Once the reviewers have returned, and before the final review input or, with
finalization skipped, before Ship, the main agent must add to the report whatever
it still lacks: each finding of severity `important` or worse that was
dismissed or is left unfixed, with its reason, each older defect that a
reviewer, a tester or Build's adversarial step reported in any round, and each
changed program, script or hook file that is run by none of the package suite's
tests and none of the kept adversarial cases. Find those files by reading the
tests, without a coverage tool, also when `package-tests` is `none` or skipped;
they do not block the change. Commit that edit; it changes no Acceptance
verdict. When no report exists, tell the user those same items in the
conversation before Ship, in plain words.

When `acceptance-test` is skipped and so no report exists, tell the user, in the conversation before Ship,
every step skipped by instruction, read from the committed
`skipped-by-instruction:` lines and described in plain words by what it would
have done, not as its record id.
