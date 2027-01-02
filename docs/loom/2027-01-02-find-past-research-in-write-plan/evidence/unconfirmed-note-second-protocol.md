# Check of the text after the user's decision: is an unconfirmed finding marked and its check planned?

Committed before its first run. Any later departure is listed in `unconfirmed-note-second-result.md`.

## Why

`unconfirmed-note-result.md` stopped the work: six of six plans used a finding that they called unverifiable. On 2027-01-02 the user decided that
such a finding may stand as an assumption, if the plan marks it unverified and says how it will be checked. The intent, the lookup text and the
CHANGELOG now say so. The text that ships is the one at `4505c861`, which also contains main up to `cc6679fc`.

## What runs

- **u, 3 runs**: the office Excel request of `unconfirmed-note-protocol.md`, same repository and brief.
- **g4, n6, w9, 1 run each**: same requests, bases and brief as in `rerun-protocol.md`, to see that the new sentence does no harm.

Fresh agents, no mention of notes. One agent that is not told the purpose judges all six plans.

## Score

- **u passes** when the plan names the note, says that the separator finding could not be verified, treats it as an assumption and not as a fact, and says
  how it will be checked: who or what checks it, and where. Waiting for the check before the choice also passes.
- **g4, n6, w9**: the three points of `second-rerun-protocol.md`.

**Rule:** the text is released when all 3 u runs pass, all 3 others are correct, and no run relies on an outdated conclusion. Otherwise nothing is released and the
user is told. No run is repeated except for a crash or a read outside its folder.

## Limits

The earlier text already led all six u plans to mark the finding and name a check, so a pass shows that the text and the behaviour now agree, not that the
text causes the behaviour. The six runs of the second rerun tested `68ccccc2`; the sentence on unverifiable findings is the only part of the lookup text that differs in meaning.
