## Close out in one request

Before step 1, quote the maintainer's own typed message that asks for the merge,
your question and the answer they submitted through the host's question tool, or
the intent's merge line, and confirm that it stands as a close-out request under
the land procedure. With none to quote, leave the merge alone and answer what
they did ask.

When the maintainer asked to keep the worktree, step 6 adds `--keep-worktree`;
instead of step 7's return, stay there and confirm that the local trunk
contains the merge commit. Report the local removals and that return as left
out at the maintainer's request, never as done, with the kept worktree, its
local branch and the later `land --cleanup <branch>` command. Run
`git ls-remote --heads origin <branch>` and report the state you observe for the
remote branch, or unconfirmed when the lookup fails.

### When the acceptance question is needed

Whichever step stopped the close-out, look up every item listed here before
composing the acceptance question. It follows the
[result message format](result-message.md), with the acceptance test report
attached or linked, and names everything still open: the refusal's own reason,
every Acceptance line or UI flow that lacks a recorded `works`, a
missing acceptance test report, each existing-data disclosure, and every open
question in the report, those step 5 lets pass included.

On ordinary acceptance, run land without `--close-out`.

### When verification or land refuses

- **`close-out refused: verification absent` or `stale`**, either status from
  `open-pr`, a refused PR body included, or the refusal for a missing acceptance
  test report keeps the request: return to step 2 and run closing-review even
  when the content is unchanged. Stop when closing-review ends without valid
  verification or a required report, or when the same refusal or status repeats
  for the same HEAD. After this stop the request still stands:
  repeating it resumes at step 2, and only the maintainer's explicit
  statement to merge without valid verification is ordinary acceptance.
- **Any other `close-out refused:` reason** spends the request: ask the acceptance question.
- **Every other refusal** is an obstacle.

### Obstacles

Repair and retry until the merge completes: a failed check through the `ci`
procedure, a conflict with the trunk through `loom-code:build`, because
`sync-trunk` refuses conflicts, except one only in version numbers or the
changelog; that one, a branch merely behind the trunk and a release version
already taken go through the trunk-sync procedure of `loom-code:closing-review`.
A repair that commits a file returns to step 2.

Stop only for a blocker you cannot repair or a decision that belongs to the
maintainer; an open question that step 5 lets pass is neither. Name the step you
stopped at, the steps already done, and what the maintainer has to decide or
supply.

### Steps

Run these steps in order without asking another question, unless a stop above or
in step 5 applies.

1. **Commit** the work the change still owes: finish unfinished plan tasks
   through `loom-code:build` first.
2. **Verify.** Unless a committed attestation matches the current content, run
   `loom-code:closing-review` before publishing. Run it, acceptance testing
   included, also when the acceptance test report is missing, unless its skip is
   recorded or the narrow-change rule applies.
3. **Publish** through the `draft` and `open` procedures.
4. **Check** through the `ci` procedure.
5. **Read the report.** When an acceptance test report exists, read its
   existing-data section (`對你既有的資料做了什麼`) and its open-questions
   section (`Things I am not sure you want`). When a spec exists, compare its UI
   flows section with the attestation's `acceptance_status`. The request is spent,
   so ask the acceptance question, when the existing-data section discloses
   something or a UI flow in the spec, numbered or not, has no recorded `works`.
   It is also spent when an open question (a) bears on an Acceptance line, (b)
   reports that something that worked before the change has stopped working, or
   (c) names a harm the change introduces, such as data loss or a security risk.
   When it is unclear whether an open question meets (a), (b) or (c), ask the
   acceptance question.
   Continue to the merge past every other open question, such as an input
   outside every Acceptance line or a failure that existed before the change,
   and list each one in the final report. Continue past a UI flows section that is
   empty, one `N/A` line, or has every flow recorded `works`.
6. **Merge.** First gather the final report's content by the result message
   format, because land removes the remote and local branch. Then follow the
   land procedure's Merge section, adding `--close-out` to its command.
7. **Return to the trunk** in the checkout land's `next:` line names, or the
   current one when none is printed: switch to the trunk and confirm that its
   HEAD contains the merge commit. Land's own output is no substitute for
   this check. Leave other work found there untouched.

### Final report

Report the close-out as complete only when every step is finished and
confirmed or was left out at the maintainer's request; otherwise as
incomplete, naming each open step.

State the observed result of each step: commit, verification, push, PR, checks,
merge, removal of the remote branch, removal of the local branch, and the
return to the trunk. Name each skipped step. Then give parts 2 to 7 of the
result message format, unless an acceptance question already showed them for
the content being merged, and attach the acceptance test report when one exists.
List every open question that step 5 let pass. The report asks no acceptance question.
