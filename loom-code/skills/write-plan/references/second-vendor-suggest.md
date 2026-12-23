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

On an opt-in reply, before any discovery or selection, read and follow
[the selection procedure](second-vendor-record.md).
