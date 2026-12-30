# Fixed CLI

A fixed CLI is the user's standing authorization to send each change's reviews
to it, so it adds no question at ① or later. Check its
executor locally and follow the existing review failure behavior if it is not
usable; do not silently substitute another model or provider. `agy` is a valid
executor only when its selected model has the requested family and
`loom-code:external-review` verifies its explicit settings.

As the configured name, `agy` equals `google`: pass the policy's `fixed_vendor`
as `gemini` for `agy` or `google`, `codex` for `openai`, `claude` for
`anthropic`, and any other name unchanged, so `agy` must then run a Google model.

The user may cancel a fixed CLI for a single change via `selection-confirmed: none`
(see `second-vendor-record.md`). Repo defaults stay unchanged when a single
change is cancelled this way.
