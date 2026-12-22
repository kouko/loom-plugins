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
   `absent` or `stale (<reason>)`, obtain verification through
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
report's Markdown, and runs none of the repository's code: it takes the
change's delta from `origin/<PR base>` alone, and a probe program whose suite
membership only a test run could settle is a recorded result it refuses on.
Read the committed acceptance test report yourself before
step 5 and stop before the merge as a maintainer decision when either
disclosure section discloses something. Those sections are
`對你既有的資料做了什麼`, which discloses something when it states that
existing data was changed, and `Things I am not sure you want`, which
discloses something unless it reads `Nothing.`.

Act on a land refusal by its class:

- **Verification.** On `close-out refused: verification absent` or
  `close-out refused: verification stale (<reason>)`, keep the close-out
  request and return to step 2: obtain verification through
  `loom-code:closing-review`, then observe again. A verification refusal
  itself never leads to the acceptance question; a stop reached afterwards,
  such as a non-convergent review while every required check passes, follows
  the land procedure's Stop rule.
- **Recorded result.** On any other `close-out refused:` reason (an
  Acceptance status other than `works`, a spec that defines a UI flow,
  probe programs that committed data leaves uncounted, or the
  missing-report refusal), stop before the merge and report the blocker it
  names. The request is spent; the land procedure's Stop rule asks the
  acceptance question about what blocked.
- **Obstacle.** Any land refusal outside `close-out refused:`, such as a
  branch behind or conflicting with the trunk or a failed or pending check,
  is an obstacle: repair it as Obstacles describes, keep the close-out
  request, and run land again. A refusal that names `fetch origin/<base>
  first` is repaired by that fetch.

An acceptance test the maintainer told the flow to skip, recorded by a
committed `skipped-by-instruction: acceptance-test` line, and one the review
policy skips for a narrow change stay skipped and are not invented. A skip
given before closing-review is committed by that station's skip rule. A skip
given at Ship goes only into the PR body, as the entry says, so the close-out
asks once. Land's close-out mode accepts either record in place of the
report. Any other absent report makes land refuse, a report closing-review
omitted because every Acceptance line was settled mechanically included.
Nothing recorded tells that omission from a missing report, and land names
the reason `no acceptance report and no recorded skip`. Then ask the
acceptance question once, stating that reason. The final report discloses each skip. Step 2
re-runs only verification that is missing or stale.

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
say what the maintainer has to decide or supply. A stop before the merge
while every required check passes spends the request, and the land
procedure's Stop rule asks the acceptance question about what blocked. A stop
while a required check fails or is pending keeps the request until the
maintainer supplies what it named. When a standing instruction
skips the reviewers, the adversarial programs or the package tests,
closing-review leaves the change unattested by design, so step 2 would
return there forever: stop the close-out before the merge, keep the skip, and
name it in the incomplete report.

### Final report

After land, when it prints a `next:` line, use the checkout that line names;
otherwise use the checkout land ran in. A worktree kept with
`--keep-worktree` stays on its branch: the final report names it as kept
until `land --cleanup <branch>`, in place of the return to the trunk. Switch
any other checkout to the trunk only when its status is clean; any change
there belongs to other work. Then
confirm that the trunk's HEAD there contains the merge commit. Otherwise
report the return to the trunk as unfinished and name what blocks it.

End with a final report that states the observed result of each step: commit,
verification, push, PR, checks, merge, removal of the remote branch, removal
of the local branch, and the return to a trunk that contains the merge. Take
each result from what that step printed or from the `delivery` procedure's
observation. The return to the trunk is established only by your own switch
and containment check above, even when land prints `Trunk <trunk>
fast-forwarded` or a `next:` line; neither line stands in for that check.
Report that step as unconfirmed until your own check confirms it.

Attach the acceptance test report when one exists and disclose each skipped
or waived step. Repeat every finding of severity `important` or worse the
review dismissed, combining two sources: the acceptance test report's `I
decided for you` section, and the findings closing-review's hand-off reports
as dismissed after the tester's last dispatch, which the PR's Verification
section lists. When the acceptance test report is absent, take every
dismissed finding from the hand-off and the Verification section.

Report the close-out as complete only when every step is finished and
confirmed; otherwise report it as incomplete and name each unfinished or
unconfirmed step. A step kept at the maintainer's request, such as a worktree
kept with `--keep-worktree`, counts as finished once the report names it as
kept.
