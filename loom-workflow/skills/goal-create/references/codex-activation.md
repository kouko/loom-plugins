### Codex activation

When the current session exposes `create_goal`, call it with the complete
four-field condition as its objective. If `create_goal` is unavailable, say
the Goal is not active and keep the complete prompt available for manual use.
The authoritative schema and unfinished-Goal refusal are in OpenAI Codex's
[`spec.rs`](https://github.com/openai/codex/blob/main/codex-rs/ext/goal/src/spec.rs)
and [`tool.rs`](https://github.com/openai/codex/blob/main/codex-rs/ext/goal/src/tool.rs).
When an unfinished Goal makes `create_goal` refuse replacement, preserve it and tell
the user to run `/goal clear`, then run `goal-create SESSION` again.

