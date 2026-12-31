# Acceptance test report template

The user reads `docs/loom/<change-id>/acceptance-test-report.md` at decision
point ③ to accept the change, without reading the diff. It should read in about
a minute.

Write it in the user's words. No file paths except the evidence file's, no
function names, no loom vocabulary. Every section below is required, even with
nothing to say.

Three parts stay in the template's English because `finalize-review` reads
them: the sentence "Tried on <date>, in a clean copy of the project at
<short sha>.", which starts its own line, reaches the sha on that line and
appears once, each `Reviewer model:` line, and each Verdict cell, which holds
only `works`, `partly`, `not verified` or `fails`. Write them as plain text: no
backticks or bold, and no translation beside a verdict. Everything else, headings
and table headers included, is in the user's language; technical terms stay in
English.

Leave out the `Reviewer model:` lines and the sentence above them while testing;
finalization adds them. One blank line separates the lines, so that each shows on
its own. The sentence tells the user in plain words that a review was run by a
model other than Claude, or is unconfirmed, whichever holds, and that they
can ask for one more review. It is needed when any line does not say "confirmed
Claude". When every line says so, leave the sentence out. Neither the lines nor
the sentence names an address.

Write the reason an important finding is left unfixed on one unbroken plain-text
line: `finalize-review` must be given the same words as `unfixed`.

```markdown
# <change title> — what I tried and what happened

Tried on <date>, in a clean copy of the project at <short sha>. How I tried
each line and what came back: `docs/loom/<change-id>/evidence/acceptance-test-evidence.md`.

<The sentence about an extra review, only when needed>

Reviewer model: <a line that `finalize-review` printed>

Reviewer model: <the next one>

## What you asked for, one line at a time

| # | What you asked for | Verdict | What happened | Re-run |
|---|---|---|---|---|
| 1 | <the intent's first Acceptance line, verbatim> | works | <one plain sentence> | re-tested |
| 2 | <the second Acceptance line> | partly | <one plain sentence> | carried over — <one-line reason> |
| UI-1 | <the spec's flow UI-1> | works | <one plain sentence> | re-tested |

<One row per Acceptance line, then one per UI flow in the spec under its
`UI-<n>`, whatever the change's kind. "What happened" also says how many items were sampled out of
how many, or that the result rests on the recorded runs plus one new run of each
version, where that applies. Re-run is "—" on a first run; after a fix, "re-tested" with
no reason, or "carried over — <one-line reason>".>

## 對你既有的資料做了什麼 (what this did to data you already had)

<One paragraph, always present. If the change reads and writes nothing the
user already owned: "Nothing — it only touched files this change created."
Otherwise say exactly what changed, whether the old form can still be read,
and where the backup is.>

## I decided for you

<Every fork the agent resolved without asking, and every finding of
severity important or worse that was dismissed or left unfixed. One bullet
each:>

- **<the choice>** — I picked <option> because <reason>. Changing it later
  means <cost>.
- **<the dismissed finding>** — <who> raised <finding>; dismissed
  because <reason>. If that reason is wrong, this is where it shows.
- **<the finding left unfixed>** — <who> raised <finding>; not fixed. <reason>

<If none: "Nothing — every choice was either yours or forced.">

## Problems that were there before this change

<Every defect found that this change did not cause or make worse
and that does not newly affect its result. One bullet each, in plain words.>

- <what goes wrong> — happens when <when>.

<If none: "Nothing — no older problem was found.">

## Changed code that no test runs

<Every changed program, script or hook that no automated test runs. A kept
attempt to break the change counts as a test. One bullet each, in plain words.>

- <what the code does> — no automated test runs it.

<If none: "Nothing — an automated test runs every program that changed.">

## Steps you told me to skip

<Every step skipped on the user's instruction, read from the committed
`skipped-by-instruction: <step> <YYYY-MM-DD>` lines in the plan's
`## Risks` and the intent's `## Constraints`. One bullet each: describe the
step in plain words by what it would have done, such as "the independent code
review", not as its record id.>

- <the step, in plain words> — skipped on your instruction, <date>.

<If none: "Nothing — no step was skipped.">

## Things I am not sure you want

<Open questions, in the user's terms, each answerable with a sentence. If
none: "Nothing.">
```

## The evidence file

`docs/loom/<change-id>/evidence/acceptance-test-evidence.md` is plain markdown,
never executable and never starting with `#!`. It holds one section per report
row, under the same number, and a dated section for each re-run.

```markdown
# <change title> — acceptance test evidence

Tried on <date>, in a clean copy of the project at <short sha>.

## 1. <the intent's first Acceptance line, verbatim>
- How I tried it: <the commands typed or the buttons pressed>
- What came back: <the output, trimmed to what backs the verdict>
- Evidence: <captured output, screenshot, file:line or named test>

## Re-run on <date>, at <short sha>
- 1: re-tested — <how, and what came back>
- 2: carried over — <the reason, checked against the fix>
```

## What makes a report unusable

A "works" with no screenshot, captured output or named test in the evidence
file. A missing data paragraph: a clean copy cannot show
harm to the user's real data.
