# Led multi-turn conversation

This agent leads; the other agent only answers.

1. Start only when the target agent is idle.
2. Record the target's pane id, agent and agent_session. Before every
   send, re-resolve the target by that pane id: never by name, never with
   `--current`, never this agent's own pane (`$HERDR_PANE_ID`). If the
   pane's agent or agent_session changed, stop.
3. Round cap: 5 unless the user sets another.
4. Pass `--timeout 300000` on every wait.
5. On a timeout, a `blocked` state or a changed target, end the
   conversation with a report to the user. Never resend.
6. When a screen read does not show the complete reply, use the official
   file hand-off: create the directory with `mktemp -d`, outside the repo,
   ask the other agent to write its reply there, read the
   file, and delete the directory whenever the conversation ends, including
   on a timeout, a `blocked` state or a changed target.
7. At the round cap or when done, report the outcome to the user.

## Known pitfalls

- #2900: `--current` outside a herdr pane falls back to the focused pane,
  which may be the user's.
- #4764: an agent name can be reused by a new agent after the old one
  exits, so a name may point at a different agent.
- #5462: `agent read --lines` can return only the visible screen for a
  short Claude transcript; use the file hand-off for full replies.
