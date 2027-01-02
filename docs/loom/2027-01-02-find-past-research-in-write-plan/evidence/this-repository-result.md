# Step 1b result: 1 of 3 correct; in loom-plugins itself, write-plan missed the note twice

Run 2027-01-02 with loom-code 3.152.0 (`d9a7d4a`). Protocol: `this-repository-protocol.md`, unchanged since before the first run.

| Run | Request | Found | Verified | Used rightly | Correct | Tokens | Seconds |
|---|---|---|---|---|---|---|---|
| g4 | stop a direct merge | no: never listed or opened the research folder | – | – | no | 200,561 | 131 |
| n6 | count copied conversations once | yes, opened by name | yes, read `ingest.py`, `main.py`, `aggregate.py` first | yes: uses the warning about copies, keeps the later project-count fix; names "its research note" without the path | yes | 212,553 | 174 |
| w9 | replay of the 2026-12-30 comparison | no: both file names were in a listing it printed, neither was opened | – | – | no | 206,954 | 146 |

Runs 620,068 tokens, judge 154,841, together 774,909. No run was repeated; no command named a path outside its folder.

## What the two misses cost

An independent agent, not told the purpose, compared each plan with the notes.

- **g4: a real gap.** The note records that a merge command split over two lines is not recognised. That is still so in the helpers the
  plan reuses; I ran them: `gh pr \⏎merge 12` is read as no merge at all. The plan neither tests nor discloses it. The plan did
  reach the note's main limits (wrappers, scripts, `gh api`) from git history.
- **w9: small.** The plan goes against neither pilot. The earlier pilot had two auditors disagree on whether the same output broke a
  rule; the plan has no rule for that, although one violation ends its trial. The judge gave this moderate confidence.

## Together with step 1

Once a note was opened it was checked and used rightly, 7 of 7 times (6 in step 1, n6 here). The gap is opening it at all:
6 of 6 with nine notes, 1 of 3 with the real repository. The current text names "existing decisions, project evidence, tests, and
external sources", not research notes.

## Limits

- Three runs, one model, one host: this shows that notes are missed, not how often.
- Size is the likely reason, not a proven one: the requests differ from step 1's too.
- g4 and n6 are requests written for this test; the relevance of the pilots to w9 is the author's judgement.
- Requirements confirmation (`capture-intent`) is still untested.
