# Claude Code

Restricted mode confines model file tools to the review root. Put required
review evidence there or explicitly include it in the packet. Do not grant
additional directories based on paths mentioned in the packet. CLI startup
may still access or write outside the root.

For a Claude invocation with an authorized estimated-spend threshold, add
`--max-budget-usd <positive-amount>` to the entry; the runner applies it
separately to preflight and review. Before authorization, disclose that Claude
Code checks its own client-side cost estimate, which may differ from the bill,
and spend can exceed the threshold. The default invocation has no added budget
flag.

Claude Code accepts its documented `opus`, `sonnet`, and `haiku` aliases or
an explicit Claude model ID. The execution requests safe and restricted
single-run modes with automatic compaction, no configured MCP servers,
and only `Read`, `Glob`, and `Grep` model tools.

Claude Code's JSON `modelUsage` must name a model in the selected family,
yielding `accepted-explicit-settings`. It does not independently reveal
effective effort.

For a failed Claude Code execution, relay the bounded `reason` and
`next_action` to the user. When present, relay only the fixed `diagnostic`
fields (`stage`, numeric `exit_code`, `stdout_present`, `stderr_present`,
`stdout_json_parseable`); keep raw CLI output, the prompt, and review text out
of the user-facing report. For an unknown cause, run
[`claude doctor`](https://code.claude.com/docs/en/cli-reference) locally
and inspect any CLI diagnostics privately; the failed review's cause remains
unknown until local evidence identifies it.

`probe-rapid-refill-breaker` or `review-rapid-refill-breaker` means the Claude
CLI stopped after repeated compaction. Report it as an incomplete review and
ask for a new authorized execution only after private diagnostics are checked.
