# Acceptance test report — the template

Independent acceptance testing produces `docs/loom/<change-id>/acceptance-test-report.md`. This is
the document the user reads at decision point ③ to say "yes, that is what I
wanted". They never read the diff, so anything not in here is invisible to
them. It should read in about a minute.

Write it in the user's own language and in their words: what they asked
for, what happened when it was tried, what it cost them. Technical terms
stay in English. No file paths, no function names, no loom vocabulary —
the one path allowed is the line pointing to the evidence file. Every
section below is required; a section with nothing to say says so in one
line rather than disappearing.

Two parts stay in the template's English because `finalize-review` reads
them: the sentence "Tried on <date>, in a clean copy of the project at
<short sha>.", which starts its own line, reaches the sha on that line and
appears once, and each Verdict cell, which holds only `works`, `partly`,
`not verified` or `fails`. Write both as plain text: no backticks or bold,
and no translation beside a verdict. Everything else, headings and table
headers included, is in the user's language, technical terms aside.

`finalize-review` also looks for the reason an important finding is left
unfixed. Write that reason as one unbroken passage on a single line, in plain
text, so the same words can be given to it as `unfixed`.

How each line was tried, the commands, their output and any `file:line`
go to a second file, `docs/loom/<change-id>/evidence/acceptance-test-evidence.md`,
shaped as the next section shows. The report carries the verdicts; the
evidence file carries what backs them.

---

```markdown
# <change title> — what I tried and what happened

Tried on <date>, in a clean copy of the project at <short sha>. How I tried
each line and what came back: `docs/loom/<change-id>/evidence/acceptance-test-evidence.md`.

## What you asked for, one line at a time

| # | What you asked for | Verdict | What happened | Re-run |
|---|---|---|---|---|
| 1 | <the intent's first Acceptance line, verbatim> | works | <one plain sentence> | re-tested |
| 2 | <the second Acceptance line> | partly | <one plain sentence> | carried over — <one-line reason> |

<Verdict is one of works / partly / not verified / fails. One row per
Acceptance line; for a product change, one further row per UI flow in the
spec. On a first run the Re-run cell is "—". On a re-run after a fix it
is "re-tested" for a line tried again, or "carried over — <one-line
reason>" for a line kept from the earlier run. A re-tested row carries no
reason.>

## 對你既有的資料做了什麼 (what this did to data you already had)

<One paragraph, always present. If the change reads and writes nothing the
user already owned, the line is: "Nothing — it only touched files this
change created." If it did touch existing data, say exactly what changed,
whether the old form can still be read, and where the backup is.>

## I decided for you

<Every fork the agent resolved without asking, and every finding of
severity important or worse that was dismissed or left unfixed. One bullet
each:>

- **<the choice>** — I picked <option> because <reason>. Changing it later
  means <cost>.
- **<the dismissed finding>** — <who> raised <finding>; dismissed
  because <reason>. If that reason is wrong, this is where it shows.
- **<the finding left unfixed>** — <who> raised <finding>; not fixed. <reason>

<If there were none: "Nothing — every choice was either yours or forced.">

## Problems that were there before this change

<Every defect found along the way that this change did not cause. One bullet
each, in plain words: what goes wrong and when.>

- <what goes wrong> — happens when <when>.

<If there were none: "Nothing — no older problem was found.">

## Changed code that no test runs

<Every changed program, script or hook that no automated test runs. A kept
attempt to break the change counts as a test. One bullet each, in plain words:
say what the code does.>

- <what the code does> — no automated test runs it.

<If there were none: "Nothing — an automated test runs every program that
changed.">

## Steps you told me to skip

<Every step skipped on the user's instruction, read from the committed
`skipped-by-instruction: <step> <YYYY-MM-DD>` lines in the plan's
`## Risks` and the intent's `## Constraints`. One bullet each, with the
date: describe the step in plain words by what it would have done — "the
independent code review", "the full test suite", "the deliberate attempt
to break the change" — not as its record id.>

- <the step, in plain words> — skipped on your instruction, <date>.

<If there were none: "Nothing — no step was skipped.">

## Things I am not sure you want

<Open questions, in the user's terms, each answerable with a sentence. If
none: "Nothing.">
```

---

## The evidence file

`docs/loom/<change-id>/evidence/acceptance-test-evidence.md` is plain
markdown, never executable and never starting with `#!`. It holds one
section per row of the report, under the same number, and a dated section
for each re-run.

```markdown
# <change title> — acceptance test evidence

Tried on <date>, in a clean copy of the project at <short sha>.

## 1. <the intent's first Acceptance line, verbatim>
- How I tried it: <the commands typed or the buttons pressed>
- What came back: <the output, trimmed to what backs the verdict>
- Evidence: <captured output / screenshot / file:line / named test>

## 2. <the second Acceptance line>
…

## Re-run on <date>, at <short sha>
- 1: re-tested — <how, over every surface the line names, and what came back>
- 2: carried over — <the reason, checked against the fix>
```

---

## What makes a report unusable

A "works" with no screenshot, captured output or named test in the evidence
file: the runner's word is not evidence. A missing data paragraph: testing in a
clean environment cannot touch the user's real data, so only saying what would
happen catches that harm.
