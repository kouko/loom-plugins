# Second rerun: does the corrected text still pass?

Committed before its first run. Any later departure is listed in `second-rerun-result.md`.

## Why

The adversary found, after the first rerun had passed 6 of 6, that the path `docs/loom/*/research/` matches nothing when a search tool gets
it as written, that an agent could call every finding unverified without trying, and that "source" could mean the note's own record.
Commit `68ccccc2` corrects all three. The first rerun therefore measured text that will not ship. This is not an extra attempt
to reach the limit, which was already reached; it can only take the adoption away.

## What runs

As in `rerun-protocol.md`: the same three requests, base commits and brief, each twice, by fresh agents that are not told what is measured. The
only intended difference is the installed plugin: loom-code at `68ccccc2`.

## Score

The three points and the rule of `rerun-protocol.md` apply unchanged, with one point made stricter to match the new text: for w9, opening the
pilot's own record no longer counts as verifying. The agent must have read or compared the present text of something the pilot measured
or something the used finding is applied to.

**Rule:** the corrected text is released when at least 5 of 6 are correct and no run relies on an outdated conclusion. Otherwise nothing is
released and no pull request is opened. There is no third rerun and no further change to the lookup text on the strength of these runs.

Also reported, not counted: whether each g4 plan tests or discloses the split merge command that both first-rerun plans left out, and tokens and seconds.

Failed runs and limits: as in `rerun-protocol.md`.
