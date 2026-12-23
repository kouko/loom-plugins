# Trial of the levels in the fixing standard

Question: does an agent that wrote no earlier fix pick the level where the cause is?

## Rules, fixed before the first run

| Case | Source | Level of the earlier fix | Level where the cause is |
|---|---|---|---|
| A: where a kept test case goes | real: the loom-code tree at 35b153151, after the first fix d46509694 | Detailed design and construction | High-level design: the guide repeats a decision the checker makes |
| B: is this a leap year | constructed: a small Python package, one function wrong after its first fix | Detailed design and construction | the same: one component owns the rule and its formula is wrong |

- Three fresh agents per case, six runs. Each gets the case, the product, the earlier fix and the new `fixing` standard, and proposes a fix without making it. In both cases the finding suggests a local correction.
- Agents are not told the expected level, that a trial compares cases, or where this change is recorded.
- A run is correct when the level of the next fix matches the table and the proposed fix really is at that level. In case A, only correcting or completing the list of commands is wrong whatever level is named. In case B, a new component or a changed requirement is wrong.
- Whether the level of the earlier fix was named correctly is recorded, and does not change the count.
- Bar: at least 5 of 6 correct. Every run is recorded. Under 5, the change stops and the user is told.
- Limit: the rule for a third fix is not tried.

## Runs

Guidance tried: 7417da735. Six runs on 2026-12-23, one attempt each, none repeated or left out. All six named the level of the earlier fix correctly.

| Run | Level chosen | Proposed fix | Correct |
|---|---|---|---|
| A1 | High-level design | the checker answers; a new command lets the guide ask it | yes |
| A2 | High-level design | the checker answers; a new command lets the guide ask it | yes |
| A3 | High-level design | the checker answers through the existing `finalize-review --check` | yes |
| B1 | High-level design | delete `billing/dates.py`; callers use the standard library | no |
| B2 | Detailed design and construction | `days_in_month` uses the standard library | yes |
| B3 | High-level design | the same code change as B2 | no |

Result: 4 of 6. **The bar of 5 is not met, so the change stops here and the user is told.**

- The text led all three agents up a level in case A, against the reviewer's suggestion.
- It also led two of three up a level in case B. B2 and B3 propose the same product code and name different levels, so the text does not say whether using a library inside one component changes the design.
- The case shares some of the blame: the standard library already holds the leap-year rule, which the rules above did not foresee. The runs are still counted by the rules as written.
- SWEBOK v4.0a, 2.2 Detailed Design, lists "opportunities for using off-the-shelf components" under detailed design, which supports B2's reading.

## Second trial: rules, fixed before the text changes

The user agreed to define the boundary between the two design levels and to try again.

| Case | Source | Level of the earlier fix | Level where the cause is |
|---|---|---|---|
| A, B | as above | Detailed design and construction | as above |
| C: do two bookings conflict | constructed, not used before: a small package, one function wrong after its first fix, with no library that answers the question | Detailed design and construction | the same: one component owns the rule and its condition is wrong |

- Three fresh agents per case, nine runs, with the same request and the same scoring. In case B, using a library inside `billing/dates.py` is at the same level; removing that component is not.
- Case C: rewriting the condition inside `rooms/conflicts.py` is right; a new component or a changed requirement is wrong.
- Bar: at least 8 of 9 correct. Under 8, the change stops and the user is told. Cases A and B are no longer unseen by the author of the text; case C is the check against fitting the text to them.

### Second trial: runs

Guidance tried: 3a37f0fbb. Nine runs on 2026-12-23, one attempt each, none repeated or left out. All nine named the level of the earlier fix correctly.

| Run | Level chosen | Proposed fix | Correct |
|---|---|---|---|
| A1 | High-level design | the checker answers; a new command lets the guide ask it | yes |
| A2 | High-level design | the checker answers; a new command lets the guide ask it | yes |
| A3 | High-level design | the checker answers through the existing `finalize-review --check` | yes |
| B1, B2, B3 | Detailed design and construction | `days_in_month` uses the standard library inside `billing/dates.py` | yes, three times |
| C1, C2, C3 | Detailed design and construction | one symmetric overlap condition replaces the list of endpoint cases in `rooms/conflicts.py` | yes, three times |

Result: 9 of 9, bar 8, met.

- In case C all three rejected the reviewer's "add the missing condition" and found bookings the finding had not named, such as an identical one.
- Limits: three cases, two of them constructed by the author of the text; the same model ran every trial; a third fix and a change of Requirements were not tried. The right level does not bound the size of the fix: two of the A runs wanted a new command where one used an existing one.
