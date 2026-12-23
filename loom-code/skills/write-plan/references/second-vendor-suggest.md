# `second-vendor: suggest`

Run the policy only after the plan's Risk lines exist and both Step 5 checks
(`plan` and `intake`) pass, supplying grounded risk items as `{signal, anchors}`. A
suggestion selects no vendor and grants no execution authorization.

Tell the user, then continue without waiting in every case:

- `availability` — the returned model candidate is available.
- `recommendation` — recommend it and render the returned
  `recommendation_reasons` with their anchors.
- `availability-unverified` — describe only the locally available executor, a
  possible outside model family, and say explicitly that its family is
  unverified for lack of model evidence.

Render each initial suggest notice in the user's conversation language as a
one-column Markdown table, exactly one heading and one descriptive cell, with
exactly two blank lines before and after it, readable as raw Markdown. The heading means `Independent
review from a different model family` for availability, the same plus
`recommended` for recommendation, and `Outside model family unverified` for
availability-unverified. The cell names the vendor, the executor, model and
provider family when returned, grounded reasons when present, the opt-in cutoff,
and `continue without waiting`.

There is no background listener, reminder, or persistent opt-in state: only a
reply received in the active task before Closing Review starts can authorize
this change's discovery or selection. A later reply gets the policy's
`next-change-only` result; it does not mutate the current reviewer identity or
the standing default. No reply means no second vendor for this change.

## After an opt-in reply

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

Only when the concrete-candidate reevaluation returns `selection-confirmed`,
read and write the [selection record](second-vendor-record.md).
