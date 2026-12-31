# Confirmation message

Say each thing once, in plain language; omit parts that add nothing. Keep a
small change's message under 420 English words, answers included: drop only
examples; otherwise run over.

Copy this form, not its facts, in the user's language (現狀、目標、差距、原因、解決方案).
The table always has five rows. Head each detail `Label: conclusion`;
no other headings before Effects.

Flow: for a decision or loop, explain the complete logic from start to end, every
branch with its condition and result, as a text flowchart for a loop or 2+ levels
(split when long), otherwise a table. The before/after comparison never
replaces this.

```text
<what the user gets> **<N> effects below need your answer.** <omit the count if none>

|**Today**|<1-2 short sentences>|
|**Goal**|<what will be true, with the user's own numbers and limits>|
|**Gap**|…|
|**Cause**|…|
|**Solution**|…|

**Today: two hours lost**
<only what the table lacks: who, how often, workaround; otherwise omit Today>
**Goal: no order missing**
Done when: <numbered, checkable list of what the user asked for; unexpected
exclusions>
**Gap: orders cannot be saved**
<omit unless it adds to the table: one concrete before/after example; several
differences: table marking each removed, changed or added>
**Cause: only one page read**
<evidence, or labelled guess and whether the solution holds if wrong;
assumptions the user can judge without reading code, and what happens if
wrong; new: why impossible today>
**Solution: export button**
<flow; what you added that no Effects row covers>
|Not chosen|You would get|Why not|
<expected whenever another approach changes the user's result; one row, at most
two>

**Effects to decide**
<table: consequences the user did not mention, and one-way doors; each with a
recommendation. Anything you added to handle one is that row's recommendation,
marked (agent added - confirm), never a Done-when item>
**Expected files**
<table>
<remaining items, in order>
```

Before sending, compare the draft with this form: opening count, five rows,
conclusion headings, one Effects row per consequence, files table.

Expected files: list the files expected to be added, modified and deleted, each
with its purpose and change. Label it an estimate from the repository's current
state; say what is unknown and when nothing is deleted. Include the change's
records (intent, plan, reviews), version-only and script-generated files; each
kind may share one row naming all. A later difference needs no new confirmation
unless the outcome for the user changes.
