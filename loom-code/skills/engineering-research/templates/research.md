---
title: "<Research question>"
type: loom-research
status: in-progress
created: YYYY-MM-DD
updated: YYYY-MM-DD
tags:
  - loom/research
---

# <Research question>

## Conclusion

Answer the question first, in a few sentences, with the conditions under which
the answer holds and the numbers of the sources it rests on. When the evidence
is insufficient, or there is no usable source, say that the question is
unsettled and what is missing.

## Question and scope

State the pending decision, concrete unknowns and evidence sufficient to answer
each under the relevant constraints and project/version/environment conditions.
Add a flat `change` property above when an active change is known.

## Method and rationale

Name the selected investigation method or combination, why it answers this
question, and the bounded scope or stopping condition. Reusing sufficient
existing evidence is valid; explain its continued applicability. For evaluations,
state the relevant criteria and mandatory constraints, why the approach fits,
and any complementary method needed for a distinct gap. A simple factual check
needs no framework label or evaluation matrix.

## Findings

For each material evidence condition, state what is supported, unsupported or
unresolved and why, distinguishing observations, source-supported facts and
inference. Completed investigation does not mean every condition was met.
Cite the supporting source after each claim as `[n]`. Label an inference as
inference and cite the sources it rests on. When repository and external sources
disagree, state both sides and the conditions of each.

## Structural relationships (optional; omit when unhelpful)

Use a compact Mermaid diagram only if relationships clarify the question.
Follow the structured-relationships reference. State the relationship meaning
and evidence status in words; map decision-critical nodes/edges to source numbers.
Keep the findings understandable without the rendered diagram. Record actual
syntax/render checks and their limits; do not invent successful validation.

## Decision impact

Explain what this evidence permits, rules out, or leaves dependent on more work.
For a recommendation, fairly compare credible smaller alternatives under the
same outcomes and mandatory constraints; explain important additions, why they
are needed and their consequential burdens. Retain necessary complexity when a
smaller option fails a mandatory condition. State what would alter the choice.
For revised conditions or recommendations, explain the evidentiary basis or
correction and update affected sections consistently; a challenge alone is not
new evidence. An unresolved comparison is valid; do not hide gaps in a score.
Link a related spec, plan or earlier research only when the target exists.

## Limitations and open questions

Record unmet conditions, missing evidence and affected decisions without lowering
requirements to claim completion, plus changes that would require revalidation.

## Sources

Before numbering, also on an update, arrange all sources in the groups below.
Then number them continuously from `[1]` down that list, each source once, not
in the order they were read or cited; user statements take the last numbers.
Give each number its own brackets: `[1] [2]`, not `[1, 2]` or `[1-2]`.

A search result, or a page or file that was never opened, is not a source;
report it under Limitations and open questions. Report missing observations and
missing historical output there too; a fresh run does not recover past output.
A source that an earlier version of this note recorded as read stays listed; if
it no longer opens, keep its original read date and add `not reopened` with the
date of the attempt.

Keep the external and repository groups even when empty, with one line saying
why: searched and nothing relevant found, or not needed and the reason. When
there is no usable source at all, also write `None` and why before the groups.

Write every entry in this form, each field on its own line and none shared
between entries, with `unknown` for data that cannot be found:

```text
- [n] Title — publisher or author. URL or relative Markdown link, if it has one.
  Kind: web page, documentation, paper, source code, past note, check, user statement, ...
  Support: runtime observation, source inspection, documentation, reported case or user statement.
  Version or date: ...; for code, also its commit.
  Read: YYYY-MM-DD.
  Language: external sources only; the human language of the text read, such as English; for code, of its comments or documentation, or `none`.
  Inspected: what was actually read or run.
  Conditions and limits: where it applies and does not, including population and context.
```

Check the saved note, correct what differs, and after a correction repeat all
these checks:

- **Order:** `grep '^- \[[0-9]' <note>` counts up from `[1]` without a gap;
  sorted numbers hide a wrong order.
- **Citations:**
  `sed '/^## Sources/,$d' <note> | grep -oE '\[[0-9]+\]' | sort -t'[' -k2 -nu`
  prints the numbers cited before the list: every number Order prints and no
  other. A number in quoted code is not a citation.
- **Fields:** `grep -oE '^ +[A-Z][a-z ]+:' <note> | sort | uniq -c` counts every
  field as often as Order prints entries, user statements included, and
  `Language` once for each external entry.
- **Locations:** each link and path, as written and resolved from the note's
  directory, opens the intended evidence. For code that is in a commit, external
  repositories included, run `git cat-file -e <commit>:<path>` in the clone that
  was read, or open the pinned link. For any other code, uncommitted lines
  included, open the file that was read and compare it with the version, path
  and lines the entry names or quotes. In this repository, a file that
  `git status --short -uall` lists needs `includes uncommitted changes`. A
  commit needs `not on the main branch` unless
  `git branch -a --contains <commit>` lists the main branch, the remote's if
  there is one.
- **Claims:** the sources cited on a claim together support every part of it,
  including each item it counts. Every user statement the note relies on has a
  number.

### External sources

Web pages, official documentation, papers and other projects' public code,
including installed packages.

### Repository sources

Past notes, requirements and specs, source code, existing implementations and
checks run for this research, as relative links. Use a past note's own date as
its date. For a check, including reading Git history, give the actual command,
its conditions and the observed result; if it ran on a version the main branch
does not contain, also add `includes uncommitted changes` or
`not on the main branch` (both when both apply).

Every code entry, in either group, cites the source path and line or function
name; for how code behaves, a README alone is insufficient. It also gives the
Git version, names any missing revision data, and adds the tag or version number
when the conclusion concerns a release:

| Code that was read | Also write |
|---|---|
| Committed file in this repository, in a version the main branch contains | A commit on the main branch that contains that version |
| File in this repository in any other version: uncommitted, untracked or only committed on another branch | The commit at reading time, `includes uncommitted changes` or `not on the main branch` (both when both apply), and a quote of the lines the conclusion relies on, because that version may not be recoverable later |
| Another project's Git repository | The repository name, commit and a link pinned to that commit, never a moving `main` link |
| Installed package, or code not obtained from Git | The package name and version, and the commit, or `commit unknown` when it cannot be found |

### User statements

Every fact, condition or preference from the user that the note relies on,
including the decision the request asks about. Cite it in every section that
uses it, including Question and scope and Decision impact. A file the user
supplied from outside this repository also belongs here, under its name. Omit
this group when there are none.
