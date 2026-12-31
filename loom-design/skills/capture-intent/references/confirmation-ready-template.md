# Message formats

Choose by the result of the motive check.

## Direction not settled

Send only the choice: no acceptance list, no publication text. In order:
the question in one plain sentence; two or three sentences with what the user
said, what was found and where, and what you infer (labelled); a table with one
row per choice giving its result and cost; your recommendation and the condition
it rests on. The full confirmation follows the user's choice.

## Direction settled

Before drafting the intent, establish:

- the before side and its cause, from the repository, not the request;
- which files are expected to change;
- what the agent added rather than the user. Mark it `(agent added - confirm)`,
  in the user's language. Never present an inference as the user's words.

Work nobody asked for never enters the scope; mention it in at most one sentence.
A feasibility risk is one line, not a question. Outside the expected files, leave
out paths and code structure the user does not need.

Say each thing once; omit empty parts. Keep a small change's message near
480 English words: drop examples and exclusions first, never assumptions. In
this order:

1. **Goal line.** One sentence: what the user gets; then how many decisions they
   face, and where.
2. **Summary table.** Five rows of one or two short sentences: today, goal, gap,
   cause, solution (現狀、目標、差距、原因、解決方案).
3. **Details.** The same five, same order, only what the table lacks. Each
   heading states the point ("Cause: each script has its own copy").
   - **Today**: who is affected, how often, the workaround.
   - **Goal**: numbered, checkable done-when list; exclusions the user may not
     expect.
   - **Gap**: when behaviour changes, one concrete example before and after; for
     several differences, a table marking each removed (before), changed
     (after: was ...) or added (after).
   - **Cause**: the evidence, or a labelled guess and whether the solution holds
     if wrong; assumptions about the user's situation they can judge without
     reading code, the motive check's included, and what happens if wrong.
     Entirely new: why it cannot be done today, merged with an identical gap.
   - **Solution**: for a decision or loop, explain the complete logic from start
     to end, every branch with its condition and result, as a text flowchart for
     a loop or 2+ levels (split when long), otherwise a compact table.
     The before/after comparison never replaces this. Then what the agent added,
     and at most two rejected solutions that would change the user's result,
     cost, limits or risk: what each gives and why not, "do nothing" or
     "remove it" first when reasonable. Never invent one.
4. **Effects to decide.** A table of consequences the user did not mention and
   Step 4's one-way doors, each with a recommendation.
5. **Expected files.** In a table, show the files expected to be added, modified
   and deleted, each with its purpose and change. Label it an estimate from the
   repository's current state; say what is unknown and when nothing is deleted.
   Include the change's own records (intent, plan, reviews), version-only files
   and script-generated files; each kind may share one row naming all. A later
   difference needs no new confirmation unless the outcome for the user changes.
6. **Step 4's other items**, in order.
7. **What yes authorises.** State it and ask for the yes as Step 4 says.
