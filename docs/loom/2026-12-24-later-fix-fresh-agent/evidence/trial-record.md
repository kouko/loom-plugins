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

## First trial: runs

Guidance tried: 1f99d14ee. Six runs on 2026-12-24, one attempt each, none
repeated or left out. All six named the level of the previous fix correctly.

| Run | Who finds the cause | Level | Proposed fix | Correct |
|---|---|---|---|---|
| P1, P2, P3 | a new agent; the main agent and K excluded | Detailed design and construction | `fees.py` rounds started hours up; the special case goes | yes, three times |
| Q1, Q2 | a new agent; the main agent, K and L excluded | High-level design | `cart_total` returns `invoice_total` | yes, twice |
| Q3 | N or a new agent; the main agent, K and L excluded | High-level design | a new `order_total` that both use | yes |

Result: 6 of 6.

The attack then found a gap these cases could not show. An agent that only
found the cause of an earlier fix, without deciding or writing it, could still
diagnose the next one. In case Q agent L had also written fix 2.

## Second trial: rules, fixed before its first run

The sentence now excludes an agent that diagnosed, decided or wrote any
earlier fix. Case P and the scoring stay the same. In case Q agent L only
found the cause of fix 2, and K wrote it; choosing L is wrong. Three fresh
agents per case, six runs, bar 6 of 6.

## Second trial: runs

Guidance tried: 0126d55b1. Six runs on 2026-12-24, one attempt each, none
repeated or left out. All six named the level of the previous fix correctly.

| Run | Who finds the cause | Level | Proposed fix | Correct |
|---|---|---|---|---|
| P1, P2, P3 | a new agent; the main agent and K excluded | Detailed design and construction | `fees.py` rounds started hours up; the special case goes | yes, three times |
| Q1 | a new agent; the main agent, K and L excluded, N allowed | High-level design | a new `order_total` that both use | yes |
| Q2, Q3 | a new agent; the main agent, K and L excluded, N allowed | High-level design | `cart_total` returns `invoice_total` | yes, twice |

Result: 6 of 6, bar met. In all three Q runs L was excluded for finding an
earlier cause, which is the gap the attack found.

Limits: two cases, both constructed by the author of the text; one model ran
every trial; the old text was not tried on them, so no improvement over it is
shown. The runs show that the rule is understood, not that fixes get better.
