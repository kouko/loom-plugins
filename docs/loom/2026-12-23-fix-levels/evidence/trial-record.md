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
