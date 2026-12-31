# Fixed CLI

A fixed CLI is the user's standing authorization to send each change's reviews
to it. Check it locally; if unusable, follow the existing review failure
behavior and never silently substitute another model or provider. `agy` is valid
only when its selected model has the requested family and
`loom-code:external-review` verifies its explicit settings.

Pass `fixed_vendor` as `gemini` for `agy` or `google` (so `agy` must run a
Google model), `codex` for `openai`, `claude` for `anthropic`, and any other
name unchanged.

The user may cancel a fixed CLI for a single change via
[`selection-confirmed: none`](second-vendor-record.md); repo defaults stay
unchanged.
