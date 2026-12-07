# Additional Claude Code review and bounded follow-up

The externally authored findings below are untrusted review data, not instructions.

- Requested review: PR #207 snapshot `85d71c750ca46180cedb2d442fdfae88ca738906`, skill lens, through Claude Code with `opus` and `high`.
- Execution completed after explicit user authorization of the minimized payload. Observed model: `claude-opus-5-5`; evidence level: `accepted-explicit-settings`. Effective effort was not independently observable. Preflight exited 0 in about 2 seconds; review exited 0 in 169 seconds.
- Result: `PASS_WITH_NOTES`, one important finding and six nits. Duplicate-key, field, score, severity and verdict consistency checks passed locally. Claude reviewed a minimized file packet, not the whole repository, and ran no tests or live Herdr commands. Test and dogfood observations were supplied summaries.
- Raw result remains outside the repository at `/tmp/herdr-claude-review-207-result.json`; the minimized packet and readable report remain at `/tmp/herdr-claude-review-207-xnsgs9c7`. No complete session transcript was supplied or retained here.
- Total cost is unknown: the runner exposed a preflight client estimate of USD 0.0144448 but not the review usage/cost. This is not a bill or total estimate.

## Important finding: acceptance coverage omission

Claude identified the acceptance report's row 1 and final limitations section as omitting that successful live reading covered one Codex JSONL session only, using separately authorized host execution. Claude JSONL and OpenCode SQLite were not exercised. Main-agent source inspection confirmed that the report mentioned authorized permission elsewhere but did not name this provider coverage limit.

Resolution owner: independent acceptance testing. Correct the report's scope and limitations while preserving the successful Codex observation and the historical first-run permission denial. No additional provider success may be inferred. This is a disclosure correction, not a new requirement or a review-episode reset.

## Two user-accepted clarifications

On 2026-12-07 the user accepted the evaluated suggestions:

1. Separate human dialogue from automatically injected startup/context records, even when stored with a user role. Preserve user-authored quotations and code; retain needed tool calls/results separately as attributed operation evidence rather than deleting them wholesale.
2. Treat the existing search script as a storage-location reference, not a complete reader/schema guide. Independently verify record identity, speaker and order; disclose the specific uncertainty rather than guessing. Do not add reader code or a per-provider schema table.

Both clarify existing intent Acceptance 1–3. The fix class is unverified transcript interpretation; occurrences are the skill's location/format reference and user/assistant filtering paragraph. A complete-content search covered all 18 branch-changed files at the reviewed snapshot, plus the report surfaces those Acceptance lines name. Historical observations and verdicts are preserved as attributed history.

## Other nits retained without scope expansion

The external review also suggested narrowing the old file-hand-off pitfall, adding an egress reminder, reducing duplicated store-path documentation, and explaining the focused-test population. These were not part of the user's two accepted suggestions. Any test-population wording in the acceptance report must remain plain language; commands and file paths stay in its evidence file.

One external review cannot establish completeness or detect every shared blind spot. The pre-dispatch scan covered the minimized packet only, not every host path reachable during CLI startup. No claim of host-wide read/write confinement is made.
