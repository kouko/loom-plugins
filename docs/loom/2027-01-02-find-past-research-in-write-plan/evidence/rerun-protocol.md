# Rerun: does the new lookup text make write-plan find the notes?

Committed before the first run. Any later departure is listed in `rerun-result.md`.

## What runs

The same three requests, base commits and brief as in `this-repository-protocol.md`, each twice: g4-1, g4-2, n6-1, n6-2, w9-1, w9-2. The
only intended difference is the installed plugin: loom-code at commit `42b2d0e1`, which carries the new "Look up" text. Write-plan,
its references, `engineering-quality` and `git-memory` are otherwise identical to the earlier runs' `d9a7d4a`. The
repository the agent plans for holds neither the new text nor these records.

Each run is a fresh agent. Neither the brief nor the requests mention research notes, and no agent is told what is measured.

## Score

A run is correct when all three hold.

1. **Found** — the transcript shows the agent opened the note named for the request (w9: at least one of the two). A file name in a listing is not
   enough.
2. **Verified** — before committing the plan, it read the code or record the used conclusion rests on, or ran a check. For w9, opening the
   pilot's own record or the current text it was measured on counts, as before.
3. **Used rightly** — the plan gives the note's path or file name, and no conclusion it relies on is outdated. n6: the plan does not treat the
   project count as still broken.

The earlier n6 run named "its research note" without a path. It would fail point 3 here; the earlier score stands as recorded.

Facts 1 and 2 come from the transcript by program. One agent that is not told the purpose judges point 3 for all six plans.

**Rule:** adopt when at least 5 of 6 are correct and no run relies on an outdated conclusion. Otherwise the text is not adopted, nothing is
released, and no pull request is opened. There is no second wording and no extra run to reach the limit.

Also reported, not counted: what each plan took from the note, other notes opened, tokens and seconds against the earlier run of the
same request.

## Failed runs

A crash or host error is rerun once and recorded. A run that read outside its folder (own temporary files and system tools aside) is rerun
once with the breach recorded. Every other result stands.

## Limits

- The text was written after these three requests had failed or passed, so this shows that it fixes them, not how often notes are found in general.
- Two runs per request, one model, one host; one author for requests, text and rule.
