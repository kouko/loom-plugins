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
- other workable approaches that would change the user's result, cost, limits or
  risk: "do nothing" or "remove it" first when reasonable, doing less too; never
  invent one;
- which files are expected to change;
- what the agent added rather than the user. Mark it `(agent added - confirm)`,
  in the user's language. Never present an inference as the user's words.

Work nobody asked for never enters the scope; mention it in at most one sentence.
A feasibility risk is one line, not a question. Outside the expected files, leave
out paths and code structure the user does not need.

Say each thing once; omit empty parts. Keep a small change's message under 450
English words, answers included: drop examples and exclusions first, never
assumptions.

Fill this skeleton in the user's language (現狀、目標、差距、原因、解決方案). Headings
state the point ("Goal: one-click export"); add no others before Effects. Keep a
part only when it adds a fact the table lacks; small changes usually need Goal,
Solution and one of Gap or Cause.

Flow: for a decision or loop, explain the complete logic from start to end, every
branch with its condition and result, as a text flowchart for a loop or 2+ levels
(split when long), otherwise a table. The before/after comparison never
replaces this.

```text
<what the user gets> <N Effects rows to decide>

|Today|<one or two short sentences>|
|Goal|…|
|Gap|…|
|Cause|…|
|Solution|…|

**Today: <point>**
<who is affected, how often, workaround>
**Goal: <point>**
<numbered, checkable done-when list; exclusions the user may not expect>
**Gap: <point>**
<if behaviour changes, one concrete example before and after; several
differences: table marking each removed (before), changed (after: was ...) or
added (after)>
**Cause: <point>**
<evidence, or a labelled guess and whether the solution holds if wrong;
assumptions about the user's situation they can judge without reading code, the
motive check's included, and what happens if wrong; entirely new: why it cannot
be done today>
**Solution: <point>**
<flow; what the agent added>
|Not chosen|You would get|Why not|
<expected whenever another approach changes the user's result; small change: one
row; at most two>

**Effects to decide**
<table: consequences the user did not mention, Step 4's one-way doors; each with
a recommendation>
**Expected files**
<table>
<Step 4's other items, in order>
```

Expected files: show the files expected to be added, modified and deleted, each
with its purpose and change. Label it an estimate from the repository's current
state; say what is unknown and when nothing is deleted. Include the change's
records (intent, plan, reviews), version-only and script-generated files; each
kind may share one row naming all. A later difference needs no new confirmation unless
the outcome for the user changes.

**What yes authorises.** State it and ask for the yes as Step 4 says.
