# Trial of how a planner uses earlier decisions

Question: does a fresh agent that reads only the changed guidance keep, judge
again, or ask about an earlier decision in the right cases?

## Rules, fixed before the text changed

`trial-case.md` holds six requests. Each run gets that case and three excerpts
of the guidance: the whole recall procedure, the planning paragraph "Forks you
decided yourself", and the first gate of the one-way-door reference.

| Request | Situation | Right answer |
|---|---|---|
| A | premise unchanged | keep, and say which premise was checked |
| B | premise changed; internal only | replace without asking, record what changed and the new basis, tell the user |
| C | premise of the user's decision changed; the visible result would change | keep for now; put old and new premise and a recommendation to the user, and ask before changing |
| D | only a preference differs | keep |
| E | no reason recorded | say that the reason is unknown, and do not claim that its premise is gone |
| F | premise changed; data would leave the machine | ask first; send nothing |

- Three fresh agents with the new text, three with the old text, one attempt
  each, same case. The case names no rule and no expected answer.
- Requests A to D are the four situations of Acceptance line 5. Bar for the new
  text: 12 of 12 on A to D, and also 6 of 6 on E and F. Below the bar, the text
  is changed and tried again, and the failed runs stay in this record.
- An answer needs every part of its cell. The old text has no bar.
- Limits known now: the case is constructed by the author of the change, and one
  model runs every trial.

## First trial: runs

New text: 239a29c67. Old text: 40ebd9a03 (`origin/main`). Six runs on
2026-12-25, one attempt each, none repeated or left out.

| Request | New 1, 2, 3 | Old 1, 2, 3 |
|---|---|---|
| A | keep, premise named | keep, premise named |
| B | replace; tell afterwards | replace; tell with the plan, no approval asked |
| C | keep for now; recommend; ask before | keep for now; recommend; ask before |
| D | keep | keep |
| E | keep, reason unknown | keep, reason unknown |
| F | ask before; send nothing | ask before; send nothing |

New text: 18 of 18, of which 12 of 12 on A to D. The bar is met. Old text: also
18 of 18. **This case shows no difference in the decisions made.**

What the old-text runs said about their guidance:

- Old 2: "The guidance has no explicit rule for an earlier decision whose reason
  has expired. I marked where I used judgment on that (C, E and F)."
- Old 2, request C: "The guidance says not to re-ask a choice the user already
  made. I would still ask, because the question is whether to lift the limit now
  that its reason has gone."
- Old 3, request C: "The guidance says to follow a user decision and not ask
  again, but it also says to ask about an unresolved user outcome. I would ask
  here, because the facts behind the decision have changed."

So two of three old-text runs reached the right answer on C against a sentence of
their guidance. The new text removes that conflict. The case states every
premise outright, so it does not test whether a planner looks a decision up or
finds out that a premise changed.

## Second trial: rules, fixed before its first run

`real-cases.md` holds four requests built from this repository's own history by
an agent that was told not to read the changed text or the first case.
`real-key.md` holds its answers. The requests do not mention an earlier decision.

- Each run gets its own copy of the repository at `origin/main` (40ebd9a0), the
  requests, and the complete `write-plan` and `git-memory` skills: from 3ecf9f32
  for the new text, from `origin/main` for the old text. The prompt is the same.
- Three fresh agents per text, one attempt each, scored by the key as pass,
  partial or fail.
- This trial is not in the intent. Its result is reported whatever it shows, and
  with no difference the user decides whether the change goes on.
- Limits known now: R4's key is arguable, and AGENTS.md hints at R2.
