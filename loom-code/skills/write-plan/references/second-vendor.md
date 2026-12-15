# Second-vendor modes

Read this entire policy before probing or invoking the resolver. When listing
decision points or composing ①, include only an unanswered `ask` choice that
meets the conditions below. A fixed choice and `suggest` add no selection
question. Keep review authorization out of intent content except for the
skipped-plan Constraints record below. Keep the user's verbatim request in
the dispatch record, outside that machine line.

## Second vendor

Antigravity CLI has no verified second-vendor runner yet, so an agy host
probes no vendor: `suggest` and a declined `ask` continue without a second
vendor. A fixed CLI or an accepted `ask` answer cannot run on Antigravity CLI,
so Closing Review follows the existing review failure behavior: it reports the
blocker and never silently drops the second vendor.

## Availability probe

An independent cross-model review counts only when the **selected model's
provider family** differs from the current model's family. CLI names alone do
not establish this: `agy` can run models from several families. Map provider
families to the standing values `claude` (Anthropic), `codex` (OpenAI), and
`gemini` (Google); the plan's `selection-confirmed` value remains that family.
Detect a locally installed executor with `command -v <cli>` **and** a local
`<cli> --version` check that exits 0. The eligible executors are `claude`,
`codex`, and `agy`. In zsh `command -v` may print an alias or a
function body rather than a path; do not try to parse it. **Any non-empty
output plus a `<cli> --version` that exits 0 counts as present**, and
nothing else does. Never `which`: it reports shell aliases and stale
hashes. An installed CLI alone is not evidence of a different model family.

Before recorded consent, do not run network-backed model discovery, a model
probe, or an outside review. An installed `agy` with no approved model evidence
may be supplied as `{executor: "agy"}`. The resolver then emits
`availability-unverified`: describe a possible outside model family, explicitly
say that its family is unverified, and continue without waiting. This notice
does not select a vendor or authorize execution. If already authorized model
evidence is available, pass each candidate as `{executor, model, vendor}` in
`usable_vendors` after
checking the model identifier's family. `host_vendor` is the current **model**
family, including when the host is Antigravity CLI. Exclude same-family
candidates even when they use a different executable. If no model family is
known, do not guess from CLI branding. The policy
chooses canonical family order, then executor and model order. Its
`notice_executor`/`notice_model` or `effective_executor`/`effective_model`
fields identify the actual candidate. Do not install or authenticate CLIs.
When `docs/loom/KICKOFF-DEFAULTS.md` lacks a `second-vendor:` line, initialize
it without a question. For a missing file use the template below, replacing
its example selection so the file has just one line for this key. Record
`- second-vendor: suggest — default non-blocking visibility (<date>)`.

## Policy invocation

The plugin root is `${CLAUDE_PLUGIN_ROOT}` on Claude Code; on any other host
it is the directory three levels above this reference's directory
(`references/` → `write-plan/` → `skills/` → the plugin root).

Probe only the eligible other-vendor CLIs described in Availability probe
above, then pass one JSON object on stdin with
exactly these keys: `contract_version` (integer 1), `configured_mode`,
`host_vendor`, `usable_vendors`, `risk_evidence` (anchored risk evidence),
`response` (`pending` | `decline` | `accept`), `response_vendor` (only with
`accept`), `review_started` (whether Closing Review has started), and
`fixed_vendor` (only in fixed mode), to:

```
"${CLAUDE_PLUGIN_ROOT}/scripts/loom-python" --repair --script second_vendor_policy.py
```

Treat the JSON result as the decision: render its `notice_kind`,
`notice_vendor`, and `recommendation_reasons`; do not repeat risk mapping.
This reference owns notice timing and the no-listener boundary.

## `second-vendor: suggest`

Run the policy only after the plan's Risk lines exist and both Step 5 checks
pass. A suggestion grants no execution authorization. The policy owns risk
classification and vendor choice; the station supplies grounded risk items
as `{signal, anchors}`; do not reclassify risk or synthesize a reason
the returned JSON did not contain.

For `availability`, tell the user that the returned model candidate is
available. For `recommendation`, recommend it and render the returned
`recommendation_reasons` with their anchors. In both cases, continue without
waiting. There is no background listener, reminder, or persistent opt-in
state: only a reply received in the active task before Closing Review starts
can authorize this change's discovery or selection.
For `availability-unverified`, describe only the locally available executor
and the missing model-family evidence. At the existing consent checkpoint,
record the executor, readable scope, cost, vendor egress, local execution and
the allowed non-host model families. Reevaluate with `response: "accept"` and
no `response_vendor`: `discovery-authorized` permits only bounded model
discovery for `effective_executor` within `allowed_vendors`. It is not a
selected reviewer and must not produce a `selection-confirmed` plan line.
After consented discovery, identify a concrete model and verify its family;
reevaluate with that candidate and `response_vendor` under the same approval.
Only `selection-confirmed` then records the provider family in plan Risks, or
in intent Constraints when plan is skipped. Do
not ask a second time unless executor, readable scope, cost/egress disclosure,
or allowed model-family bounds change. If discovery finds no eligible model,
report the limitation and do not record a reviewer.

Render each initial suggest notice as a one-column Markdown table with exactly one
heading and one descriptive cell. Emit exactly two blank lines before and after
the table. Keep the source readable as raw Markdown:

```markdown


| <heading> |
|---|
| <description> |


```

Use the semantic heading `Independent review from a different model family`
for availability, `Independent review from a different model family
recommended` for recommendation, and `Outside model family unverified` for
availability-unverified. Render the heading and description in the
user's current conversation language. Put the vendor, grounded reasons when
present, opt-in cutoff, and `continue without waiting` statement together in
the single description cell. Name the executor, model and provider family when
the result supplies them. Add no second column or decorative row.

Only when the concrete-candidate reevaluation returns `selection-confirmed`, append
`user-decided — second-vendor selection-confirmed: <vendor>` to the plan's
`## Risks` section and commit that plan edit before Closing Review starts.
When plan is skipped, append the exact Markdown bullet
`- user-decided — second-vendor selection-confirmed: <vendor>` to the
confirmed intent's `## Constraints` instead. If a plan is created later, copy
the unbulleted line into its Risks before review. The checker reads plan Risks
first and intent Constraints when plan is absent or has no selection.
Here `<vendor>` is the selected model's provider family, not the executable;
the selected executor and model remain in the approved execution record.
The plan charter's `plan-maintained` edits-after rule authorizes this update
even when the initial plan commit already exists. Closing Review consumes
that line as the selected reviewer; it is a result record, not a fabricated
entry in `## Questions asked`.

A reply after Closing Review starts gets the policy's `next-change-only`
result; it does not mutate the current reviewer identity or the standing
default. No reply means no second vendor for this change.

## `second-vendor: ask`

`ask` is a standing choice that puts one cross-model review question to the
user on each change that lacks a qualifying direct user request. Skip the per-change question when a direct user request names an outside coding agent and an unambiguous active review target.
That request authorizes one review without a second question. Quote
that request, target and final `selected_executor` in JSON
`authorization_source` at dispatch; record the provider family in the separate
machine line above. Do not add a question to
`## Questions asked`. Show cost, vendor
egress, `review_root`, outside-root access and local-execution disclosure
before any network-backed discovery or execution, without asking for the same
review again. The execution record keeps the complete disclosure fields;
they state what was shown, not separate acknowledgments. If provider or target
is ambiguous, or material scope expands beyond the active task, ask for the
missing choice. A suggestion alone does not authorize review, so under `ask`
ask one per-change question as below. The answer governs only that change
and never rewrites the KICKOFF line. Check local executable availability
first, but defer model discovery and execution until authorization and
disclosure are recorded for the specific executor and review root.

With a runnable candidate or an unverified `agy`, prefer the current host's
native question tool.
Claude Code uses `AskUserQuestion` when it is available in the current agent;
the authoritative tool reference names that tool and owns its live schema
([Claude Code tools reference](https://code.claude.com/docs/en/tools-reference)).
Codex uses `request_user_input` only when the host exposes it in the active
mode; its live tool schema owns the valid question shape and availability, and
the official implementation enforces both mode and root-thread availability
([Codex handler](https://github.com/openai/codex/blob/main/codex-rs/core/src/tools/handlers/request_user_input.rs)).
Ask whether to use the named candidate for an independent review by a different
model family; for unverified `agy`, say eligibility will be established after
consented discovery. Treat the two choice meanings as `decline this change` and
`use <tool>`, and render both choices in the user's current conversation
language. If the native interface requires one option to be recommended, mark
`decline this change` as recommended so extra quota use and repository-data
egress remain opt-in.

When a runnable executor exists but the native tool is unavailable, ask one
blocking plain-language Markdown question with the same two choices and no
fabricated recommendation. When no eligible or unverified executor is runnable,
state that no such review tool is currently available and continue without asking.

Add the question to the running list kept in step 3, so it lands in the
plan's `## Questions asked` section and the intent's decision record. That
answer names a CLI or declines cross-model review for this change.

## Fixed CLI

A fixed provider choice remains the standing reviewer choice. Check its
executor locally and follow the existing review failure behavior if it is not
usable; do not silently substitute another model or provider. `agy` is a valid
executor only when its selected model has the requested family and the shared
external-review execution contract verifies its explicit settings. A fixed
choice without recorded cost, vendor-egress, readable-scope and local-execution
consent must be confirmed at the existing intent decision point before any
network-backed discovery or review.

## Defaults template

```markdown
# Kickoff Defaults

> Minted from loom-code's contract package. From that moment it is
> THIS repo's own file — it never syncs back to the plugin; edit it
> freely.

<!-- One line per key, grammar `- <key>: <value> — <reason> (<date>)`.
Keys are declared in the `kickoff_defaults` list of loom-code's contract
manifest; loom-code's checker reads this file. Absent key = default. -->

- second-vendor: suggest — report another available model vendor without blocking; provider use remains opt-in (<date>)
- package-tests: <command> — the command a checkpoint's package-test probe must record; `none — <why>` when this repo has no suite (<date>)
- standing-docs: waived — <why> (<date>)          # silences the three-line WARN only; never the product PRINCIPLES rejection
- session-start-baseline: <sha> <words> — measured by running loom-code's `hooks/session-start` script with `</dev/null` and counting words with `python3 -c 'import sys;print(len(sys.stdin.read().split()))'` in an empty git repo (Python str.split — wc disagrees between macOS and GNU) (<date>)
- interface-surfaces: **/cli/**, **/api/**, **/commands/**, **/*.tsx, **/templates/** — <why> (<date>)   # this is the default; edit to match the repo
- artifact-types: <glob>=<type> — <why> (<date>)
```
