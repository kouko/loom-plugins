# Message formats

One message has one job. Choose by the result of the motive check.

## Direction not settled

Send only the choice: no acceptance list, no publication text. In order:
the question in one plain sentence; two or three sentences with what the user
said, what was found and where, and what you infer (labelled); a table with one
row per choice giving its result and cost; your recommendation and the condition
it rests on. The full confirmation follows after the user chooses.

## Direction settled

1. **Purpose.** Two or three connected sentences: who is held up by what today,
   why it matters, and what this change does about it. When the method came from
   the user, end with the assumption line from the motive check.
2. **Before and after.** When existing behaviour changes, show today and after
   side by side in the same form and order (table or short boxes). Mark every
   differing step or branch as removed (before), changed (after: was ...), or
   added (after); leave unchanged ones unmarked and say so once. Take the
   before side from the repository, not from the request. For something
   entirely new, show only the after side and say nothing exists today.
3. **How it will work.** Only if the before/after table does not already show
   the end-to-end path:
   - two or more levels of decision or a loop: a text flowchart (at most about
     seven boxes, every branch labelled);
   - one level of branching: a compact table;
   - no branch: skip this section.
   Never repeat what the before/after table already showed.
4. **Source.** Mark anything the agent added rather than the user
   `(agent added - confirm)` in the table or in one short sentence. Never
   present an inference as the user's words.
5. **Done when.** A short numbered list derived from the above.
6. **What yes authorises.** One sentence: work starts; after review and checks
   pass, the branch is pushed without force and a PR awaiting merge is opened;
   merging stays the user's decision; they may opt out of the PR.

Work nobody asked for never enters the scope; mention it in at most one sentence.
A feasibility risk is one line here, not a separate question. Omit empty parts.
Leave out files and code structure unless the user needs them to recognise the
request. The saved intent carries the same description; its flowchart is Mermaid.
