# Confirmation message

Say each thing once, in plain language. Keep a small change's message under 380
English words, answers included: shorten sentences and cells, never drop a
required part.

Copy this form, not its facts, in the user's language (現狀、目標、差距、原因、解決方案).
Headings read `Label: conclusion`; no others before Effects.

```text
<what the user gets; nothing has changed yet> **<N> effects you did not mention are below; <M> need your answer.** <omit if none>

|**Today**|<1-2 short sentences>|
|**Goal**|<what will be true, with the user's own numbers and limits>|
|**Gap**|…|
|**Cause**|…|
|**Solution**|…|

**Today: two hours lost**
<only what the table lacks: who, how often, workaround; otherwise omit Today>
**Goal: no order missing**
Done when: <numbered, checkable list of what the user asked for, a short line each,
nothing you added; unexpected exclusions>
**Gap: orders cannot be saved**
For example, <one real input or moment>: today <result>; after, <result>.
<required when behaviour changes, otherwise omit Gap; several differences: table
marking each removed, changed or added>
**Cause: only one page read**
<evidence, or labelled guess and whether the solution holds if wrong;
assumptions the user can judge without reading code, and what happens if
wrong; new: why impossible today; otherwise omit Cause>
**Solution: export button**
<flow, required for any decision, failure or loop: explain the complete logic from
start to end, every branch with its condition and result, as a text flowchart for a
loop or 2+ levels (split when long), otherwise a table. Done when and the example
never replace it>
|Not chosen|You would get|Why not|
<required when another reasonable approach gives a different result, cost or risk,
even if the user named one; never a code-only difference or incomplete fix; at most
two rows; otherwise omit>

**Effects you did not mention**
<table |Effect|Recommendation|: one row for each thing that will break, stop,
reset or be asked of the user, found in the repository, even when nothing needs
deciding; not routine file updates; one-way doors too. What you add to
handle it is the recommendation, marked (agent added - confirm). Questions,
conflicts in the request included, go in these rows>
**Expected files**
<table>
<remaining items, in order>
```

Before sending, check the opening's count and place, five rows, Goal and Solution
headings, example and complete flow when behaviour changes, alternatives, one Effects
row per consequence, addition or question, none under Done when, files table.

Expected files: list the files expected to be added, modified and deleted, each
with its purpose and change. Label it an estimate from the repository's current
state; say what is unknown and when nothing is deleted. Include the change's
records (intent, plan, reviews), version-only and script-generated files; each
kind may share one row naming all. A later difference needs no new confirmation
unless the outcome for the user changes.
