# `second-vendor: ask`

Ask one cross-model review question on each change without a qualifying direct
user request.

Skip the per-change question when a direct user request names an outside coding agent and an unambiguous active review target.
Skip it, and write the [selection record](second-vendor-record.md), only when
that request covers the change's code review; one for the plan alone does
neither. A direct request adds nothing to `## Questions asked`. If provider or
target is ambiguous, or material scope expands beyond the active task, ask for
the missing choice. A suggestion alone does not authorize review:
ask one per-change question.

Probe locally first. When no eligible or unverified executor is runnable, say
that no such review tool is currently available and continue without asking.

Otherwise ask whether to use the named candidate for an independent review by a
different model family; for unverified `agy`, say its family will be checked
after they accept. Offer two choices, meaning `decline this change` and
`use <tool>`, in the user's conversation language. Prefer the host's native
question tool and its live schema: `AskUserQuestion` on Claude Code,
`request_user_input` on Codex, each only when available to the current agent
and mode. If it requires a recommended option, recommend declining, so extra
quota use and repository-data egress stay opt-in. Without a native tool, ask one
blocking plain-language Markdown question with the same choices and no
recommendation.

Add the question to step 3's running list, for the plan's `## Questions asked`
and the intent's decision record. The answer declines cross-model review for
this change or names a CLI ([record it](second-vendor-record.md)); it never
rewrites the KICKOFF line.

After a covering request or accepted answer, reviews run without a second
question; the `loom-code:external-review` disclosure is a notice.
