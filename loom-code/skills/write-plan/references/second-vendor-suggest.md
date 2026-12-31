# `second-vendor: suggest`

Run the policy only after the plan's Risk lines exist and both Step 5 checks
(`plan` and `intake`) pass. A suggestion selects no vendor and authorizes no
execution.

Tell the user, then continue without waiting in every case. By `notice_kind`,
the heading's meaning and what the cell says:

- `availability` — `Independent review from a different model family`; the
  returned model candidate is available.
- `recommendation` — the same plus `recommended`; recommend the candidate, with
  the returned `recommendation_reasons` and their anchors.
- `availability-unverified` — `Outside model family unverified`; only the
  locally available executor and a possible outside model family, explicitly
  unverified for lack of model evidence.

Render each initial notice in the user's conversation language as a one-column
Markdown table, readable raw: exactly one heading and one descriptive cell, with
exactly two blank lines before and after. The cell also names the vendor,
executor, model and provider family when returned, the opt-in cutoff, and
`continue without waiting`.

The cutoff: only a reply received in the active task before Closing Review starts
can authorize this change's discovery or selection. No background listener,
reminder or persistent opt-in state exists. A later reply gets
`next-change-only` and changes neither the current reviewer nor the standing
default. No reply means no second vendor for this change.

On an opt-in reply, before any discovery or selection, read and follow
[the selection procedure](second-vendor-record.md).
