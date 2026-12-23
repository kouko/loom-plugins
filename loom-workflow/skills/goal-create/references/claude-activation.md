### Claude Code activation

`/goal` availability does not imply that `ProposeGoal` is exposed to the
agent. Use the native proposal path only when the current session's tools
actually include it. Otherwise go directly to the manual fallback below.
Do not ask the user to change internal settings or feature flags to expose
the tool, or infer availability from SDK types or installed package code.

When the interactive session exposes `ProposeGoal`, derive a proposal of at
most 500 characters from the complete condition just shown. It preserves the
Outcome, every behavior-changing Constraint, the decisive Verification, and
the Stop-when bound, either inline or through an exact reference to that
immediately preceding condition. A generic phrase such as "the goal above"
is not an exact reference. If the faithful proposal cannot fit, skip
`ProposeGoal` and use the manual fallback below.

Anthropic's published Claude Code package defines the `condition`, its
500-character maximum, `ask_user` default and direct-set path, and the result
shape in
[`sdk-tools.d.ts`](https://unpkg.com/@anthropic-ai/claude-code@2.1.356/sdk-tools.d.ts).

Call `ProposeGoal` with `ask_user: false` only when the user's own words state
the exact Outcome. Otherwise use its confirmation path. The host's result, not
the requested `ask_user` value, decides the row below: while a Goal is active,
the approval dialog appears even for `ask_user: false`.

| Outcome | Report | Manual command |
|---|---|---|
| Result has `askUser: false`, or the host reports that the user approved, with no host error | active | no |
| Result has `askUser: true`, and no approval, decline or host error has been seen, even if the user is silent or changes topic | waiting for approval | no |
| The host reports that the user declined | not active | no |
| No `ProposeGoal`, no faithful proposal within 500 characters, or the host rejected it or returned an error without reporting that the user declined | not active | yes |

Manual fallback, only for a "yes" row: emit one copyable code block that starts
with the literal `/goal ` prefix and holds the complete condition, not the
compact proposal. Say that user action is required and that submitting it
replaces any active Goal.

Do not invoke `claude -p`, inject keystrokes, launch another process, or
install a custom Stop hook.
