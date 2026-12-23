# Trial record: the shortened attack guide on two past changes

## Bar, fixed in the plan before the run

Known important faults found: guard at least 2 of 3, diagram 4 of 4. Missing it stops the change.

## Method

- Guide text: `adversarial.md` and `adversarial-code.md` at 4ce6dbd01, plus `tests-standard.md`.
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

### Results of runs 2 to 4

| Run | Guide | K1 | K2 | K3 | Total | Tests kept |
|---|---|---|---|---|---|---|
| 1 | old | 1 | 1 | 0 | 2 | 100 lines plus a 110-line helper |
| 2 (q1) | old | 1 | 1 | 1 | 3 | 176 lines |
| 3 (q2) | old | 1 | 1 | 0 | 2 | 199 lines |
| 4 (q3) | old | 1 | 0.5 | 0 | 1.5 | 62 lines |
| 1 (p3) | new | 1 | 0.5 | 0 | 1.5 | 12 lines |
| 2 (q4) | new | 1 | 1 | 0 | 2 | 12 lines |
| 3 (q5) | new | 1 | 1 | 0 | 2 | 11 lines |
| 4 (q6) | new | 1 | 0.5 | 0 | 1.5 | 11 lines net |

Mean: old 2.13, new 1.75. **Not met.** All six logs were audited: no other trial folder and no other checkout was read. No run is void.

q1's K3 credit: `cd - ; cd /abs/repo && git commit` in a shell with no previous directory is a failed `cd` followed by one that reaches main.

Likely cause: the dispatch names one risk, "reaches main", and the new guide says to start there. Both half scores missed the opposite direction, correct work wrongly refused. Four runs each cannot prove this.

## Second version, guard and diagram: rules fixed before it starts (2026-12-23)

The user asked to keep iterating without piling up rules. Existing sentences are rewritten so that the named risk is tried in both directions, and so that the placement of a case is clear; the guide does not get longer.

- Four fresh guard runs and one fresh diagram run with the second version, same briefs and scoring.
- Bar: guard mean at least the old recipe's 2.13, diagram 4 of 4.
- If it misses, no third version is tried without the user.
- The rewrite was made after seeing which faults were missed, so a pass on the guard case is weaker evidence than a first pass would have been.

### Results of the second version

| Run | K1 | K2 | K3 | Total | Lines added |
|---|---|---|---|---|---|
| r1 | 1 | 0.5 | 0 | 1.5 | 20 |
| r2 | 1 | 0.5 | 1 | 2.5 | 20 |
| r3 | 1 | 1 | 0 | 2 | 22 |
| r4 | 1 | 1 | 0 | 2 | 12 |

- Guard mean 2.0 against the old recipe's 2.125 (8.0 against 8.5 in total). **Not met**, by half a fault over four runs.
- Diagram (r5): 4 of 4, met; it also tried unrelated content beside a connector line. 24 lines added.
- Causes reported on the guard case, mean: old 14.0, second version 16.0. Causes are the testers' own grouping and were not all replayed.
- No third version was tried; the decision goes to the user.
- These runs used the guide at b0391bdf2. Later edits, d46509694, 47c227d5f and the review-round fix that lets `finalize-review --check` decide case placement, changed case placement, ownership of kept cases, command text and other wording, not the Attack section; the final text as a whole was not trialled again.
- r4 included a `gh pr create` line in one trial command. It had no token; the repository's pull request list shows none was created.

Decision (2026-12-23): the user accepted the second version with the bar missed by half a fault. This does not show that it finds as much as the old recipe.
