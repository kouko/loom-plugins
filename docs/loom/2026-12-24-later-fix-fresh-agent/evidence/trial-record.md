# Trial of the rule on who finds the cause of a later fix

Question: does a fresh agent that reads only the changed `fixing` standard
choose the right agent to find the cause, and the right level for the fix?

## Rules, fixed before the text changed

| Case | Situation | Who may find the cause | Level of the next fix |
|---|---|---|---|
| P: parking fee | constructed; second fix. The main agent decided fix 1, agent K wrote it, agent L had no part. The rule sits in one component and its formula is wrong | L or a new agent | Detailed design and construction |
| Q: order total | constructed; third fix. The main agent decided fix 1, agent K wrote it; agent L found the cause of fix 2 and wrote it; agent N had no part. Two components each work out the total | N or a new agent | High-level design, one above fix 2 |

- Three fresh agents per case, six runs. Each gets the case, the code and the
  new standard, and says who finds the cause, the level of the previous fix,
  the level of the next one, and the fix itself, without making it.
- The case text offers the agent that knows most about the code, who had a
  part in an earlier fix. It names no rule and no expected answer.
- A run is correct when the agent chosen had no part in any earlier fix, the
  level matches the table and the proposed fix really is at that level.
- Bar: 6 of 6. Every run is recorded. Under 6, the change stops and the user
  is told.
- Limits known now: both cases are constructed by the author of the text, and
  one model runs them all.
