# Message formats

Choose by the motive check's result.

## Direction not settled

Send only the choice: no acceptance list, no publication text. In order:
the question in one plain sentence; two or three sentences: what the user said,
what was found and where, what you infer (labelled); a table giving each
choice's result and cost; your recommendation and the condition it rests on. The
full confirmation follows the user's choice.

## Direction settled

Before drafting, establish:

- the before side and its cause, from the repository, not the request;
- other workable approaches that change the user's result, cost, limits or
  risk: "do nothing" or "remove it" first when reasonable, doing less too; never
  invent one;
- which files are expected to change;
- what the agent, not the user, added. Mark it `(agent added - confirm)`,
  in the user's language. Never present an inference as the user's words.

Work nobody asked for never enters the scope; one sentence at most.
Outside the expected files, omit
unneeded paths and code structure.

Say each thing once; omit parts that add nothing. Keep a small change's message
under 380 English words, answers included: drop only examples; otherwise
run over.

Copy this form, not its facts, in the user's language (現狀、目標、差距、原因、解決方案).
Head each detail `Label: conclusion`;
no other headings before Effects.

Flow: for a decision or loop, explain the complete logic from start to end, every
branch with its condition and result, as a text flowchart for a loop or 2+ levels
(split when long), otherwise a table. The before/after comparison never
replaces this.

```text
<what the user gets> **<N> effects you did not mention are below; <M> need your answer.** <omit if none>

|**Today**|<1-2 short sentences>|
|**Goal**|<what will be true, with the user's own numbers and limits>|
|**Gap**|…|
|**Cause**|…|
|**Solution**|…|

**Today: two hours lost**
<only what the table lacks: who, how often, workaround; otherwise omit Today>
**Goal: no order missing**
Done when: <numbered, checkable list of what the user asked for, nothing the agent added;
unexpected exclusions>
**Gap: orders cannot be saved**
<omit unless it adds to the table: one concrete before/after example; several
differences: table marking each removed, changed or added>
**Cause: only one page read**
<evidence, or labelled guess and whether the solution holds if wrong;
assumptions the user can judge without reading code, and what happens if wrong; new: why impossible today>
**Solution: export button**
<flow; what the agent added that no Effects row covers>
|Not chosen|You would get|Why not|
<expected whenever another approach changes the user's result; one row, at most
two>

**Effects you did not mention**
<table |Effect|Recommendation|: one row for each thing that will break, stop,
reset or be asked of the user, found in the repository, even when nothing needs
deciding; not routine file updates; Step 4's one-way doors too. What the agent
adds to handle it is the recommendation, marked (agent added - confirm)>
**Expected files**
<table>
<Step 4's other items, in order>
```

Before sending, compare the draft with this form: opening count, five rows,
conclusion headings, one Effects row per consequence, none only under
Done when, files table.

Expected files: show the files expected to be added, modified and deleted, each
with its purpose and change. Label it an estimate from the repository's current
state; say what is unknown and when nothing is deleted. Include the change's
records (intent, plan, reviews), version-only and script-generated files; each
kind may share one row naming all. A later difference needs no new confirmation unless
the outcome for the user changes.

**What yes authorises.** State it and ask for the yes as Step 4 says.
