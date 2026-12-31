# Handle a refusal

While the functional content, committed programs included, is unchanged, a
refusal whose only causes are among these needs no Build round and no new review
round, unless its item asks for one:

- **Uncommitted files:** the refusal names the folder it checked. If that is not
  this change's worktree, re-run in the right one. If it is, commit the listed
  publication records and re-run; listed functional files go to Build.
- **The acceptance test report is missing (`finalize.acceptance`):** run §3,
  commit the report and re-run.
- **The report lacks `Reviewer model:` lines:** copy them in as the finalization
  procedure says, and remove those the refusal names.
- **A reviewer id holds an address, a key or a home folder:** give that reviewer one
  short name wherever the input names it and re-run.
- **A field lost while copying a verdict:** restore it from that reviewer's
  original output, or `reviewer`, `vendor` and `model` from who actually
  ran that review.
- **No real review, a review of different functional content, or incumbent
  reviews that all ran on the outside vendor's models:** dispatch a review of the
  current content within the episode's limits, in the last case an incumbent one
  on another vendor's model. Never fill in the fields.
- **An original output that is itself incomplete, malformed or contradictory:**
  return it to that reviewer, who alone may correct it, under the retry limit
  for a malformed response.
- **An important finding without a recorded reason, or an `unfixed` value that
  does not match:** take one of the two ways in the fixes procedure; two or more
  from one reviewer can only be fixed.
  To fix it, return it to Build under §4's rules for content fixed after a
  refusal. To leave it unfixed, make the reason in the committed report and in
  `unfixed` the same text and re-run; remove an `unfixed` entry whose reviewer
  has no important finding.
- **The reviewer confirmation:** it is missing; it is malformed; its reviewer
  gave no verdict this round; its `reviewed_sha` lacks HEAD's functional content;
  or its quote does not match its own run of the probe. In each case, obtain a
  fresh confirmation from the round's reviewers and re-run `finalize-review`.
- **The command typed in the adversarial input:** its form is not accepted, or it
  could not start because of a typing mistake. Correct it to the command in
  Build's hand-off or, if that is itself wrong, to the form the command
  rules of the `loom-code:build` skill give, and re-run. It must
  run the same artifact, not a narrower or different one. If it needs a
  reviewer confirmation, obtain a fresh one.
- **A committed program left out of the input**, unless it ran and failed:
  supply it with Build's hand-off command and re-run.

When `finalize-review` fails for any other cause, such as a program that ran and
failed or a package-suite failure, return the fix to Build, and apply §4's rules for content fixed after a
refusal.
