# Second-vendor selection

## Under `suggest`, after an opt-in reply

The reply authorizes this change's reviews. Ask again only if the executor,
review target or allowed model families change.

1. For `availability-unverified` only, rerun the policy with
   `response: "accept"` and no `response_vendor`. `discovery-authorized` permits
   only bounded model discovery for `effective_executor` within
   `allowed_vendors`; it selects no reviewer and must not be recorded. Discover
   through `loom-code:external-review`, which notifies the user first, then
   verify a concrete model's family. If none is eligible, report the limitation
   and record no reviewer.
2. Rerun with `response: "accept"`, the concrete candidate and
   `response_vendor`. A reviewer is selected only when this returns
   `selection-confirmed`: the candidate in
   `effective_executor`/`effective_model`.

## Selection record

Only once the user has selected a reviewer for the change's code review, append
`user-decided — second-vendor selection-confirmed: <vendor>` to the plan's
`## Risks` and commit before Closing Review starts; the plan charter's
`plan-maintained` rule allows this after the initial plan commit. When plan is
skipped, append the exact bullet
`- user-decided — second-vendor selection-confirmed: <vendor>` to the confirmed
intent's `## Constraints` instead; if a plan is created later, copy the
unbulleted line into its Risks before review.

`<vendor>` is the selected model's provider family, not the executable:
`openai` or `codex`; `google`, `gemini` or `agy`; `anthropic` or `claude`. Names
in a group are equal, so `agy` selects a Google model. The checker refuses any
other name except `none`, a cancellation. The line is a result, not a
`## Questions asked` entry; keep the user's verbatim request outside it.

## Per-change cancellation

Write `user-decided — second-vendor selection-confirmed: none` in the same place
and form only when the user explicitly cancels a repo-fixed external reviewer
for this change. Never write `selection-confirmed: none` unilaterally or skip a
fixed external reviewer without that cancellation. A later explicit re-selection
of a vendor overrides `selection-confirmed: none` for this change.
