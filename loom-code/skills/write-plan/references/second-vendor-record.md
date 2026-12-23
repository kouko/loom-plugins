# Second-vendor selection

## Under `suggest`, after an opt-in reply

For `availability-unverified`, at the existing consent checkpoint,
record the executor, readable scope, cost, vendor egress, local execution and
the allowed non-host model families. Reevaluate with `response: "accept"` and
no `response_vendor`: `discovery-authorized` permits only bounded model
discovery for `effective_executor` within `allowed_vendors`. It is not a
selected reviewer and must not produce a `selection-confirmed` plan line.
After consented discovery, identify a concrete model and verify its family;
reevaluate with that candidate and `response_vendor` under the same approval. Do
not ask a second time unless executor, readable scope, cost/egress disclosure,
or allowed model-family bounds change. If discovery finds no eligible model,
report the limitation and do not record a reviewer.

The resolver's `effective_executor`/`effective_model` fields identify the
candidate. Write the record below only when the concrete-candidate reevaluation
returns `selection-confirmed`.

## Selection record

Write this only once the user has selected a reviewer. Append
`user-decided — second-vendor selection-confirmed: <vendor>` to the plan's
`## Risks` section and commit that plan edit before Closing Review starts; the
plan charter's `plan-maintained` edits-after rule authorizes this even after
the initial plan commit. When plan is skipped, append the exact Markdown bullet
`- user-decided — second-vendor selection-confirmed: <vendor>` to the
confirmed intent's `## Constraints` instead; if a plan is created later, copy
the unbulleted line into its Risks before review. The checker reads plan Risks
first and intent Constraints when plan is absent or has no selection.

`<vendor>` is the selected model's provider family, not the executable; the
selected executor and model remain in the approved execution record. Closing
Review consumes the line as the selected reviewer; it is a result record, not
a fabricated entry in `## Questions asked`. Keep the user's verbatim request
outside this line.
