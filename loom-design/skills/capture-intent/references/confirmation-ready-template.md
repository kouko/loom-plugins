# Message formats

One message has one job. Choose by the result of the motive check.

## Direction not settled

Send only the choice: no acceptance list, no publication text. In order:
the question in one plain sentence; two or three sentences with what the user
said, what was found and where, and what you infer (labelled); a table with one
row per choice giving its result and cost; your recommendation and the condition
it rests on. The full confirmation follows after the user chooses.

## Direction settled

Before drafting the intent, establish:

- the before side, from the repository, not from the request;
- whether the resulting behaviour has a decision or a loop;
- which files are expected to change, from the repository's current state;
- what the agent added rather than the user. Mark it `(agent added - confirm)`,
  written in the user's language, in the table, the flowchart or one short
  sentence. Never present an inference as the user's words.

Work nobody asked for never enters the scope; mention it in at most one sentence.
A feasibility risk is one line here, not a separate question. Omit empty parts.
Outside the expected files, leave out paths and code structure unless the user
needs them to recognise the request. The saved intent carries the same
description and file list; its flowchart is Mermaid.

The message, in this order:

1. **Purpose.** Two or three connected sentences: who is held up by what today,
   why it matters, and what this change does about it. When the method came from
   the user, end with the assumption line from the motive check.
2. **Before and after.** When existing behaviour changes, show today and after
   side by side in the same form and order (table or short boxes). Mark every
   differing step or branch as removed (before), changed (after: was ...), or
   added (after); leave unchanged ones unmarked and say so once. For something
   entirely new, show only the after side and say nothing exists today.
3. **How it will work.** Whenever the resulting behaviour has a decision or a
   loop, explain the complete logic from start to end, every branch with its
   condition and its result. The before/after comparison never replaces this.
   - two or more levels of decision, or a loop: a text flowchart, split into
     named charts when too long to read, every branch kept;
   - one level of decision: a compact table;
   - no branch: skip this section.
4. **Expected files.** In a table, show the files expected to be added, modified
   and deleted, each with its purpose and what this change does in it. Label it
   an estimate from the repository's current state; say plainly what cannot be
   determined yet, and say so when nothing is deleted. The change's own
   records (intent, plan, reviews) count too. Those records, version-only files
   and script-generated files may each share one row that names them all.
   A later difference in files needs no new confirmation unless the outcome for
   the user changes.
5. **Done when.** A short numbered list derived from the above.
6. **The other items of Step 4's message**, in its order: one-way doors, policy
   question, carried details, complexity result, product principles.
7. **What yes authorises.** As Step 4 states it, ending the message with the
   question asking for the yes.
