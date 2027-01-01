# Confirmation message

When demands conflict and the choice changes what the change achieves, not just
how its output looks, first ask only that: each choice's result and cost and your
recommendation, no form, no yes or merge answers. Other conflicts are Effects
rows, never a separate message.

Say each thing once, in plain language. Keep a small change's message under 350
English words, answers included: shorten sentences, never drop a required part or
heading.

Copy this form, not its facts, in the user's language (現狀、目標、差距、原因、解決方案).
Headings read `Label: conclusion`; no others before Effects.

```text
<what the user gets>. <Nothing has changed yet.> **<N> effects you did not mention are below; <M> need your answer.** <omit if none>

|**Today**|<1-2 short sentences>|
|**Goal**|<what will be true, with the user's own numbers and limits>|
|**Gap**|…|
|**Cause**|…|
|**Solution**|…|

**Today: two hours lost**
<only what the table lacks: who, how often, workaround; otherwise omit Today>
**Goal: no order missing**
Done when: <numbered, short, checkable lines: what the user asked for, nothing you
added; unexpected exclusions>
**Gap: orders cannot be saved**
For example, <one real input or moment>: today <result>; after, <result>.
<required when behaviour changes, otherwise omit Gap; several differences: table
marking each removed, changed or added>
**Cause: only one page read**
<evidence, or labelled guess and whether the solution holds if wrong;
each assumption the user can judge without reading code, as "I assume …; if
wrong, <what fails>"; new: why impossible today; otherwise omit Cause>
**Solution: export button**
<flow, required for any decision, failure or loop, and always when user data is
rewritten or deleted: explain the complete logic from start to end, the first step's
failure first, every branch with its condition and result, as a text flowchart for a
loop or 2+ levels (split when long), otherwise a table. Done when and the example
never replace it. Untouched flow: say so>
|Not chosen|You would get|Why not|
<required when another reasonable approach, doing nothing, less or removal included,
changes the user's result, cost, limits or risk, even if they named one or nothing
branches; never invented, code-only or incomplete; at most two rows; otherwise omit>

**Effects you did not mention**
<none: omit. Table |Effect|Recommendation|: one row for each thing the change will
break, stop, reset or ask of the user, found in the repository, even when nothing
needs deciding; one-way doors too. What you add to handle it is the
recommendation, marked (agent added - confirm); other added behaviour gets its own
marked row, an added file its mark below. Never harmless by-products, routine file
updates or session limits. Questions only if the same yes settles them; others
beside the yes, with options and a recommendation>
**Expected files**
<table>
<remaining items, in order>
```

Before sending, check five rows, Goal heading, example, Solution with the complete
flow for any decision, failure or loop, alternatives, one Effects row per consequence
or addition; last, the opening's counts and order.

Expected files: list the files expected to be added, modified and deleted, each
with its purpose and change. Label it an estimate from the current state; say
what is unknown and when nothing is deleted. Include change records (intent,
plan, reviews), version-only and script-generated files, one row per kind naming
all. A later difference needs no new confirmation unless the outcome for the
user changes.
