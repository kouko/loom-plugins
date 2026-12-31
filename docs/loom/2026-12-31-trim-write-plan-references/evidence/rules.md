# Where each rule went

Old text: `git show origin/main:<path>`. File names are relative to
`loom-code/skills/write-plan/references/`.

## Second vendor

Short names: main = `second-vendor.md`, ask = `second-vendor-ask.md`,
fixed = `second-vendor-fixed.md`, suggest = `second-vendor-suggest.md`,
record = `second-vendor-record.md`.
"Kept" means the same condition and result, possibly in fewer words.

### Old `second-vendor.md`

| Old rule | Now |
|---|---|
| Read the `second-vendor:` line of KICKOFF-DEFAULTS | Kept: main, opening |
| Absent line: initialize as `suggest` without a question, exact line given | Kept: main, opening |
| Missing file: copy the template, replace its example, one line for the key | Kept: main, opening |
| `${CLAUDE_PLUGIN_ROOT}` on Claude Code and on other hosts | Kept: main, opening |
| Read this file, then only the configured setting's file, in full, before probing or calling the policy | Kept: main, opening |
| Three routes, each with when to read it | Kept word for word: main, opening |
| Only an unanswered, qualifying `ask` choice joins the decision points; fixed and `suggest` add none | Kept: main, after the routes |
| "or composing ①" | Deleted: ① is one of the decision points the sentence already names |
| Review authorization stays out of intent content, except a skipped plan's record | Kept: main, after the routes |
| Antigravity has no verified runner; what each setting does there | Kept word for word: main, Second vendor (copied by closing-review's `external-dispatch.md`, also unchanged) |
| Independence means a different provider family of the selected model; the three families | Kept: main, Availability probe |
| Neither a CLI name nor an install establishes a family; `agy` runs several | Kept: main, Availability probe |
| "never guess an unknown family from CLI branding" | Deleted: duplicate of the row above |
| Exclude same-family candidates even under another executable | Kept: main, Availability probe |
| Eligible executors are `claude`, `codex`, `agy` | Kept: main, Availability probe |
| Probe only the other-vendor CLIs | Kept: moved from Policy invocation to main, Availability probe, where probing happens |
| Present means non-empty `command -v` output and `--version` exits 0, nothing else | Kept: main, Availability probe |
| In zsh do not parse the output; never `which`, with the reason | Kept: main, Availability probe |
| Do not install or authenticate CLIs | Kept: main, Availability probe |
| No network discovery, model probe or outside review without the user's choice | Kept: main, Availability probe; moved ahead of the probe steps |
| `usable_vendors` item shapes, authorized evidence, family check, bare `agy` | Kept: moved to that key in main, Policy invocation |
| `host_vendor` is the current model's family, on Antigravity too | Kept: moved to that key in main, Policy invocation |
| Nine exact input keys with their values and conditions | Kept, now a list: main, Policy invocation |
| Policy command | Kept word for word: main, Policy invocation |
| The JSON result is the decision; which fields to render; never reclassify or add a reason | Kept: main, Policy invocation |
| `notice_executor`/`notice_model` identify the actual candidate | Kept: main, Policy invocation |

### Old `second-vendor-ask.md`

| Old rule | Now |
|---|---|
| One question per change that lacks a qualifying direct request | Kept: ask, opening |
| `ask` is "a standing choice" | Deleted: main already says it is the configured setting |
| Skip when a direct request names an agent and an unambiguous target | Kept word for word: ask, second paragraph |
| Skip and record only when the request covers the code review; a plan-only request does neither | Kept: ask, second paragraph |
| A direct request adds nothing to `## Questions asked` | Kept: ask, second paragraph |
| Ask for the missing choice when provider or target is ambiguous or scope expands | Kept: ask, second paragraph |
| A suggestion alone does not authorize review; ask one question | Kept: ask, second paragraph |
| Check local executables first | Kept: ask, "Probe locally first" |
| Defer discovery and execution until authorization | Deleted: duplicate of main, Availability probe, "Without the user's choice" |
| No runnable eligible or unverified executor: say so and continue without asking | Kept: ask; moved before the question because it decides whether to ask |
| Ask about the named candidate, a different family; for `agy`, family checked after acceptance | Kept: ask, question paragraph |
| Two choice meanings, in the user's language | Kept: ask, question paragraph |
| Prefer the native tool; `AskUserQuestion` / `request_user_input` only when available in the agent or mode; the live schema decides the shape | Kept: ask, question paragraph |
| Links to the Claude Code tools page and the Codex handler source | Deleted: the agent sees its own live tool list and schema; no step opens these pages |
| If a recommendation is required, recommend declining, with the reason | Kept: ask, question paragraph |
| No native tool: one blocking Markdown question, same choices, no recommendation | Kept: ask, question paragraph |
| Add the question to step 3's list, for the plan section and the intent's decision record | Kept: ask, after the question |
| The answer names a CLI (record it) or declines for this change | Kept: ask, after the question |
| The answer never rewrites the KICKOFF line | Kept: ask; moved next to the answer |
| After a covering request or accepted answer, no second question; the disclosure is a notice | Kept: ask, last paragraph, in order of use |

### Old `second-vendor-fixed.md`

| Old rule | Now |
|---|---|
| Standing authorization to send each change's reviews | Kept: fixed, opening |
| Adds no question at ① or later | Deleted: duplicate of main, "a fixed CLI and `suggest` never add a selection question" |
| Check locally; if unusable follow the existing failure behavior; no silent substitute | Kept: fixed, opening |
| `agy` valid only with the requested family and verified explicit settings | Kept: fixed, opening |
| `fixed_vendor` name mapping; `agy` equals `google` and must run a Google model | Kept: fixed, second paragraph |
| The user may cancel for one change; repo defaults stay | Kept: fixed, last paragraph; the conditions are only in record, Per-change cancellation |

### Old `second-vendor-suggest.md`

| Old rule | Now |
|---|---|
| Run the policy only after Risk lines exist and both Step 5 checks pass | Kept: suggest, opening |
| Supply grounded risk items as `{signal, anchors}` | Moved to main, Policy invocation, `risk_evidence` |
| A suggestion selects nobody and authorizes no execution | Kept: suggest, opening |
| Tell the user, continue without waiting in every case | Kept: suggest, second paragraph |
| What each of the three notices says | Kept: suggest, list |
| Heading meaning per notice | Kept: moved into the same list, so each notice is described once |
| Table layout: language, one column, one heading, one cell, two blank lines, readable raw | Kept: suggest, layout paragraph |
| Cell names vendor, executor, model, family, cutoff, `continue without waiting` | Kept: suggest, layout paragraph |
| Cell names grounded reasons when present | Deleted there: duplicate of the `recommendation` item, the only notice that returns reasons |
| Only a reply in the active task before Closing Review starts can authorize | Kept: suggest, cutoff paragraph |
| No background listener, reminder or persistent opt-in state | Kept: suggest, cutoff paragraph |
| A later reply is `next-change-only`; reviewer and default unchanged | Kept: suggest, cutoff paragraph |
| No reply means no second vendor for this change | Kept: suggest, cutoff paragraph |
| On an opt-in reply, read the selection procedure before discovery or selection | Kept: suggest, last paragraph |

### Old `second-vendor-record.md`

| Old rule | Now |
|---|---|
| The reply authorizes this change's reviews | Kept: record, opening |
| No second question unless executor, target or allowed families change | Kept: record, opening |
| Unverified: rerun with `accept` and no `response_vendor`; bounded discovery only, within the returned executor and families | Kept: record, step 1 |
| `discovery-authorized` is not a selected reviewer and gives no record line | Kept: record, step 1 |
| Discover through `external-review`, which notifies first; verify a concrete model's family | Kept: record, step 1 |
| No eligible model: report the limitation, record nobody | Kept: record, step 1 |
| Rerun with the candidate and `response_vendor`; record only on `selection-confirmed` | Kept: record, step 2 (`response: "accept"` is now written out; the policy already required it) |
| `effective_executor`/`effective_model` identify the candidate | Kept: record, step 2 |
| Record only after the user selected a reviewer for the code review | Kept: record, Selection record |
| Exact plan line, in `## Risks`, committed before Closing Review; allowed after the first plan commit | Kept: record, Selection record |
| Plan skipped: exact bullet in the intent's `## Constraints`; copy unbulleted if a plan comes later | Kept: record, Selection record |
| The checker reads plan Risks first, then intent Constraints | Deleted: duplicate of closing-review's `external-dispatch.md`; the writer needs only the location |
| `<vendor>` is the family; accepted names; equal names; `agy` selects a Google model | Kept: record, Selection record |
| "not any model that CLI can run" | Deleted: duplicate of "selects a Google model" |
| The checker refuses other names except `none` | Kept: record, Selection record |
| Closing Review consumes the line as the selected reviewer | Deleted: duplicate of closing-review's `SKILL.md`, section 4 |
| The line is a result, not a `## Questions asked` entry; user's words stay outside it | Kept: record, Selection record |
| `none` line only on the user's explicit cancellation of a fixed reviewer | Kept: record, Per-change cancellation |
| Where the `none` line goes, plan or skipped plan | Kept as "the same place and form"; the two places are spelled out once, in record, Selection record |
| Never write `none` unilaterally or skip a fixed reviewer | Kept: record, Per-change cancellation |
| A later explicit re-selection overrides `none` | Kept: record, Per-change cancellation |

### Tests changed

None. Existing tests pass on the new wording.
