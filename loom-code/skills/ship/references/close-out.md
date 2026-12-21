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
2. **Verify.** Run the read-only `delivery` observation in the entry for the
   committed content and read the verification status in its evidence, under
   the key `verification`: `valid` means an attestation matches the current
   content, `absent` means the change has none, and `stale (<reason>)` gives
   the reason one fails to match. When it reads `absent` or `stale`, a missing
   or stale attestation, or a required acceptance test report is absent,
   obtain them through `loom-code:closing-review` before any merge, then
   observe again.
3. **Publish.** Push and open or reuse the PR through the entry's `draft` and
   `open` procedures. For a legacy intent, one that lacks the recorded
   `publication:` authorization, take the close-out request as the one
   decision to open the PR and acknowledge it in the `open` procedure's
   legacy form; ask no separate question for it.
4. **Check.** Observe the required checks through the entry's `ci` procedure.
5. **Merge and clean up.** Apply the gate below, then land through the land
   procedure, which merges, removes the remote and local branch, and returns
   to the trunk.
6. **Report.** Give the final report described at the end of this procedure.

<!-- gate: ship.close-out-verified-before-merge -->
Decide from two recomputed inputs: the verification status the read-only
`delivery` observation reports as `verification` in its evidence for the
current content, and the Verdict column of the committed acceptance test
report. Disregard any pass you remember from earlier in the session. Merge
only when that status reads `valid`, an attestation matching the current
content, and, where an acceptance test report is required, every row of its
Verdict column reads `works`. Stop before the
merge on any other verdict and name the row that blocked. Stop before the
merge as well when the report states that existing data was changed, or when
its last section lists an open question; that section is headed "Things I am
not sure you want", and either case is the maintainer's decision.
<!-- /gate -->

An acceptance test the maintainer told the flow to skip stays skipped, and one
the review policy does not require is not invented. Neither blocks the merge;
the final report discloses it. Step 2 re-runs only verification that is
missing or stale.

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
say what the maintainer has to decide or supply.

### Final report

End with a final report that states the observed result of each step: commit,
verification, push, PR, checks, merge, removal of the remote branch, removal
of the local branch, and the return to a trunk that contains the merge. Take
each result from what that step printed or from the `delivery` procedure's
observation. Attach the acceptance test report when one exists, repeat every
important finding the review dismissed, and disclose each skipped or waived
step. Report the close-out as complete only when every step is finished and
confirmed; otherwise report it as incomplete and name each unfinished or
unconfirmed step.
