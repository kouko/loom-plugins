## Close out in one request

Confirm first that the close-out request stands, as the land procedure defines
it. Then run these steps in order without asking another question, unless a
stop below applies, and note each step's observed result.

1. **Commit** the work the change still owes.
2. **Verify.** Unless a committed attestation matches the current content, run
   `loom-code:closing-review` before publishing.
3. **Publish** through the `draft` and `open` procedures. The request also
   decides opening the PR for an intent without recorded authorization.
   `open-pr` prints the verification status. When `github-rules` reports a
   missing rule or template, relay it in the final report instead of asking,
   and continue; setup still needs the user's explicit agreement.
4. **Check** through the `ci` procedure.
5. **Read the report.** When an acceptance test report exists, read its
   existing-data section (`對你既有的資料做了什麼`) and its open-questions
   section (`Things I am not sure you want`). When either discloses
   something, the request is spent: ask the acceptance question about it.
6. **Merge** with the land procedure's command plus `--close-out`. It also
   removes the remote and local branch.
7. **Return to the trunk** in the checkout land's `next:` line names, or the
   current one when none is printed: switch to the trunk and confirm that its
   HEAD contains the merge commit. Land's own output is no substitute for
   this check. Leave other work found there untouched.

When the maintainer asked to keep the worktree, land with `--keep-worktree`,
stay there and confirm that the local trunk contains the merge commit. Report
the removals and the return to the trunk as left out at the maintainer's
request, never as done, with the kept worktree, its branches and the later
`land --cleanup <branch>` command.

### When verification or land refuses

- **`close-out refused: verification absent` or `stale`**, or either status
  from `open-pr`, a refused PR body included, keeps the request: return to
  step 2 and run closing-review even when the content is unchanged. Stop when
  closing-review ends without valid verification, or when the same status
  repeats for the same HEAD. After this stop the request still stands: a
  repeated phrase resumes at step 2, and only the maintainer's explicit
  statement to merge without valid verification is ordinary acceptance.
- **Any other `close-out refused:` reason** spends the request. Ask the
  acceptance question about the blocker it names.
- **Every other refusal** is an obstacle.

An affirmative answer to the acceptance question, a registered phrase
included, is ordinary acceptance. On ordinary acceptance, run land without
`--close-out`.

### Obstacles

Repair and retry until the merge completes: a failed check through the `ci`
procedure, a branch behind or in conflict with the trunk through
`"<loom-code>/scripts/loom-python" --repair sync-trunk`, and a release version
already taken by moving to the next free one. A repair that commits a file
returns to step 2.

Stop only for a blocker you cannot repair or a decision that belongs to the
maintainer. Name the step you stopped at, the steps already done, and what the
maintainer has to decide or supply.

### Final report

State the observed result of each step: commit, verification, push, PR, checks,
merge, removal of the remote branch, removal of the local branch, and the
return to the trunk. Attach the acceptance test report when one exists, and
name each skipped step.

Report the close-out as complete only when every step is finished and
confirmed or was left out at the maintainer's request; otherwise report it as incomplete and name each open step.
