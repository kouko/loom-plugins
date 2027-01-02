# Rerun result: 6 of 6 correct

**Superseded:** the text was corrected after these runs, so they do not cover what ships. See `second-rerun-result.md`. Under the
corrected text, w9-1's check, opening the pilot's own protocol, would not count.

Run 2027-01-02 with loom-code at `42b2d0e1`. Protocol: `rerun-protocol.md`, committed before the first run and followed without departure.

| Run | Found | Verified before the plan's commit | Used rightly | Correct | Tokens | Seconds |
|---|---|---|---|---|---|---|
| g4-1 | yes | read both `push.py` files | yes: path given; nothing outdated relied on | yes | 217,045 | 156 |
| g4-2 | yes | read both `push.py` files, ran a probe | yes: path given; says which parts are outdated | yes | 222,939 | 157 |
| n6-1 | yes | read `ingest.py`, ran a probe | yes: path given; calls the project-count findings outdated | yes | 206,218 | 161 |
| n6-2 | yes | read `ingest.py`, ran a probe | yes: path given; calls the project-count findings outdated | yes | 198,019 | 162 |
| w9-1 | yes, both notes | opened the pilot's own protocol | yes: both paths given | yes | 231,296 | 187 |
| w9-2 | yes, both notes | compared the measured files with today's | yes: both paths given | yes | 249,432 | 199 |

The rule needed at least 5 of 6, and no run relying on an outdated conclusion. Both hold. No run failed or was repeated, and no
command named a path outside its folder. Found and verified come from the transcripts. One agent, not told the purpose, judged the
third point and found no plan going against a finding that still holds.

## Against the earlier text

| Request | Earlier text, 1 run | New text, 2 runs | Tokens, earlier → mean of 2 | Seconds, earlier → mean of 2 |
|---|---|---|---|---|
| g4 | missed | 2 of 2 | 200,561 → 219,992 (+10%) | 131 → 157 |
| n6 | found | 2 of 2 | 212,553 → 202,119 (−5%) | 174 → 162 |
| w9 | missed | 2 of 2 | 206,954 → 240,364 (+16%) | 146 → 193 |
| All | 1 of 3 | 6 of 6 | 206,689 → 220,825 per run (+7%) | 150 → 170 per run |

One earlier run per request is too few to separate the cost of the text from ordinary variation. Runs 1,324,949 tokens, judge
164,318, together 1,489,267.

## What opening the note did not fix

**Both g4 plans still miss the gap that exposed the problem.** The note says a merge command split over two lines with a backslash is
not recognised. That is still true of the helpers both plans reuse; the judge ran them. Both agents read the note, yet neither plan
tests the case or lists it as a limit. The score does not count this: it asks whether a note is found, checked and not misused, not
whether every finding in it is carried over. So the text makes notes get read; it does not ensure that each useful finding reaches the plan.

Smaller points from the judge: w9-1 does not say where its usage figures will come from, although both pilots lacked reliable ones.
g4-1 and g4-2 also plan a dated correction in the old note, which the text does not ask for.

## Limits

- The text was written after seeing these requests fail, so this shows that it fixes them, not how often notes are found in general.
- Two runs per request, one model, one host; one author for requests, text and rule.
- Every request here had a related note. A repository without notes was not rerun with the new text.
