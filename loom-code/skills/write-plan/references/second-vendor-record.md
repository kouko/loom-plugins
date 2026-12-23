# Second-vendor selection record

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
