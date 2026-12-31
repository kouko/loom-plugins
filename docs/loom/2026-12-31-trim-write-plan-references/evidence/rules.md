# Where each rule went

Old text: `git show c925e3bd:<path>`. File names are relative to
`loom-code/skills/write-plan/references/`.

## Totals

Words by `wc -w`; before is c925e3bd, after is the release commit.

| File | Before | After | Change |
|---|---|---|---|
| `second-vendor.md` | 485 | 431 | -54 |
| `second-vendor-ask.md` | 399 | 286 | -113 |
| `second-vendor-fixed.md` | 134 | 99 | -35 |
| `second-vendor-record.md` | 386 | 302 | -84 |
| `second-vendor-suggest.md` | 252 | 226 | -26 |
| `dispatch-profile.md` | 497 | 405 | -92 |
| `dispatch-failure.md` | 419 | 325 | -94 |
| `antigravity-tools.md` | 622 | 288 | -334 |
| `opencode-tools.md` | 337 | 151 | -186 |
| `station-summary.md` | 317 | 134 | -183 |
| Total | 3,848 | 2,647 | -1,201 (31%) |

The target is at most 2,648.

Checker rules: `python3 loom-code/scripts/loom_checker.py --list-rules` prints
31 lines both at c925e3bd and after this change, and `diff` of the two outputs
is empty.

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
| Rerun with the candidate and `response_vendor`; record only on `selection-confirmed` | Kept: record, step 2 says a reviewer is selected only on `selection-confirmed`; Selection record says to record only a selected reviewer (`response: "accept"` is now written out; the policy already required it) |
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

## Dispatch guides

Short names: profile = `dispatch-profile.md`, failure = `dispatch-failure.md`.
The copies in build and closing-review are byte-identical to these two.
JSON examples and commands are unchanged.

### Old `dispatch-profile.md`

| Old rule | Now |
|---|---|
| Routing comes from this contract alone; a static pin in an agent contract is invalid | Kept: profile, opening |
| "normative, host-neutral" | Deleted: no rule; "this contract alone" and the per-host commands say both |
| You observe and judge the inputs; the resolver computes the route | Kept: profile, opening |
| Do not ask the user to choose a model or effort | Kept: profile, opening |
| Set a `task_evidence` field true only on checkable evidence | Kept: profile, Judge the task (gate marker unchanged) |
| Repair missing evidence before execution when you can; omit only fields still unsupported | Kept: profile, Judge the task |
| Role names and round labels are not routing evidence | Kept: joined to the evidence sentence |
| Any one of five fields makes a task `complex` | Kept: profile, Judge the task |
| `changed_consumed_interface`: an interface another module consumes changes | Kept: "changed" is in the name, "another module" in the meaning |
| `multiple_plausible_causes`: two or more remain after initial diagnosis | Kept: "multiple" already says two or more |
| `trust_boundary`: security or privacy | Kept |
| `irreversible_decision`: architecture or data | Kept |
| `inconsistent_evidence`: pieces of evidence contradict each other | Name kept; meaning deleted: it repeated the name |
| Otherwise all three fields together make it `mechanical` | Kept: profile, Judge the task |
| `exact_transformation`: the change is an exact transformation | Name kept; meaning deleted: it repeated the name |
| `bounded_targets`: the places to change are a known, closed set | Kept: "targets" already says the places to change |
| `mechanical_oracle`: a mechanical check decides correctness | Kept word for word |
| `main_profile`: observed tier (three values) and effort; `null` when unobservable; never guess | Kept: profile, Fill in the event |
| `capabilities`: combinations the adapter verified immediately before this dispatch, not the example | Kept: profile, Fill in the event |
| Leave out unknown combinations | Kept as "only ... verified" |
| Add a host-native effort only when verified for that model | Kept as "only model-effort combinations, host-native efforts included, that the host adapter verified" |
| `inheritance_guaranteed`: true only when the host currently guarantees it | Kept word for word |
| `completed_redispatches`: executions after the first, packet repairs included; no reset | Kept: profile, Fill in the event |
| The limit is two; only `after-execution` enforces it; at 2 never dispatch again | Kept: "At 2, never dispatch" states the limit once |
| Before every host-native dispatch, exactly one JSON object on standard input | Kept: profile, Run the resolver |
| Command on Claude Code and on the other hosts | Kept; the second label is now "Any other host", which also covers OpenCode |
| `<loom-code>` is `${CLAUDE_PLUGIN_ROOT}` on Claude Code | Deleted: duplicate of the Claude Code command |
| `<loom-code>` elsewhere is two levels above the invoking station's SKILL.md | Kept: moved before the command that uses it |
| Unknown top-level or `task_evidence` field, or other malformed input: non-zero exit, no decision | Kept: profile, Run the resolver |
| Keep each returned record in active task context only | Kept: profile, Run the resolver |
| Spawn only when `outcome` is `dispatch` | Kept: profile, Apply the result |
| Both `overrides` fields, or neither when `null`; never a partial pair | Kept: profile, Apply the result |
| Host cannot apply both: omit both; record `inherited` or `host-default/unverified` | Kept: profile, Apply the result |
| Which outcomes require reading the failure guide before redispatching or ending | Kept: profile, last paragraph ("read and follow" is now "follow") |

### Old `dispatch-failure.md`

| Old rule | Now |
|---|---|
| Events use the profile's resolver command, field meanings and result rules | Kept: failure, opening |
| Rejection before execution: send the event, apply its override-free replacement in the same attempt | Kept word for word: failure, Host rejection |
| Second rejection: resend with `rejection_retried` true | Kept word for word: failure, Host rejection |
| A rejection is not a capability-quality failure and does not raise the count | Kept word for word: failure, Host rejection |
| Feed back every completed unsuccessful or non-conforming attempt, also one accepted first and later found wrong | Kept: failure, After execution |
| "before redispatching or ending the task" | Deleted there: duplicate of profile, last paragraph, which sends the reader here |
| `completed`, `success`, `conforming` | Kept: failure, After execution |
| `profile`: `effective_profile`, never `requested_profile`; complete pair or exact label | Kept: failure, After execution |
| A host-native effort must also appear in this event's `capabilities` | Kept: failure, After execution |
| Pass `next_redispatch` as `completed_redispatches` only after that redispatch completes | Kept: moved to the end of failure, because it applies after the event is filled in and sent |
| An unsuccessful or non-conforming attempt needs the observed `failure_kind` | Kept word for word: failure, After execution |
| `capability-quality`, `reasoning-depth` | Kept word for word |
| `malformed-response`: completed output is non-conforming; send `conforming: false` | Kept: "completed" is the section's condition |
| `missing-input`: the packet lacked something the task needed | Kept: failure, After execution |
| `host-unavailable`, `timeout`, `transient-executor` | Names kept; meanings deleted: each repeated the name |
| Only two failure kinds at two profiles take a `failure_trigger` | Kept: failure, After execution |
| Send a trigger only when retained evidence shows it; five things are not such evidence | Kept: same paragraph, all five |
| "The resolver trusts it" | Deleted: reason for the rule above, not a rule |
| Triggers after a completed attempt at `frontier/medium` | Kept: list "At `frontier/medium`"; "completed" is the section's condition |
| `blocker-survived-substantive-fix`: the same blocker | Kept; the rest repeated the name |
| `mutually-exclusive-conclusions`: identical evidence | Kept; the rest repeated the name |
| `high-risk-decision-unsettled`: medium failed to settle a high-risk decision | Name kept; meaning deleted: name plus list heading say it |
| `round-3-redesign-adjudication`: a technical design re-look requires adjudication | Kept |
| `unresolved-multi-step-security-chain` | Name kept; meaning deleted: it repeated the name |
| Triggers after a completed attempt at `frontier/high` | Kept: list "At `frontier/high`" |
| `same-high-risk-blocker-with-artifact`: a checkable artifact shows it | Kept |
| `mutually-exclusive-frontier-high-conclusions`: independent conclusions, identical evidence | Kept |

### Tests changed

`test_documented_values_equal_the_values_the_resolver_accepts` in
`loom-code/tests/test_dispatch_profile_contract.py`: its list pattern required a
meaning after every value; the meaning is now optional, because seven values
explain themselves. It still compares every listed value with the resolver's
constants; removing or renaming any one of the 22 values makes it fail.

## Host tool guides and station summary

Short names: agy = `antigravity-tools.md`, opencode = `opencode-tools.md`,
summary = `station-summary.md`. The copies of agy and opencode in build and
closing-review, and of summary in loom-design's capture-intent and write-spec,
are byte-identical to these. In agy and opencode, "Plugin root" moved to the
front because the dispatch text uses `<loom-code>`.

### Old `antigravity-tools.md`

| Old rule | Now |
|---|---|
| Advisory reference; it maps the station text's names to agy's | Kept: agy, opening and Tool map |
| For which stations; "changes nothing on Claude Code or Codex CLI" | Kept as "for agy only"; the station list is deleted: each of the three stations links the guide |
| Facts observed on agy 1.2.2 | Kept: agy, opening |
| Anything unverified on 1.2.2: follow the station's fail-closed or fallback rule, do not assume | Kept: agy, one list right after the version |
| Unverified: argument names of `ask_question`, `grep_search`, `find_by_name`, `list_dir`; read the live tool schema | Kept: agy, Unverified list |
| Unverified: meaning of each `Workspace` value | Kept: agy, Unverified list |
| Unverified: whether several items in one `Subagents` array run concurrently | Kept: agy, Unverified list |
| Unverified: effort inheritance | Kept: agy, Unverified list |
| Tool map, eight rows with every tool and argument name | Kept: agy, Tool map |
| "Concept" column | Deleted: the Claude Code tool name says the same |
| `subagent_type: "loom-code:<role>"` in the `Agent` row | Deleted: the station text already writes the `loom-code:<role>` name; the value to pass on agy is in Dispatch |
| "as described under Dispatching loom roles" | Deleted: pointer to a later section |
| On Codex CLI the question tool is `request_user_input` | Deleted: not about agy; `second-vendor-ask.md` names it where Codex asks |
| Four agent contracts, each in `<loom-code>/agents/<role>.md` | Kept: agy, Dispatch, `Role` and `Prompt` |
| agy's plugin agents of the same names have no tools; never use one as a `TypeName` | Kept: agy, Dispatch |
| Why they have no tools (Markdown default, none declared) | Deleted: reason for the row above, not a rule |
| Dispatch every role to the built-in `self`; it does not see the parent conversation and has working tools | Kept: agy, Dispatch |
| "including `view_file`, `write_to_file` and `run_command`" | Deleted: examples of "working tools"; the Tool map names them |
| Role table, four rows | Merged into the `TypeName`, `Role` and `Prompt` items: only the role name differed |
| `Subagents` array; `TypeName`, `Role`, `Prompt` required, `Model`, `Workspace` optional, with their values | Kept: agy, Dispatch |
| `Prompt`: first an instruction to read and follow the contract by absolute path, then the station's dispatch packet as its input section defines | Kept: agy, Dispatch |
| Packet contents "resource paths, task, acceptance criteria" | Deleted: duplicate of the contract's input section the sentence names |
| One `self` invocation per reviewer identity, implementer task, adversary and acceptance tester | Kept: agy, last paragraph |
| "Every station requirement for fresh-context or distinct reviewers still applies", "with a complete prompt" | Deleted: duplicates of the row above, of "does not see the parent conversation" and of the `Prompt` item |
| Runs as a background task; wait for its reply | Kept: agy, last paragraph |
| Never reuse one reply as another reviewer's verdict | Kept: agy, last paragraph |
| No effort parameter; omit both overrides, `Model` unset or `inherit`, record `host-default/unverified`, never `Model` alone | Kept: moved to the `Model` item, where it is applied |
| No variable substitution; what `<loom-code>` is; installed path | Kept: agy, Plugin root |

### Old `opencode-tools.md`

| Old rule | Now |
|---|---|
| Advisory reference for OpenCode v2; other hosts unchanged | Kept as "for OpenCode v2 only"; the station list is deleted, as in agy |
| Observed on 2.0.18; for anything not listed read the live schema, do not assume | Kept: opencode, opening |
| Tool map with every tool and argument name | Kept: opencode, Tool map; resume joined to `Agent`, `Write` joined to `Edit` |
| "Concept" column and "as described under" | Deleted: same reasons as in agy |
| Pass the plugin-qualified id as `agent`; no separate agent-type argument | Kept: opencode, Dispatch |
| Four role ids | Kept: opencode, Dispatch, one sentence instead of a table |
| One registered agent per `<loom-code>/agents/<role>.md` | Deleted: OpenCode loads the contract from the id; no step opens the file |
| Give each dispatch the station's normal packet and its contents | Deleted: duplicate of the station's own dispatch step and the contract's input section; nothing differs on OpenCode |
| Station rules for fresh-context or distinct reviewers still apply | Deleted: duplicate of the next row |
| One `subagent` call per reviewer identity; never reuse a reply as another verdict | Kept: opencode, Dispatch |
| Resume only for the same role and task | Kept: opencode, Dispatch |
| No effort parameter; omit both overrides, record `host-default/unverified`, never a model alone | Kept: opencode, Dispatch |
| No `CLAUDE_PLUGIN_ROOT` substitution; base directory line; what `<loom-code>` is | Kept: opencode, Plugin root |

### Old `station-summary.md`

Station, artifact and "who decides" stay. "intent —", "spec —" and similar
labels are deleted: the file name says them. "Reviewer count comes from the
installed Review policy" stays, shorter. "`PRINCIPLES.md` and `DESIGN.md` at the
repo root are side outputs of the tools it calls" stays, shorter.

The checker and checkpoint columns are deleted: no step looks a rule or a
checkpoint up there. Rule ids live in `--list-rules`. The other facts live here:

| Station | Deleted fact | Where it lives |
|---|---|---|
| capture-intent | four `intent.*` ids; no checkpoint | `--list-rules`; two of them also in its `SKILL.md`, Step 2 |
| write-spec | refuses an unconfirmed intent and a product without ratified principles | its `SKILL.md`, Step 1; ids in `--list-rules` |
| write-spec | `required`: one independent `spec+adversarial` reviewer, no acceptance testing; `not-required`: none | its `SKILL.md`, Step 4, items 2 and 3 |
| write-plan | four `intake.*` ids | `--list-rules`; `intake.test-case-pair` also in its `SKILL.md`, Step 5, `intake.spec-ready` in `self-written-spec.md` |
| write-plan | a fresh `plan`-lens reviewer looks for a simpler shape before Build | `plan-simplicity.md` |
| write-plan | invokes the required spec review only when it wrote the spec | `self-written-spec.md` |
| build | task and integration tests | its `SKILL.md`, §2 and §3 |
| build | independent adversary's committed programs and the complete package suite pass before hand-off | its `SKILL.md`, §3, and `integration.md` |
| build | no formal review during Build; one closing review after completed work | its `SKILL.md`, §4; write-plan's `SKILL.md`, Step 5 ("waves do not schedule formal review") |
| closing-review | reviewers see only content that passed Build's checks | its `SKILL.md`, §2 |
| closing-review | `finalize-review` reuses Build's suite run if content is unchanged and reruns the programs | `finalization.md` |
| closing-review | at branch end, again only after functional content changes | its `SKILL.md`, description and §1 |
| ship | `push.contextual-body`, `publish.preconditions` | `--list-rules` |
| ship | the verification status is disclosed, not a refusal | `open.md` |
| ship | no functional replay | its `SKILL.md`, opening |
| ship | checks run before push; publication-only fixes reuse matching evidence | `open.md`; closing-review's `SKILL.md`, §1 |
| maintain | four `intent.*` ids on a new intent, before hand-off to write-plan | `--list-rules`; write-plan's `SKILL.md`, Step 3 and the intake check |

The session-start hook described the removed columns; it now says "what each
station produces and who decides".

### Tests changed

- `loom-code/tests/test_agy_tool_mapping.py`, `_role_dispatch_ok`: it needed one
  table row per role. It now checks, for every role, that the `TypeName` item
  passes `self`, the `Role` item names the role and the `Prompt` item says to
  read `<loom-code>/agents/<role>.md`. The examples it accepts and rejects moved
  to the new shape; three rejected examples replace one.
- `test_checker_rules_named_exist` in
  `loom-design/tests/spec/test_write_spec_contract.py`: it required
  `intake.confirmed` and `standing.product-principles-reject` to be named, and
  only the deleted checker column named them. That line is removed; any rule id
  write-spec names must still exist in the checker. Write-spec now names no rule
  id, so the test guards only ids added later.
- `test_station_summary_rows_name_builds_mechanical_checks` in
  `loom-code/tests/test_simplified_station_text.py`: the checker column it named
  is gone. It is now
  `test_station_summary_has_one_build_and_one_review_row_in_stations_only`, and
  still requires exactly one build row and one closing-review row in each of the
  three stations and none in the three design tools. Four forbidden phrases about
  when checks run or who dispatches them are removed: only the deleted columns
  held such text.
