# Second-vendor selection

## Under `suggest`, after an opt-in reply

The reply authorizes this change's reviews. For `availability-unverified`, reevaluate
with `response: "accept"` and
no `response_vendor`: `discovery-authorized` permits only bounded model
discovery for `effective_executor` within `allowed_vendors`. It is not a
selected reviewer and must not produce a `selection-confirmed` plan line.
Discover through `loom-code:external-review`, which notifies the user first.
Then identify a concrete model and verify its family;
reevaluate with that candidate and `response_vendor`. Do
not ask a second time unless the executor, review target
or allowed model families change. If discovery finds no eligible model,
report the limitation and do not record a reviewer.

The resolver's `effective_executor`/`effective_model` fields identify the
candidate. Write the record below only when the concrete-candidate reevaluation
returns `selection-confirmed`.

## Selection record

Write this only once the user has selected a reviewer for the change's code review. Append
`user-decided — second-vendor selection-confirmed: <vendor>` to the plan's
`## Risks` section and commit that plan edit before Closing Review starts; the
plan charter's `plan-maintained` edits-after rule authorizes this even after
the initial plan commit. When plan is skipped, append the exact Markdown bullet
`- user-decided — second-vendor selection-confirmed: <vendor>` to the
confirmed intent's `## Constraints` instead; if a plan is created later, copy
the unbulleted line into its Risks before review. The checker reads plan Risks
first and intent Constraints when plan is absent or has no selection.

`<vendor>` is the selected model's provider family, not the executable. Write
`openai` or `codex`; `google`, `gemini` or `agy`; `anthropic` or `claude`. The
names in each group mean the same, so `agy` here selects a Google model, not
any model that CLI can run. The checker refuses any other name except
`none`, which the next section covers. Closing Review consumes the line as the
selected reviewer; it is a result record, not a fabricated entry in
`## Questions asked`. Keep the user's verbatim request outside this line.

## Per-change cancellation

Write `user-decided — second-vendor selection-confirmed: none` in the plan's
`## Risks` section (or `- user-decided — second-vendor selection-confirmed: none`
in the confirmed intent's `## Constraints` when plan is skipped) only when the
user explicitly cancels a repo-fixed external reviewer for this change. An agent
must never write `selection-confirmed: none` unilaterally or skip a fixed
external reviewer without explicit user cancellation. A later explicit
re-selection of a vendor overrides `selection-confirmed: none` for this change.
