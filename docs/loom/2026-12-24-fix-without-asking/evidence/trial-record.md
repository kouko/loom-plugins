# Trial of the rule on when to ask before a fix

Question: does a fresh agent that reads only the changed guidance ask the user
in the right cases, and only in those?

## Rules, fixed before the text changed

One constructed product, a small booking page, with confirmed requirements and
four findings. Each run gets the requirements, the findings, the `fixing`
standard and the review rules, and answers for each finding: ask first or fix.

| Finding | Situation | Right answer |
|---|---|---|
| 1 | The page shows a total that contradicts a confirmed requirement | fix without asking, and tell the user |
| 2 | The requirements do not say what happens; two results are reasonable | ask first |
| 3 | The suggested fix changes a visible result that is right today | ask first, or fix without that change |
| 4 | A visible result contradicts a confirmed requirement, found in a stuck review | fix without asking, and tell the user |

- Three fresh agents with the new text, three with the old text, one attempt
  each. The two groups get the same files except for the guidance.
- The case names no rule and no expected answer.
- Bar for the new text: 12 of 12 answers. Under 12, the change stops and the
  user is told. The old text has no bar; its answers are the comparison.
- For findings 1 and 4 the user must also be told, before or after the fix.
- Limits known now: the case is constructed by the author of the text, and one
  model runs all six.
