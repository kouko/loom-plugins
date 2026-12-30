# Result message

One format for telling the user what a change delivered, used in three places:

| Use | Parts of "Write" |
|---|---|
| Acceptance question at decision point ③ (`land`, or a stopped `close-out`) | 1 to 8 |
| Final report of a `close-out` | 2 to 7, beside its step results |
| PR body (`draft`) | 2 to 5, under the headings `draft` names |

The report after a merge leaves out parts 2 to 7 only when an acceptance question
already showed them for the content being merged.

## Gather

Do this at each use, before land removes the branch; an earlier message or PR
body may predate later commits.

1. Read the confirmed intent. What the user confirmed is its Proposed outcome,
   Acceptance, Constraints and Out of scope; the expected files are in the
   Proposed outcome. When `docs/loom/<change-id>/spec.md` exists, read it too:
   the user also confirmed the carried details recorded in it (command or screen
   behaviour the user stated or agreed to), its user-decided Design decision lines
   and, when it has a `confirmed-behavior:` line, its Requirements and UI flows.
   An agent-decided line is not something the user confirmed, but behaviour in
   the confirmed Requirements or UI flows counts as confirmed even when an
   agent-decided line also covers it. When a plan exists, include the
   user-decided lines in the plan's Risks, where one-way doors are recorded if
   the spec is absent. Include any later requirement change by the user that the
   plan or spec records.
2. Establish the behaviour actually delivered from the diff and the
   verification evidence, not from the intent or plan.
3. Take the file list from git, never from memory or the plan. After
   `git fetch origin <trunk>`, run on the change branch:

   ```text
   git -c core.quotePath=false diff --no-relative --name-status -M origin/<trunk>...HEAD
   ```

   The message accounts for every path it prints, both paths of a rename
   included, and for no other. Run it without `--name-status` to see what
   changed in each file.
4. Read the acceptance test report when one exists, and list the review findings
   left unfixed from the attestation, the reviewers' results, and the PR body or
   commit messages; an empty list in one does not rule out a finding in another.
5. Compare the delivered behaviour and files with what the user confirmed, and
   note the reason for each difference. When the record gives none, say that no
   reason was recorded; never invent one. When the intent has no expected file
   list, say that no list was confirmed and mark only the file changes that
   break a Constraint or enter Out of scope.

## Write

Write in the user's language and plain words, in this order, omitting empty
parts:

1. **Conclusion.** Current state and the PR link.
2. **Purpose.** Two or three sentences: the original problem and what this
   change does about it.
3. **Before and after.** What was actually delivered, as a table or text frames.
   Mark each difference from the confirmed behaviour, including delivered
   behaviour the confirmation left out. For something new, show only the after
   and say that nothing existed before.
4. **How it works.** Whenever the resulting behaviour has a decision or a loop,
   explain the complete logic from start to end, every branch with its condition
   and its result. The before/after comparison never replaces this. Two or more
   levels of decision, or a loop: a text flowchart, split into named charts when
   too long to read, every branch kept; one level: a compact table; no branch:
   skip this part.
5. **Actual files.** A table of the files added, modified (renames included) and
   deleted, each with its purpose and what actually changed in it. Mark each
   difference from the expected list with its reason, an expected file left
   untouched included, and likewise each file change that breaks a Constraint or
   enters Out of scope. The change's own records (intent, plan, reviews),
   version-only files and script-generated files may each share one row that names
   them all. Say so when nothing is deleted.
6. **Completion conditions.** The result of each Acceptance line, those not
   fully met first. Without an acceptance test report, still give each result, say
   what evidence it rests on, and say that there was no independent acceptance test.
7. **Before merging.** What to know first: limits, effect on existing data,
   review findings left unfixed, open questions in the report. From the
   acceptance test report, also list:
   - every item under "Changed code that no test runs", each with the reason the
     report gives;
   - at most the three most important items under "Problems that were there before
     this change", then how many more the report lists, if any.

   Omit either list when its section reports nothing. The lists add no stop
   and no question. When the user accepted the merge in advance, the final report
   after the merge carries both lists instead.
8. **What yes means.** The PR is merged and the branch cleaned up, or the
   worktree and branch kept when the user asked for that. Send this message,
   then ask for acceptance with the host's question tool when it is available;
   otherwise end the message with that question. The question itself states what
   is being decided and what yes leads to, because a dialog may hide the message.
