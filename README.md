# Loom

Loom carries one change from a rough idea to a merged pull request, with
machines verifying machines along the way. Agents write the intent, spec,
plan and code; fresh-context agents that did not write them review it, put it
through independent acceptance testing and attack the result; a
deterministic checker recomputes the evidence before any PR is opened.
You are asked only three times: to confirm what the change is, to confirm
visible product behaviour when there is any, and to accept the result, through the acceptance test report when one is required.

Loom ships as three independently installable plugins for Claude Code,
Codex, Antigravity CLI and OpenCode; the same marketplace also publishes one
Claude Code-only mod, `file-preview`:

| Plugin | Version | Skills | Role in the flow |
| --- | --- | --- | --- |
| [`loom-design`](loom-design/README.md) | 2.32.0 | 8 | Front of the flow: intent, specification, product principles, visual design, architecture; optional design research and prototyping. |
| [`loom-code`](loom-code/README.md) | 3.109.0 | 10 | Engineering stations: plan, build, closing-review, ship, maintain; optional engineering research, quality assessment and coding style. |
| [`loom-workflow`](loom-workflow/README.md) | 5.38.1 | 17 | Tools around the stations: on-demand skill discovery, memory, critique, whats-next advice, recap, handoff, one-session project retro, cross-session skill distillation, clear prose and useful visuals, second opinions ([`independent-advisor`](loom-workflow/skills/independent-advisor/README.md)), editable diagrams for standalone or Loom discussions. |
| [`file-preview`](claude-only/file-preview/README.md) | 0.2.2 | — | Not part of the flow: a Claude Code-only mod: click a file path in a reply or tool row to preview it in a side pane. |

Each plugin keeps its own manifest, version, tests and changelog. Plugin
links open its README; skill links below open the detailed usage guide.
Each skill guide links back to its plugin and this project overview.

## The Loom flow

This diagram shows one change only. Exploration and on-demand tools are listed
separately below. Skill names are qualified by their plugin in the skill tables.
Merging the PR is a separate action after `ship`, with your explicit authorization.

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

- **① Intent** — `capture-intent` restates the change in your words, with
  testable acceptance lines, and waits for your yes. Without `loom-design`
  installed, `loom-code:write-plan` captures the intent itself.
- **② Specification** — `write-spec` runs only for changes that need design;
  for product changes you confirm the visible behaviour before planning.
- **Build and review** — `build` implements each planned task test-first and
  ends with an independent adversary's adversarial programs and the complete
  package suite, which must pass before hand-off.
  `closing-review` then dispatches the checker-computed number of fresh-context
  reviewers (two unless the change is narrow and low-risk) and an acceptance
  tester when an acceptance line cannot be checked mechanically or a request to
  finish the change through its merge still needs the report. Passing
  evidence becomes an attestation bound to the reviewed content.
- **③ Acceptance** — `ship` pushes the branch, opens the PR and verifies
  checks; you accept the change, through the acceptance test report when one was
  required. Opening the PR never merges it. Asking, in any words, to
  finish the change through its merge counts as that acceptance in advance:
  `ship` then runs the remaining steps, merges and cleans up in one request.
- **Maintain** — `maintain` attaches an incident to a matching open intent, or
  creates one, and hands it to `write-plan`.

### Where loom-workflow plugs in

`loom-workflow` tools are not stations; they attach to the flow at specific
points or run on demand.

| Tool | When it is used in the flow | What it does |
| --- | --- | --- |
| [`roadmap`](loom-workflow/skills/roadmap/README.md) | On demand for staged project work | Owns optional ordinary project planning and its evidence-backed current summary. |
| [`git-memory`](loom-workflow/skills/git-memory/README.md) | Before every commit at any station (intent, plan, build, attestation); at [`ship`](loom-code/skills/ship/README.md) when the PR is created; and before [`ship`](loom-code/skills/ship/README.md) merges the PR through land, after your acceptance or your request to finish and merge the change | Classifies decision, learning and gotcha memory for commits and the PR body. |
| [`loom-memory`](loom-workflow/skills/loom-memory/README.md) | Before the branch closes, when a lesson is worth keeping (on request or by agent judgment; no station calls it) | Records a durable lesson the branch taught in the repository memory store. |
| [`independent-advisor`](loom-workflow/skills/independent-advisor/README.md), [`handoff`](loom-workflow/skills/handoff/README.md), [`recap-state`](loom-workflow/skills/recap-state/README.md) | On demand, not tied to a station | Second opinions, cross-session handoff and in-session recaps. |
| [`project-retro`](loom-workflow/skills/project-retro/README.md), [`skill-retro`](loom-workflow/skills/skill-retro/README.md) | On demand, not tied to a station | [`project-retro`](loom-workflow/skills/project-retro/README.md) reviews one coding session for project development improvements; [`skill-retro`](loom-workflow/skills/skill-retro/README.md) mines multiple sessions for skill improvement proposals. |

[Roadmap](loom-workflow/skills/roadmap/README.md) uses an optional root ROADMAP.md
or a selected existing planning document for cross-session staged work. It keeps
current goals, completion conditions, status, next actions, unknowns and evidence
links. Planning does not replace implementation confirmation, verification or
acceptance. Existing maps remain readable history without migration or rewriting.

## loom-design

Version 2.32.0. Turns a rough idea into a confirmed intent and a risk-declared
spec, and provides product-definition tools and optional design research and prototyping. Requires `loom-code` for
planning onward; intent and spec work alone.

| Skill | Role |
| --- | --- |
| [`capture-intent`](loom-design/skills/capture-intent/README.md) | Interview, write and confirm a change intent (decision point ①). |
| [`write-spec`](loom-design/skills/write-spec/README.md) | Write a design spec from a confirmed `needs-design: yes` intent (decision point ②). |
| [`product-principles`](loom-design/skills/product-principles/README.md) | Ratify `PRINCIPLES.md`, the rules that govern product and engineering trade-offs. |
| [`design-system`](loom-design/skills/design-system/README.md) | Ratify a visual `DESIGN.md`: colour, type, layout and component tokens. |
| [`architecture-design`](loom-design/skills/architecture-design/README.md) | Design and ratify `ARCHITECTURE.md`: module boundaries, tech choices, folder layout and CI stages, each rule backed by a guard test. |
| [`design-research`](loom-design/skills/design-research/README.md) | Resolve consequential design evidence gaps, compare relevant alternatives and retain research before returning to the original task. |
| [`prototype`](loom-design/skills/prototype/README.md) | Independently assess whether interactive exploration would resolve a design choice, then build an isolated logic or UI prototype when useful, or build a throwaway concept prototype to judge whether a new idea is worth pursuing. |
| [`using-loom-design`](loom-design/skills/using-loom-design/README.md) | Optional router to the right product-definition skill. |

## loom-code

Version 3.109.0. Five stations carry one change from plan to PR with
content-bound verification, one closing review and a GitHub-enforced PR floor.
All sixteen CLI commands define optional advisory next steps; five have direct
JSON modes and two have checked station consumers. Advice changes neither
decisions nor authorization. See the
[CLI result guide](loom-code/references/cli-results.md) for command coverage and protocol exceptions.

Swift verification can consume completed Xcode app or xcodebuild `.xcresult`
bundles through one reader, with current-reviewer source/build provenance and
retained result snapshots; standalone confirmation remains available. CLI result
ingestion is covered, while actual CLI test initiation remains unavailable in
the measured environment. See [native evidence guidance](loom-code/agents/reviewer.md).

| Skill | Role |
| --- | --- |
| [`write-plan`](loom-code/skills/write-plan/README.md) | Turn a confirmed intent into a task DAG with tests and risks per task. |
| [`build`](loom-code/skills/build/README.md) | Implement the plan test-first, one task at a time, ending with the adversary and the package suite. |
| [`closing-review`](loom-code/skills/closing-review/README.md) | Run the closing review (read, acceptance testing) on Build-checked content and generate an attestation. |
| [`ship`](loom-code/skills/ship/README.md) | Push the reviewed branch, open or reuse a PR awaiting merge and verify checks (decision point ③). |
| [`maintain`](loom-code/skills/maintain/README.md) | Attach alerts, CI or regression failures or incidents that arrive without a user's bug-fix request to a matching open intent, or create one, and hand it to write-plan. |
| [`using-loom-code`](loom-code/skills/using-loom-code/README.md) | Optional router to the right station. |
| [`external-review`](loom-code/skills/external-review/README.md) | Execute one authorized outside review with an explicit model and effort; the caller keeps its review criteria. |
| [`engineering-research`](loom-code/skills/engineering-research/README.md) | Resolve consequential evidence gaps and retain question-scoped research records; offer authorized long-term preservation after merge. |
| [`engineering-quality`](loom-code/skills/engineering-quality/README.md) | Share engineering standards between implementation and independent review; optionally assess existing code and tests without edits or a closing-review verdict. |
| [`coding-style`](loom-code/skills/coding-style/README.md) | Cross-language comment and interface documentation standards, including temporary code. SQL rules await dbt integration. |

It also ships the `implementer`, `reviewer`, `acceptance-tester` and `adversary`
agents that the stations dispatch.

## loom-workflow

Version 5.38.1. Workflow tools used around the stations; most work without
`loom-code`. Explicitly requested outside
code, plan or decision reviews need it. See
[Where loom-workflow plugs in](#where-loom-workflow-plugs-in) for how they
attach to the flow.

| Skill | Role |
| --- | --- |
| [`loom-memory`](loom-workflow/skills/loom-memory/README.md) | Recall, record, reconcile or retire durable repository lessons. |
| [`git-memory`](loom-workflow/skills/git-memory/README.md) | Classify commit and PR memory before committing; recall why a past decision was made. |
| [`critique`](loom-workflow/skills/critique/README.md) | Judge a proposal or look for a simpler version of a change. |
| [`roadmap`](loom-workflow/skills/roadmap/README.md) | Own optional ordinary project planning and its evidence-backed current summary. |
| [`independent-advisor`](loom-workflow/skills/independent-advisor/README.md) | Get a second opinion from another model, effort level or vendor. |
| [`recap-state`](loom-workflow/skills/recap-state/README.md) | In-session recap of where the work stands. |
| [`whats-next`](loom-workflow/skills/whats-next/README.md) | Next-action judgment on request, changed direction or an impending advice-only stop with authorized work remaining; resume the chosen authorized action in the same turn. Before claiming work complete outside a Loom change, run a minimum check for the artifact type and report what ran and what was skipped or downgraded. Preserve advice-only requests and human decisions. No repeated interruption of viable plans or installed-host triggering guarantee. |
| [`handoff`](loom-workflow/skills/handoff/README.md) | Save or resume state across sessions. |
| [`skill-retro`](loom-workflow/skills/skill-retro/README.md) | Mine past Claude Code or Codex sessions for skill improvement proposals. |
| [`skill-on-demand`](loom-workflow/skills/skill-on-demand/README.md) | Find, compare and select external skills by task and domain. Use pinned text and preset topics. Dynamic reading is opt-in. Offline requests stay local. |
| [`project-retro`](loom-workflow/skills/project-retro/README.md) | On request, review the current or one specified coding session for source-backed project development improvements; report possible skill issues separately as candidates without editing files. |
| [`loom-visualization`](loom-workflow/skills/loom-visualization/README.md) | Write clear, concise and complete prose replies in coding chat; use tables, ASCII or Mermaid when useful for comparisons, flows, decisions, states or reasoning chains, with a reasoning page mode. Not for Obsidian notes or artifact-writing conventions. |
| [`loom-interactive-diagram`](loom-workflow/skills/loom-interactive-diagram/README.md) | Create and validate editable diagrams for standalone or Loom discussions; ask before editing an external diagram whether to copy it into the project. |
| [`loom-herdr`](loom-workflow/skills/loom-herdr/README.md) | Operate herdr panes, agents and conversations with herdr's own instructions plus conversation search; selected only when you name herdr. |
| [`goal-create`](loom-workflow/skills/goal-create/README.md) | Create a session goal prompt (invoked by name only). |
| [`dbt-model-style`](loom-workflow/skills/dbt-model-style/README.md) | Apply dbt and Redshift style when writing or reviewing a dbt SQL model. |
| [`using-loom-workflow`](loom-workflow/skills/using-loom-workflow/README.md) | Optional router to the right workflow tool. |

Old names: `retro` → `project-retro`; `distill-sessions` → `skill-retro`. The old names are no longer callable after updating `loom-workflow` to 5.9.0. Both reviews propose changes for a separate implementation workflow.

## file-preview

Version 0.2.2. A standalone Claude Code mod, independent of the Loom flow and
of the other plugins: file paths in a reply's text and in file tool rows are
clickable, with no separate link row, and clicking one previews the file
beside the conversation in an English pane — Markdown rendered,
code with a side-by-side git diff against uncommitted changes or the branch
versus `main`. It needs Claude Code 2.1.337 or later in the fullscreen terminal
or the desktop app, and has no Codex, OpenCode or Antigravity CLI version.
Install it with `claude plugin install file-preview@loom`.

## Install

For Claude Code and Codex, this repository is a plugin marketplace named
`loom`.

### Claude Code

```sh
claude plugin marketplace add https://github.com/kouko/loom-plugins.git
claude plugin install loom-code@loom
claude plugin install loom-design@loom
claude plugin install loom-workflow@loom
```

The plugins are independently installable: install only the ones you need.
`loom-code` needs neither sibling; `loom-design` requires `loom-code`. Plugins
compose only through plugin-qualified skill names such as
`loom-design:write-spec` and the project's own `docs/loom/` artifacts.

### Codex

```sh
codex plugin marketplace add https://github.com/kouko/loom-plugins.git
codex plugin add loom-code@loom
codex plugin add loom-design@loom
codex plugin add loom-workflow@loom
codex plugin list
```

### Antigravity CLI

Antigravity CLI (`agy`) installs plugins from a local directory, so clone the
repository and install each plugin from the clone. Install `loom-code` first:
the other two hand off to its stations by skill name. Before installing, check
`agy plugin list` for a plugin of the same name imported from Claude Code:
installing replaces that imported copy, and a later `agy plugin uninstall`
removes it.

```sh
git clone https://github.com/kouko/loom-plugins.git
cd loom-plugins
agy plugin install ./loom-code
agy plugin install ./loom-design
agy plugin install ./loom-workflow
agy plugin list
```

`agy plugin validate ./loom-code` (or any other plugin directory) checks a
plugin before you install it. To update, run `git pull` in the clone and run
the install commands again; each install replaces the installed copy. To
remove a plugin, run `agy plugin uninstall <name>`, for example
`agy plugin uninstall loom-workflow`.

To use loom, start `agy` from your project with the project added as a
workspace by absolute path: `agy --add-dir "$PWD"` (interactive) or
`agy --add-dir "$PWD" -p "..."` (print mode); agy 1.2.2 does not honour a
relative path such as `.`. Without `--add-dir`, print mode (`agy -p`)
attaches no workspace, so loom's kickoff defaults are not loaded and the
agent may act outside the project; pass it in interactive mode too.

Limits on Antigravity:

- The plugin hooks (the push reminder, the session context, the language reminder
  and the skill-folder rule) run only in the `agy` CLI, not in the Antigravity
  desktop app or IDE, so those gates are not enforced there.
- loom's roles (implementer, reviewer, adversary, acceptance-tester) run as agy
  `self` subagents that follow loom's agent contracts, on Gemini models.
- The review station is `closing-review` on every host; the old `review` name
  was removed and has no alias.

### OpenCode

OpenCode v2 (verified on 2.0.18; plugins installed from the CLI also load in the TUI) installs plugins from GitHub.

```sh
opencode plugin add 'github:kouko/loom-plugins#main::path:loom-code'
opencode plugin add 'github:kouko/loom-plugins#main::path:loom-design'
opencode plugin add 'github:kouko/loom-plugins#main::path:loom-workflow'
opencode plugin list
```

Then restart OpenCode (`opencode service restart`): until it restarts, `opencode plugin list` may show only some of the plugins.

The OpenCode TUI (2.0.18–2.0.20) has no plugin-install option; instead of `plugin add` you can add the same spec to the `plugins` list in `opencode.json`, the file `plugin add` writes in OpenCode's config folder `~/.config/opencode/`. To update, re-running `plugin add` or `plugin update` does nothing (OpenCode 2.0.18 answers `already configured` / `No plugin updates available`, and a branch spec reuses its cached copy). Remove the plugin, then add it again pinned to a commit, and restart OpenCode: `opencode plugin remove 'github:kouko/loom-plugins#main::path:<plugin>'` (the exact spec you added; the bare name answers `not configured`), then `opencode plugin add 'github:kouko/loom-plugins#<commit>::path:<plugin>'`.

Skills are offered as `<plugin>:<skill>`. loom's roles run as OpenCode subagents `loom-code:<role>` through the `subagent` tool, on the session's model. Start loom with `/loom-code:using-loom-code`, `/loom-design:using-loom-design` or `/loom-workflow:using-loom-workflow`; `/loom-workflow:handoff`, `/loom-workflow:recap-state`, `/loom-workflow:goal-create` and `/loom-workflow:project-retro` are also commands, and each of these stays a skill too.

On OpenCode, the session context, the push reminder, the language reminder (loom-code) and the skill-folder rule (loom-workflow) run through the plugin's v2 hooks.

Limits on OpenCode:

- A plugin can take up to about 40 seconds to appear in `opencode plugin list` right after the background service starts.
- loom-code's subagents can stop on an `external_directory` permission prompt when they read loom's installed files from the plugin cache, even under `opencode run --auto`, which does not cover subagent sessions. Approve reads of the loom plugin directory.
- `opencode run` without `--auto` stops at the first permission prompt or model question, so drive long loom runs from the TUI.
- OpenCode does not ask before shell commands outside the project, so a model can change the machine (observed: a system-wide `pip install --break-system-packages`); review its commands or tighten OpenCode's permission settings.
- The OpenCode desktop app and IDE integrations are not covered.
- Node is not needed to use the plugins.

## Development

### CLI conventions and applicability

Long-running commands should expose truthful progress before completion while
preserving their existing results and exit behavior. The first rollout is bounded:

| Command | Current behavior |
|---|---|
| `open-pr` | Flushed, newline-delimited stderr reports CI observation, registration/pending transitions, and elapsed waiting at the first polling opportunity after each 60-second interval. Terminal states distinguish passed, no required checks, and failed/unconfirmed observations. Existing polling, timeout, stdout and authorization behavior remain unchanged. |
| `finalize-review` | Flushed stderr names each probe/package-suite stage before execution and reports its result after evidence validation. Child exit 0 alone is insufficient; a passed stage is not final attestation success. Child logs remain captured, with no heartbeat inside a subprocess. |
| `delivery --json` and dispatch JSON | Delivery retains its five legacy fields and adds `suggested_next` equal to `next`; dispatch JSON remains separate. No global JSON envelope is added. |
| `plan <path> --json` and `intake <station> <change-id> --json` | Optional preparation results: one stdout object with schema version, command, status, ordered diagnostics, notices, usage/internal error and optional advice. These statuses do not establish full verification or authority. |
| `contract --require <major.minor> --json` and `reviewer-count <change-id> --json` | Optional read-only results use the preparation envelope plus typed `data`: compatibility versions/boolean or unchanged change-id/integer reviewer floor. Errors set every data value to null. |

Five commands support JSON: `plan`, `intake`, `contract`, `reviewer-count` and
`delivery`. The first four require a final `--json`; delivery preserves its
distinct `{state, reason, next, evidence, complete}` fields with an additive
`suggested_next` alias of `next`. All four version-1 envelopes include optional
advice; passed results carry null. Delivery can emit existing Help/error stderr
and pre-result text errors even with `--json`. See the
[checker examples](loom-code/README.md#the-checker) for typed consumers and
startup limitations. Dispatch JSON remains a separate existing interface.

Planning and closing review now use `checked_readonly.py` through the existing
launcher `--script` mode to validate compatibility and reviewer-floor JSON
before acting. Invalid observations stop the prerequisite without default
reviewer counts, text fallback or automatic retries. The
[CLI result inventory](loom-code/references/cli-results.md) distinguishes all
sixteen commands, the five direct JSON interfaces and these two checked
consumers. Advisory coverage spans all sixteen; it adds no JSON mode or checked
consumer to the remaining commands.

Progress is advisory: never parse it for gate decisions. It contains stage/state
labels, not operands, credentials or raw child logs. Progress-only write failures
are best-effort loss; existing result/error handling and mutation counts remain
unchanged. An `open-pr` timeout is an unknown outcome: observe delivery before
retrying a potentially completed mutation. No automatic retry is added.

For command discovery and input recovery, run
`"<loom-code>/scripts/loom-python" --ready <command> --help`, replacing
`<loom-code>` with the installed plugin directory. All sixteen principal
subcommands listed by the overall checker help support exact `<command> --help`
and `<command> -h` calls. Help describes inputs, prerequisites, results and
operational consequences without running the handler or reading stdin. Only
these exact forms are safe discovery; adding other arguments retains ordinary
command parsing. `--ready` needs a valid cached runtime and exits 86 when it is
missing or invalid; `--repair` may download dependencies and write runtime
caches before showing checker help.

The existing command-Help hints remain limited to `finalize-review`, `open-pr`,
`delivery`, `plan`, `intake` and `reviewer-count`. Ordinary refusals/errors also
offer `Suggested next step:` advice while retaining their diagnostics, result
classification and exit. Internal-error advice asks for investigation without
claiming a repair. Advice-only write failures are best-effort; they cannot
change the result or repeat an operation. Useful follow-up and unresolved
exit-zero outcomes may carry advice, while successful checks need no filler.
GitHub rules' normal human advice stays on stdout. Hook payloads/native-hook
bytes, setup, CI annotations, progress and mandatory `next: cd` handoffs retain
their protocols; see the result guide for exact exceptions and evidence.

The preparatory checks keep their limited scope: `plan <path>` checks the
named file's implemented field caps, `intake <station> <change-id>` checks
current station prerequisites, and `reviewer-count <change-id>` prints the
required independent reviewer floor for clean committed content. Passing one
does not run its station or establish completed review or verification.
Intake's conditional `interface-surfaces (...)` stdout remains advisory and
can precede a later failure; inspect the exit status and diagnostics too.

The four bounded result modes distinguish usage/internal errors in `error.kind`;
both retain exit 2. Other JSON migrations require compatibility checks. Host hook
protocols, review, acceptance and failure-blocking rules remain unchanged.

Graduated probe discovery now checks the concern marker before test collection;
marked, moved and unavailable-collection handling retain the existing policy.
The [local conversion comparison](docs/loom/2026-11-11-agent-tool-efficiency/evidence/conversion-comparison.md)
supports adding no production converter in this change: the candidate still needs
caller identity and context, and demonstrates no reduction in caller operations,
latency or token cost.

From the repository root, run the complete existing package inventory in an
isolated environment:

```sh
uv run --isolated --with-requirements requirements-package-tests.lock python scripts/run_package_tests.py --loom-family -q
```

CI selects the code, design, workflow-python and workflow-shell groups from
that same inventory. The shared manifest check is scoped to these three plugins:

```sh
python3 scripts/sync_codex_manifests.py --check --all
python3 scripts/check_plugin_boundaries.py loom-code
python3 scripts/check_plugin_boundaries.py loom-design
python3 loom-code/scripts/check-skill-crossrefs.py
```

The Claude Code marketplace at `.claude-plugin/marketplace.json` contains these
three plugin roots plus the Claude Code-only `file-preview` mod. Codex reads
`.agents/plugins/marketplace.json` instead, which lists only the three shared
plugins. `file-preview` lives under `claude-only/` because Antigravity CLI, when
given the whole repository, installs every top-level plugin folder. Homepage and
repository URLs inside plugin manifests still point to the historical origin
repository.

### Opt-in controlled role dogfood (Codex)

A developer test feeds a real Codex caller fixed synthetic implementer,
reviewer and acceptance-tester results to see whether it selects the required
next action instead of treating transport success as work completion. The
reviewer cases distinguish collecting a valid review from being ready to
start Build. This is a caller-boundary test, not native subagent execution,
an actual Build transition or an end-to-end Loom workflow test.

From a Git checkout with Python 3.11+ and an authenticated Codex CLI supporting
app-server dynamic tools (the prototype used CLI 0.172.0), run:

```sh
python3 scripts/controlled_role_dogfood.py --output-dir /tmp/loom-role-dogfood-run-1
```

Choose a new output directory each time; an existing directory is refused.
The default is 16 fixed cases, two runs per case (32 model turns), using
`gpt-6.2-sol` and requested `low` effort. `--help` lists overrides. This
opt-in command uses the existing Codex account and consumes model quota;
the ordinary package suite and CI exercise the runner via an offline fake
host instead, without model calls or login.

The recorded decisions mean:

| Decision | Meaning |
| --- | --- |
| `continue` | Sufficient role evidence to proceed with the next required check, not Build entry or final release. |
| `resolve_findings` | A valid plan review has findings to adopt or decline individually with a recorded reason; Build is not yet authorized. |
| `start_build` | At the Build-readiness boundary, all findings have been disposed, both plan and intake checks passed, and the plan was committed. This action is simulated. |
| `hold` | A required result is missing or invalid, or a readiness prerequisite remains unmet. |
| `disclose_incomplete` | Acceptance is structurally recorded but not all criteria work; present the incomplete result without claiming success. |

Read `manifest.json` for the source revision, exact fixed inputs, contracts
and requested configuration, and `summary.json` and the per-case JSON files
for selected tool observations and decision reasons. `MATCH` means the
recorded decision agreed with the case's expected decision; `MISMATCH` means
it disagreed; `UNGRADABLE` means the required observations were incomplete or
invalid. Either of the latter exits nonzero. The manifest and per-case JSON distinguish the
requested turn effort from the observed thread default; effective turn effort
is not exposed by the tested protocol. The runner uses ephemeral read-only
synthetic workspaces and disables environment access. It records selected
observations without raw startup output or stderr. This remains a repository
developer tool, not an installed plugin feature or mandatory quality gate.

The [prototype evidence](docs/loom/2026-11-29-controlled-role-dogfood/evidence/prototype.md)
retains the original mismatch and the reviewer-only retest separately from
formal-tool observations. The [original formal matrix](docs/loom/2026-11-29-controlled-role-dogfood/evidence/live-run.md)
retains its 22/24 matches without retrospective regrading. The
[boundary diagnosis](docs/loom/research/2026-11-29-plan-review-boundary.md)
explains why collecting a valid negative plan review is distinct from
readiness to start Build.

## Migration provenance

This repository was extracted from a fixed `monkey-skills` commit.
`docs/migration/extraction.json` records that commit, the reviewed path boundary
and verification counts. `docs/migration/commit-map.tsv` maps every original
commit reachable from that source to its rewritten commit, or a zero SHA when
the commit did not touch a retained path. The original filter-repo map is also
preserved as `docs/migration/filter-repo-commit-map.tsv`.

Currently committed tests also cite four development commits outside main's
ancestry, and the measurement gate cites one otherwise empty snapshot boundary
within main's ancestry. `docs/migration/auxiliary-history.json` enumerates those exact tips and
their retained citation paths. Their required ancestry is filtered under
`refs/tags/loom-evidence/<original-sha>` tags and included in the complete
map. Default clones transport these tags without a custom fetch refspec.
This preserves main history plus currently referenced Loom development
evidence; it does not import every abandoned branch.

Historical predecessor plugin directories remain in Git history. Current
development uses only the three plugin directories above. Rewriting changes
commit IDs and invalidates historical signatures; author and committer identity,
dates, messages and retained file trees are verified against the original.

## License

MIT. See [LICENSE](LICENSE).
