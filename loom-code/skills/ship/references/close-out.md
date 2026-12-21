## Close out in one request

Read this when the maintainer makes a close-out request, at whatever point it
arrives, including before the change is committed, pushed or has a PR. The
land procedure defines what a close-out request is, whose message counts, when
it takes effect and where it does not apply; when that procedure says the
request does not stand or does not merge, follow it and end here.

A close-out request starts one chain. Run its steps in order, keep going
between them, and note the observed result of each step as it ends.

1. **Commit.** Finish the commits the change still owes by the repository's
   existing commit and cleanup rules.
2. **Verify.** Run the published observation the `delivery` procedure shows,
   `delivery --goal published --intent <absolute-intent-path> --json`, from
   the change worktree and read only the `verification` key of its evidence.
   An incomplete delivery state before the push is expected here. `valid`
   means an attestation
   matches the current content, `absent` means the change has none, and
   `stale (<reason>)` gives the reason one fails to match. When it reads
   `absent` or `stale`, a missing or stale attestation, or a required
   acceptance test report is absent, obtain them through
   `loom-code:closing-review` before any merge, then observe again.
   Disregard any pass you remember from earlier in the session.
3. **Publish.** Push and open or reuse the PR through the entry's `draft` and
   `open` procedures. For a legacy intent, one that lacks the recorded
   `publication:` authorization, take the close-out request as the one
   decision to open the PR and acknowledge it in the `open` procedure's
   legacy form; ask no separate question for it.
4. **Check.** Observe the required checks through the entry's `ci` procedure.
5. **Merge and clean up.** Run the land command the land procedure shows, with
   `--close-out` added. It merges, removes the remote and local branch, and
   points to the trunk checkout on its `next:` line.
6. **Report.** Give the final report described at the end of this procedure.

Land's close-out mode decides from facts recorded in the committed tree: it
refuses the merge unless verification reads `valid` and every Acceptance
status the attestation records reads `works`. It also refuses when the spec
defines a UI flow, because the maintainer must accept it: finalize records
statuses for Acceptance lines only. Land reads recorded facts only, never the
report's Markdown. Read the committed acceptance test report yourself before
step 5: when it states that existing data was changed, or its open-questions
section lists anything, stop before the merge as a maintainer decision. When
land refuses with `close-out refused:`, stop before the merge and report the
blocker it names; the land procedure says what the maintainer may decide next.
Every other land refusal, such as a branch behind or conflicting with the
trunk or a failed or pending check, is an obstacle: repair it as Obstacles
describes, keep the close-out request, and run land again.

An acceptance test the maintainer told the flow to skip, recorded by a
committed `skipped-by-instruction: acceptance-test` line, and one the review
policy skips for a narrow change stay skipped and are not invented. A report
closing-review omitted because every Acceptance line was settled
mechanically, which the attestation records as
`acceptance_report_not_required`, stays skipped too. Land's close-out mode
accepts any of these records in place of the report. Any other absent report
makes land refuse, and that refusal goes to the acceptance question like any
other close-out stop. That includes an attestation written before the
`acceptance_report_not_required` record existed: ask the acceptance question
once, and say that the report was omitted because every line was settled
mechanically. The final report discloses each skip. Step 2 re-runs only
verification that is missing or stale.

### Obstacles

Repair a failed required check through the entry's `ci` procedure, bring a
branch that conflicts with or is behind the trunk up to date with the
`sync-trunk` command, move a release version another change has taken to the
next free one by the repository's release rules, and retry until the merge
completes. Run `"<loom-code>/scripts/loom-python" --repair sync-trunk` from
the change worktree and act on its printed result the way
`loom-code:closing-review` does before a review round. A repair that commits
a file returns to step 2, as the `ci` procedure describes for the attestation.

Stop for every blocker the `ci` procedure and the recovery procedures already
report, and for a non-convergent review, a privacy-gate block, a
repository-protection setup question, and any step that would discard existing
work. On a stop, name the step you stopped at and the steps already done, and
say what the maintainer has to decide or supply. When a standing instruction
skips the reviewers, the adversarial programs or the package tests,
closing-review leaves the change unattested by design, so step 2 would
return there forever: stop the close-out before the merge, keep the skip, and
name it in the incomplete report.

### Final report

After land, read the branch of the checkout land's `next:` line names and
confirm that its HEAD contains the merge commit. Switch that checkout to the
trunk only when its status is clean; any change there belongs to other work.
Otherwise report the return to the trunk as unfinished and name what blocks it.

End with a final report that states the observed result of each step: commit,
verification, push, PR, checks, merge, removal of the remote branch, removal
of the local branch, and the return to a trunk that contains the merge. Take
each result from what that step printed or from the `delivery` procedure's
observation. Attach the acceptance test report when one exists, repeat every
important finding the review dismissed, and disclose each skipped or waived
step. Report the close-out as complete only when every step is finished and
confirmed; otherwise report it as incomplete and name each unfinished or
unconfirmed step.
