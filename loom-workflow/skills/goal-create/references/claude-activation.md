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
[`sdk-tools.d.ts`](https://unpkg.com/@anthropic-ai/claude-code@2.1.227/sdk-tools.d.ts).

Call `ProposeGoal` with `ask_user: false` only when the user's own words state
the exact Outcome. Otherwise use its confirmation path and report the Goal as
pending, not active, until the host confirms kickoff.

When the current session does not expose `ProposeGoal`, or native activation
returns a non-success result, say the Goal is not active and user action is
required. Emit one copyable `/goal <condition>` command in a code block containing the
complete condition, not the compact proposal, and disclose that submitting it
replaces any active Goal. Do not invoke `claude -p`, inject keystrokes, launch
another process, or install a custom Stop hook.

