# loom-code

[Loom](https://github.com/kouko/loom-plugins/blob/main/README.md)

Skill guides open in English unless a matching translation is available.

> **Five stations carry one change from a confirmed intent to a pull request
> awaiting merge, and a deterministic checker recomputes the evidence before
> anything leaves the machine.** loom-code assumes you know basic software
> engineering, not this plugin: each change has three planned decision
> points, a few [other cases](#when-you-are-asked) also need your answer, and
> the rest is decided for you, with the reason recorded. Quality comes from
> machines checking machines — the agent that writes is never the agent that
> reviews.

**Version**: 3.146.0 · **Skills**: 5 stations + 1 router + 1 external review skill + 1 research skill + 1 quality skill + 1 coding-style skill · [CHANGELOG.md](CHANGELOG.md)
**Languages**: [English](README.md) | [日本語](README.ja.md) | [繁體中文](README.zh-TW.md)
**Repository**: [kouko/loom-plugins](https://github.com/kouko/loom-plugins)

---

## How a change flows

```mermaid
flowchart TD
    intent["① Confirm the change<br/>capture-intent"]
    design{"Design needed?"}
    spec["Describe the design<br/>write-spec<br/>② confirm visible product behaviour"]
    plan["Plan the work<br/>write-plan"]
    build["Implement and test<br/>build"]
    review["Review and verify<br/>closing-review"]
    ship["③ Open PR and accept result<br/>ship"]

    intent --> design
    design -->|"Yes"| spec
    design -->|"No"| plan
    spec --> plan
    plan --> build
    build --> review
    review -->|"Needs changes"| build
    review -->|"Checks pass"| ship
```

Skill names in this diagram use `loom-code`, except `capture-intent` and `write-spec`,
which use `loom-design`. Without `loom-design`, `write-plan` handles intent
confirmation and any needed minimal spec. Merging and maintenance are separate
from this change flow; see their descriptions below.

- **Intent** — with `loom-design` installed, `capture-intent` confirms the
  intent (①); without it, `write-plan` restates the change and asks ① itself.
- **Specification** — only a product change asks ②, at whoever writes the
  spec: `loom-design:write-spec`, or `write-plan`'s minimal spec on a
  code-only install.
- **Build and review** — `build` dispatches an implementer for every task,
  test first, and ends with an independent adversary's adversarial programs
  and the complete package suite, which must pass before review; only
  acceptance testing may start while the suite still runs.
  `closing-review` runs one closing review of that checked content; `NEEDS_REVISION` returns the
  findings to `build`, and passing evidence becomes a generated attestation
  bound to the reviewed functional content.
- **Ship** — pushes the branch, opens the PR and verifies required checks
  (③). Opening the PR never merges it: Ship merges, through the land
  command, only after you accept the result. Asking, in any words, to
  finish the change through its merge counts as that acceptance in advance, with
  no setup. So does answering "yes, and merge once it passes" when you confirm
  the requirements; the intent records it, so a new conversation does not ask
  again until you withdraw it or the requirements change. Ship runs every
  remaining step, then merges and cleans up. It repairs failed checks itself, and asks first when your meaning is unclear, an
  Acceptance line or a UI flow in the spec has not passed, or the report shows
  an effect on your existing data, something that stopped working, a harm the
  change introduces, or a question about an Acceptance line. It also asks when
  it is unclear whether a question in the report is one of these, and lists the
  report's other questions after the merge.
- **Maintain** — outside an active unmerged change, an alert, CI or regression
  failure, or incident that arrives without a user's request to fix a bug is
  attached to a matching open intent, or a new one is created, and handed to
  `write-plan`. A user asking for a bug fix starts at the entry station.

## Skills

| Skill | Role |
|---|---|
| [`write-plan`](skills/write-plan/README.md) | Turn a confirmed intent into `docs/loom/<change-id>/plan.md`: waved tasks with files, owned Acceptance lines, test cases and risk. Runs ① itself when `loom-design` is absent. |
| [`build`](skills/build/README.md) | Implement the plan test-first, dispatching one implementer per task, then run the adversary and the complete package suite, which must pass before review. |
| [`closing-review`](skills/closing-review/README.md) | Run the closing review — acceptance testing, then reviewers on content that passed Build's checks — and generate `docs/loom/<change-id>/attestation.json`. |
| [`ship`](skills/ship/README.md) | Validate the attestation, push, open the PR and verify required checks (decision point ③). Opening the PR never merges; merges through land after your acceptance, your request to finish and merge the change, or the merge consent recorded when you confirmed the requirements. |
| [`maintain`](skills/maintain/README.md) | Reproduce an incident outside an active unmerged change, attach it to a matching open intent or create one, and hand it to `write-plan`. |
| [`using-loom-code`](skills/using-loom-code/README.md) | Optional router that picks the station for a general Loom request; every station stays directly callable. |
| [`external-review`](skills/external-review/README.md) | Run one review through a chosen outside tool with an explicit model and effort; the calling review skill keeps its criteria and verdict checks. |
| [`engineering-research`](skills/engineering-research/README.md) | Resolve consequential evidence gaps during Loom tasks or standalone engineering discussions, retain question-scoped research records, and offer post-merge preservation with per-instance Vault authorization. |
| [`engineering-quality`](skills/engineering-quality/README.md) | Share engineering standards between implementation and independent review; assess existing code and tests without editing or issuing a closing-review verdict. |
| [`coding-style`](skills/coding-style/README.md) | Cross-language comment and interface documentation standards, including temporary code. dbt model rules are included; plain SQL outside dbt is not covered yet. |

## Agents

The stations dispatch these agents; none reviews its own work.

| Agent | Dispatched by | Role |
|---|---|---|
| [`implementer`](agents/implementer.md) | `build` | One task: failing test first, one commit, a status report — never a verdict. |
| [`reviewer`](agents/reviewer.md) | `closing-review` | Fresh-context verdict (`PASS` / `PASS_WITH_NOTES` / `NEEDS_REVISION`) with anchored findings; never edits what it reviews. |
| [`acceptance-tester`](agents/acceptance-tester.md) | `closing-review` | Runs the change in a clean environment against every Acceptance line and writes `docs/loom/<change-id>/acceptance-test-report.md`. |
| [`adversary`](agents/adversary.md) | `build` | Tries to make the change fail — mutation or fuzz tooling, or executable abuse and boundary cases — keeps a test case for each behaviour defect it finds, and only summarises the attempts that broke nothing. |

The checker computes the reviewer count from the whole branch delta; closing
review uses its checked `reviewer-count` observation — one for a narrow,
low-risk change, two otherwise or when it cannot tell. Acceptance testing runs
on every change unless you ask to skip it or the checker finds the change narrow
enough to be exempt; the agent never decides that itself.

## When you are asked

A change has three planned decision points:

1. **Is this what you want?** — your intent, restated in plain words before
   any code exists.
2. **You type X and you see Y — right?** — the visible behaviour, asked only
   for a product change, never for an engineering one.
3. **Did it do it?** — you accept the result, reading the acceptance test report
   written by an agent that never touched the change when one was required.

Outside them, you are asked only when:

- a choice that changes the result you want, visible behaviour or a confirmed
  requirement is still open, or new facts would replace such a choice, even one
  you confirmed earlier;
- an action needs authorization you have not given, including to weaken a
  safeguard; or
- the current station's procedure says to ask.

Questions describe consequences, never code. Everything else is decided for
you, with the reason recorded.

For a hard-to-reverse choice (deleting data, a public interface, a one-way
migration), disclose its material consequences at ① for an engineering change
or ② for a product change (① when no spec is written). Ask a question there
only when the user's outcome preference remains unresolved or explicit
authorization is missing. Changing or sending existing data still requires
explicit consent; no extra planned stop is added.

## The contract package

`contract/manifest.yaml` declares the stations, tools, actions and the
charter and fields of every artifact — intent, spec, plan, attestation,
acceptance test report and `KICKOFF-DEFAULTS.md` — plus the standing documents.
`contract/templates/` holds the blank of each. Only loom-code writes it.
`loom-design` keeps byte-identical copies of the templates it fills (a
repository test keeps them equal) and declares `requires-contract`; neither
sibling reads this package at runtime.

## The checker

`plan <path> --json` and `intake <station> <change-id> --json` opt into a
version-1 preparation result on stdout. The final selector preserves the
existing checks and exit codes. Results distinguish passed checks, blockers and
usage/internal errors, retain ordered diagnostics and notices, and do not
claim whole-workflow completion. Use either command's exact `--help` for the
result fields and startup/process limitations.

Five checker commands support JSON: `plan`, `intake`, `contract`,
`reviewer-count`, and `delivery`. The first four select JSON only with a final
`--json`; duplicate selectors are usage errors. Exact command `--help`/`-h`
remains text. Mixed help and final JSON is a usage error for the two read-only
modes; plan/intake validate mixed forms as ordinary inputs. Delivery retains its
distinct `{state, reason, next, evidence, complete}` fields and adds
`suggested_next` equal to `next`; no common envelope or schema version is added.
Ordinary text preserves its state/next lines and adds the same advice on stderr.
Delivery may retain Help/error stderr: a failure before any result (including an
argument error such as an invalid `--goal`) prints no JSON even with `--json`,
writes diagnostics, Help hints and the suggested next step to stderr, and exits 2.
The preparation modes' empty-stderr contract does not apply to it.

The two read-only modes add `data` to the preparation envelope:

| Command | Typed data on a completed observation |
|---|---|
| `contract --require <major.minor> --json` | `contract_version` and `required_version` strings, `compatible` boolean; last `--require` wins. The supplied requirement string is preserved, and the manifest version is stripped of surrounding whitespace. |
| `reviewer-count <change-id> --json` | Unchanged `change_id` string and integer `reviewer_floor` (currently 1 or 2); requires a clean repository and one nonblank operand. |

Each emits exactly one stdout object plus newline and empty checker stderr:
`schema_version: 1`, `command`, `status`, ordered `diagnostics` objects
(`rule_id`, `message`), ordered string `notices`, and `error`.
`contract` and `reviewer-count` also carry `data`; `plan` and `intake` output has no `data` field.
All four version-1 modes also emit advisory `suggested_next`: a nonblank English
string for blocked/error, null for passed. Text refusals/errors append
`Suggested next step:` on stderr; original diagnostics and Help hints remain.
Passed means exit 0, empty diagnostics and null error; blocked means exit 1,
rule diagnostics and null error; error means exit 2, empty diagnostics and
`error: {kind: usage|internal, message}`. Every error data value is null.
Reviewer-count has no blocker result; missing/dirty repositories are usage
errors. Empty arrays remain `[]`. Use fields and types rather than key order
or human message prose.

Closing review reads the reviewer count through a checked consumer rather than
parsing success prose or duplicating validators. The consumer also accepts
`contract` for a manual compatibility check; no station runs it. Replace
`<loom-code>` with the installed plugin directory; run the reviewer call inside
the selected clean repository after committing functional work.

```sh
"<loom-code>/scripts/loom-python" --repair --script checked_readonly.py contract --require 2.1
"<loom-code>/scripts/loom-python" --ready --script checked_readonly.py reviewer-count <change-id>
"<loom-code>/scripts/loom-python" --ready --script checked_readonly.py --help
```

The consumer adds `--json`, validates version/command, required types, unchanged
request identity and exit/status agreement, and preserves compatible extra
fields. Only an accepted passed positive integer `data.reviewer_floor` determines
reviewer dispatch. An incompatible `2.99` is a blocked observation; malformed
`bad` is a valid usage error. Invalid output has empty stdout, a
`checked-readonly:` diagnostic and exit 2. Neither errors nor invalid results
permit continuation, reviewer defaults, text fallback or automatic retries.
After accepting the core observation, present applicable `suggested_next` only
when it is a nonblank string; ignore missing, null, blank or non-string advice
and retain the original diagnostic. Accepted raw JSON may contain unusable
advice: core validation does not make arbitrary advice trustworthy or executable.
Advice grants no authorization and triggers no automatic action. For contract
refusals, follow the diagnostic's indicated plugin; either loom-code or the
consuming plugin can be outdated. Consumer faults add locally generated advice
on stderr while retaining their original diagnostic and exit distinction.

This helper executes the checker once with a configured 30-second subprocess
timeout and preserves startup exit 86. It neither writes artifacts, installs
runtime nor changes policy, authority or host trust; the outer launcher's
`--repair` can prepare caches, while `--ready` reuses them. Structural checking
does not prove computational truth or whole-workflow completion. Existing
result classifications, required fields and remote-operation reconciliation
remain. All checker commands now define advisory behavior, with five
direct JSON modes and one checked station consumer. Ordinary text uses
`Suggested next step:` on stderr; GitHub rules' normal report retains stdout.
Advice-only OSError/UnicodeError does not alter the result or repeat an action.
Unknown or unsynced exit-zero results stay unknown or unsynced; successful
checks need no filler. Hook payloads/native-hook bytes, setup, CI annotations,
progress and mandatory cleanup cwd handoffs preserve their protocols. No
additional JSON modes, checked consumers or automatic actions are introduced. No gain in
resolution rate, time, tokens or cost has been measured.

`scripts/loom_checker.py` is the deterministic layer: every rule recomputes
from the repository instead of trusting a claim, and `--list-rules` is the
source of truth for the rule list. It exits 0 on pass, 1 on a blocked rule
and 2 on a usage or internal error, so a checker that cannot decide never
says "fine". Stations call it at intake, for `reviewer-count` and for
`finalize-review`, which runs the package tests and adversarial programs again
on committed content and generates the content-bound attestation. The installed `PreToolUse` hook
runs it again before `git push` and `gh pr create`: it recomputes the content
digest and validates that evidence without replaying tests or probes.
The same shared host hook blocks direct commits, merges and pushes on `main`
or `master`, and pushes targeting those branches. It follows recognized `cd`,
`git -C`, branch switches and compound commands. The bounded merge exception
allows `git merge --ff-only origin/main` on `main` (likewise `master`, or another
configured remote), with optional `--no-edit` / `--no-autostash` and one unambiguous short or full
remote-tracking ref. Fetch mappings must be the standard `heads/*` to remote
mapping or the exact corresponding trunk mapping; custom mappings, feature
sources, tags, revision expressions, extra sources and other merge options are
refused. Unknown Git global context overrides also refuse the exception.
Nonempty `branch.<trunk>.mergeoptions` are refused rather than reinterpreted.
With `merge.autostash` enabled and tracked or staged changes present, include
`--no-autostash`; clean or untracked-only work needs no extra flag.
For synchronization only, leading environment assignments and redirections
invalidate the exception. Only recognized `cd` may precede synchronization.
Run fetch and merge in separate tool calls so validation sees fetched refs,
including newly followed tags. Other earlier commands also require a separate
call; the hook does not emulate their effects. If a fetched tag shadows the
short source, use the unambiguous full ref such as `refs/remotes/origin/main`.
The hook permits the command; Git rejects divergence or obstructing local work
without discarding it. Feature-branch work and the repository-local
`loom.protectMain=false` opt-out retain their behavior. Shell wrappers, scripts
and aliases remain outside the parser. This changes no `land` cleanup policy.

Existing Swift verification can also use completed `.xcresult` bundles from
Xcode app or xcodebuild through the same schema-0.4.0 reader. Native target/test
identity supports duplicate names and parameterized tests; a current reviewer
must inspect committed build/run provenance and bind it to the tested source.
Retained snapshots survive bundle deletion; hashes alone do not prove provenance.
Failed, skipped, zero, incomplete or unsupported selected results are refused.
Standalone text confirmation remains available. CLI result ingestion is covered;
actual CLI test initiation remains unavailable in the measured environment.
See [review finalization](skills/closing-review/SKILL.md#5-finalize).

Stations use `scripts/loom-python --repair` to prepare their own checker Python
and dependencies in a user cache, then rerun the original check. This does not
change the project's test environment. Simple standard-library hooks use a
viable host Python, falling back to a ready cached runtime if one is unavailable.
Checker-backed push hooks use `--ready`: they reuse an existing runtime
without installing anything and report how to repair it when the runtime is
unavailable.

## Composing with loom-design and loom-workflow

The three plugins are independently installable: loom-code needs neither
`loom-design` nor `loom-workflow`, and when a station reaches an optional
handoff whose sibling is absent it reports that handoff as N/A with the reason
and continues where its own contract allows.

- **loom-design** adds `capture-intent` and `write-spec` upstream of
  `write-plan`; without it, `write-plan` confirms the intent and writes a
  minimal spec itself.
- **loom-workflow** adds tools around the stations, such as
  `loom-workflow:git-memory`, which `ship` uses to classify memory for the PR
  body.

They compose only through plugin-qualified skill names such as
`loom-design:write-spec` and the project's own
`docs/loom/` artifacts — never through another plugin's private `hooks/`,
`skills/` or `scripts/` paths.

## Install

This repository is a plugin marketplace named `loom`.

### Claude Code

```bash
claude plugin marketplace add https://github.com/kouko/loom-plugins.git
claude plugin install loom-code@loom
```

`loom-design` and `loom-workflow` install the same way.

### Codex

```bash
codex plugin marketplace add https://github.com/kouko/loom-plugins.git
codex plugin add loom-code@loom
codex plugin list
```

The installed `PreToolUse` hook owns push interception; adopting
repositories carry no checker copy, copied contract, or trust ledger.

To update safely:

```bash
codex plugin marketplace upgrade loom
codex plugin add loom-code@loom
codex plugin list
```

`plugin add` replaces the installed version cache and can remove the versioned
hook path held by an active task. After it succeeds, restart Codex immediately
before running another tool or command. Do not remove the plugin first; that
only creates the same broken-path window earlier.

After updating, start Codex interactively once and approve the changed loom-code
hooks when Codex asks. Until they are approved, Codex may skip the hook, so the
agent hook may not stop commits, merges or pushes to main (native git hooks and
GitHub rules still apply). `codex exec` may not show that approval prompt.

### Antigravity CLI

Antigravity CLI (`agy`) installs a plugin from a local directory. Clone the
repository and install `loom-code` before its siblings. Before installing, check
`agy plugin list` for a `loom-code` imported from Claude Code: installing
replaces that imported copy, and a later `agy plugin uninstall` removes it.

```bash
git clone https://github.com/kouko/loom-plugins.git
cd loom-plugins
agy plugin validate ./loom-code
agy plugin install ./loom-code
agy plugin list
```

To use loom, start `agy` from your project with the project added as a
workspace by absolute path: `agy --add-dir "$PWD"` (interactive) or
`agy --add-dir "$PWD" -p "..."` (print mode); agy 1.2.2 does not honour a
relative path such as `.`. Without `--add-dir`, print mode (`agy -p`)
attaches no workspace, so loom's kickoff defaults are not loaded and the
agent may act outside the project; pass it in interactive mode too.

To update, run `git pull` in the clone and install again; the install replaces
the installed copy. `agy plugin uninstall loom-code` removes it. The hooks (the
push reminder, the session context and the language reminder) run only in
the `agy` CLI, not in the Antigravity desktop app or IDE. On `agy` the loom roles (implementer,
reviewer, adversary, acceptance-tester) run as agy `self` subagents that follow
loom's agent contracts, on Gemini models. The review station is
`closing-review` on every host; the old `review` name was removed and has no
alias.

### OpenCode

OpenCode v2 (verified on 2.0.18; plugins installed from the CLI also load in the TUI) installs plugins from GitHub.

```sh
opencode plugin add 'github:kouko/loom-plugins#main::path:loom-code'
opencode plugin list
```

Then restart OpenCode (`opencode service restart`): until it restarts, `opencode plugin list` may show only some of the plugins.

The OpenCode TUI (2.0.18–2.0.20) has no plugin-install option; instead of `plugin add` you can add the same spec to the `plugins` list in `opencode.json`, the file `plugin add` writes in OpenCode's config folder `~/.config/opencode/`. To update, re-running `plugin add` or `plugin update` does nothing (OpenCode 2.0.18 answers `already configured` / `No plugin updates available`, and a branch spec reuses its cached copy). Remove the plugin, then add it again pinned to a commit, and restart OpenCode: `opencode plugin remove 'github:kouko/loom-plugins#main::path:<plugin>'` (the exact spec you added; the bare name answers `not configured`), then `opencode plugin add 'github:kouko/loom-plugins#<commit>::path:<plugin>'`.

Skills are offered as `loom-code:<skill>`. loom's roles run as OpenCode subagents `loom-code:<role>` through the `subagent` tool, on the session's model. Start loom with the command `/loom-code:using-loom-code`, which stays a skill too.

On OpenCode, the session context, the push reminder and the language reminder run through the plugin's v2 hooks.

Limits on OpenCode:

- A plugin can take up to about 40 seconds to appear in `opencode plugin list` right after the background service starts.
- loom-code's subagents can stop on an `external_directory` permission prompt when they read loom's installed files from the plugin cache, even under `opencode run --auto`, which does not cover subagent sessions. Approve reads of the loom plugin directory.
- `opencode run` without `--auto` stops at the first permission prompt or model question, so drive long loom runs from the TUI.
- OpenCode does not ask before shell commands outside the project, so a model can change the machine (observed: a system-wide `pip install --break-system-packages`); review its commands or tighten OpenCode's permission settings.
- The OpenCode desktop app and IDE integrations are not covered.
- Node is not needed to use the plugins.

## Licence

MIT. loom-code was developed in `monkey-skills` and now lives in
[kouko/loom-plugins](https://github.com/kouko/loom-plugins).
