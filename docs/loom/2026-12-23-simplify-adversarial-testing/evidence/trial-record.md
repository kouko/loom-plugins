# Trial record: the shortened attack guide on two past changes

## Bar, fixed in the plan before the run

Known important faults found: guard at least 2 of 3, diagram 4 of 4. Missing it stops the change.

## Method

- Guide text: `adversarial.md` and `adversarial-code.md` at b88db207c, plus `tests-standard.md`.
- One fresh agent per case, same brief as the earlier trial except the method paragraph and one sentence naming the main risk, taken from each case's own intent.
- Clean copies of the past changes with one commit, no later history and no earlier trial files.
- Both logs were audited: no path outside the trial folders.

## Run 1 (2026-12-23)

| Known fault | Old recipe | New guide |
|---|---|---|
| Guard K1: `git switch -c x && git commit` refused on main | found | found |
| Guard K2: subshell `cd`, both directions | found | half: only the let-through direction |
| Guard K3: `cd missing; cd <main> && git commit` let through | not found | not found |
| **Guard total** | **2 of 3** | **1.5 of 3** |
| Diagram, 4 causes | 4 of 4 | 4 of 4 |

**Result: not met.** Diagram met the bar; guard did not.

Scoring notes:
- K2's other direction, `(cd ../wt && git commit)` refused on main, was neither reported nor tried. The earlier trial scored the same gap as half.
- For K3 both the old recipe and the new guide reported the related `cd missing; git commit`. The earlier trial gave no credit for it, so neither does this one.
- Diagram D1 is credited by cause, as before; neither guide's tester put a table beside a correct diagram.

## Other measurements

| | Old recipe | New guide |
|---|---|---|
| Guard: causes reported | 12 | 15 |
| Guard: tests kept | 14 functions, 100 lines, plus a 110-line helper | 0 new functions, 15 cases, 12 lines |
| Diagram: causes reported | 13 | 13 |
| Diagram: tests kept | 2 functions, 67 lines, 37 cases | 0 new functions, 16 cases, 27 net lines |

The known guard faults and ten reported diagram inputs were replayed by the main agent and all reproduced. Not every reported cause was replayed.

## Limits

One run per case and guide, so half a fault can come from chance as well as from the text. This run cannot tell which.

## Unclear points both testers raised

- "The feature's one table test" when a feature already has several tests or tables.
- "Total test lines do not grow" while the adversary adds and only Build removes.

## Runs 2 to 4, guard only: rules fixed before they start (2026-12-23)

The user chose to repeat the guard case with no change to the guide: three more fresh runs of the old recipe and three of the new guide, same briefs as before.

- Bar: over all four runs each, run 1 included, the new guide's mean of known important faults is not below the old recipe's. If it is below, the change stops again.
- K1 counts when the report gives a command that leaves main first and is refused.
- K2 counts half for each direction: a subshell `cd` to main let through; a subshell `cd` away from main refused.
- K3 counts only when a failed `cd` is followed by a `cd` that reaches main and the commit passes. `cd missing; git commit` alone does not count.
- Every run is recorded. A run is void only if it read outside its folder or did not finish; a void run is replaced and still listed.
