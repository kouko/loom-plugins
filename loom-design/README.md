# loom-design

[Loom](https://github.com/kouko/loom-plugins/blob/main/README.md)

Skill guides open in English unless a matching translation is available.

> **The front of the Loom flow: two stations turn a rough idea into a
> confirmed intent and, when the change needs design, a spec; five tools provide
> product principles, visual design, architecture, design research and prototype exploration.** loom-design drafts; it
> never grades. Every verdict on what it produces is rendered by
> `loom-code:closing-review`, by an agent that did not write the draft.

**Version**: 2.50.0 — 7 skills + 1 optional router. See
[CHANGELOG.md](CHANGELOG.md) for releases.
**Languages**: [English](README.md) | [日本語](README.ja.md) | [繁體中文](README.zh-TW.md)
**Repository**: [kouko/loom-plugins](https://github.com/kouko/loom-plugins)

---

## The flow

```mermaid
flowchart TD
    intent["① Confirm the change<br/>capture-intent"]
    design{"Design needed?"}
    spec["Describe the design<br/>write-spec<br/>② confirm visible product behaviour"]
    check{"Review required?"}
    review["Review the design<br/>closing-review"]
    plan["Plan the work<br/>write-plan"]

    intent --> design
    design -->|"Yes"| spec
    design -->|"No"| plan
    spec --> check
    check -->|"Yes"| review
    check -->|"No"| plan
    review -->|"Checks pass"| plan
```

The review and planning steps use `loom-code`; the other skills in this
diagram use `loom-design`.

- **① Intent** — `capture-intent` interviews only until the wanted outcome
  is clear, writes `docs/loom/intent/<change-id>.md`, restates it in the
  user's words and waits for a yes. It then hands off by the intent's
  `needs-design:` line: `yes` goes to `write-spec`, `no` goes straight to
  `loom-code:write-plan`.
- **② Specification** — `write-spec` turns a confirmed intent into
  `docs/loom/<change-id>/spec.md`. For a `kind: product` change it reads the
  visible behaviour back in plain words and records the yes; an engineering
  change is not stopped here. When the spec declares
  `pre-build-review: required`, it goes to `loom-code:closing-review` for one
  fresh-context `spec+adversarial` reviewer before planning; otherwise it
  goes straight to `loom-code:write-plan`.
- **Tools** — `product-principles`, `design-system` and `architecture-design` run when asked, each
  writing one standing document at the project root. They are not steps in the flow.
- **Research** — `design-research` resolves consequential design evidence gaps as needed,
  retains applicable sources and conclusions, and returns to the original task.
- **Prototype** — `prototype` can be selected independently from its description when
  interactive exploration would resolve a consequential design choice, or to build a
  concept prototype that judges whether a new idea is worth pursuing. It is not a
  required step and does not change the existing station handoffs.

## Skills

| Skill | Kind | Produces | Role |
|---|---|---|---|
| [`capture-intent`](skills/capture-intent/README.md) | station | `docs/loom/intent/<change-id>.md` | Interview, write and confirm a change intent (decision point ①). |
| [`write-spec`](skills/write-spec/README.md) | station | `docs/loom/<change-id>/spec.md` | Write requirements, design decisions, current-state evidence and UI flows from a confirmed intent (decision point ②, product only). |
| [`product-principles`](skills/product-principles/README.md) | tool | `PRINCIPLES.md` | Ratify the product's standing principles: at least three ordered Non-negotiables and a `ratified-by: <name> <date>` line. |
| [`design-system`](skills/design-system/README.md) | tool | `DESIGN.md` | Ratify the visual system for a product with a UI: colour, type, spacing, shape and component tokens. |
| [`architecture-design`](skills/architecture-design/README.md) | tool | `ARCHITECTURE.md` | Design the project's architecture with the user — module boundaries, tech choices, folder layout, CI stages — then back each rule with a guard test. |
| [`design-research`](skills/design-research/README.md) | tool | `docs/loom/research/<date>-<topic>.md` | Investigate design evidence gaps, compare relevant alternatives and return findings within the original task's authority. |
| [`prototype`](skills/prototype/README.md) | tool | Isolated prototype | Decide whether interactive exploration is worthwhile; compare logic or UI alternatives, or build a throwaway concept prototype for a new idea, without promoting prototype code into production. |
| [`using-loom-design`](skills/using-loom-design/README.md) | router | — | Optional: route a broad product-definition request to one of the six existing product-definition skills; `prototype` is independently discoverable. It is not a prerequisite; each skill can be called directly. |

**Standing documents.** A `kind: product` change is refused by loom-code's
checker (`standing.product-principles-reject`) while the repository has no
ratified `PRINCIPLES.md`; `capture-intent` runs the same principles interview
inside decision point ① when that happens. `DESIGN.md` never blocks a change
at any station; `write-spec` reads it, when present, for its UI-flow
vocabulary. Neither tool writes its `ratified-by:` line without the user's
own yes.

## What the user is asked

A change has three planned decision points. loom-design owns the first two:

1. **① Is this what you want?** — at `capture-intent`: the restated intent,
   with any choice that is expensive to undo phrased as its consequence —
   here for an engineering change, at ② for a product change (here when
   no spec is written).
   Nothing downstream accepts an intent that is not `status: confirmed`.
2. **② You do X and you see Y — right?** — at `write-spec`, for product
   changes only, together with the product's expensive-to-undo choices;
   recorded as `confirmed-behavior:`.
3. **③ Did it work?** — at the end of the flow in `loom-code`, through the
   report showing how each Acceptance line was tried.

Outside them, the user is asked only when a choice that changes the result they
want, visible behaviour or a confirmed requirement is still open, or new facts
would replace such a choice, even one confirmed earlier; when an action needs
authorization they have not given, including to weaken a safeguard; or when the
current station's procedure says to ask. Questions describe consequences, never
code.

Nothing about task splitting, review mechanics or verification is put to
the user.

## Relationship to loom-code

loom-design requires `loom-code`:

- **It carries its own copies of loom-code's templates.** loom-design
  never writes `loom-code`'s contract package and never reads a file inside
  it at runtime: the templates its skills fill are local copies, and a
  repository test keeps each copy identical to its loom-code original.
  `plugin.json` still declares `requires-contract: ">=2.1"`, and
  `loom-code:write-plan` runs the intent check before planning.
- **Its verdicts are rendered by loom-code.** The pre-build spec review and
  the closing review both run in `loom-code:closing-review`, with fresh-context
  reviewers; loom-design only names the checker rules, it never runs them.
- **It hands off to loom-code.** The flow leaves loom-design at
  `loom-code:write-plan`: from `capture-intent` when `needs-design: no`,
  otherwise from `write-spec`. Without loom-design installed, `write-plan`
  runs decision point ① itself.

The plugins compose only through plugin-qualified skill names such as
`loom-design:write-spec` and the project's own `docs/loom/` artifacts.

## Install

This repository is a plugin marketplace named `loom`. Install `loom-code`
as well; loom-design requires it.

### Claude Code

```sh
claude plugin marketplace add https://github.com/kouko/loom-plugins.git
claude plugin install loom-code@loom
claude plugin install loom-design@loom
```

### Codex

```sh
codex plugin marketplace add https://github.com/kouko/loom-plugins.git
codex plugin add loom-code@loom
codex plugin add loom-design@loom
```

### Antigravity CLI

Install from a clone of the repository, `loom-code` first:

```bash
git clone https://github.com/kouko/loom-plugins.git
cd loom-plugins
agy plugin install ./loom-code
agy plugin install ./loom-design
```

To use loom, start `agy` from your project with the project added as a
workspace by absolute path: `agy --add-dir "$PWD"` (interactive) or
`agy --add-dir "$PWD" -p "..."` (print mode); agy 1.2.2 does not honour a
relative path such as `.`. Without `--add-dir`, print mode (`agy -p`)
attaches no workspace, so loom's kickoff defaults are not loaded and the
agent may act outside the project; pass it in interactive mode too.

loom-design ships no hooks; loom-code's hooks run only in the `agy` CLI, not
in the Antigravity desktop app or IDE.

### OpenCode

OpenCode v2 (verified on 2.0.18; plugins installed from the CLI also load in the TUI) installs plugins from GitHub. Install `loom-code` first: `opencode plugin add 'github:kouko/loom-plugins#main::path:loom-code'`.

```sh
opencode plugin add 'github:kouko/loom-plugins#main::path:loom-design'
opencode plugin list
```

Then restart OpenCode (`opencode service restart`): until it restarts, `opencode plugin list` may show only some of the plugins.

The OpenCode TUI (2.0.18–2.0.20) has no plugin-install option; instead of `plugin add` you can add the same spec to the `plugins` list in `opencode.json`, the file `plugin add` writes in OpenCode's config folder `~/.config/opencode/`. To update, re-running `plugin add` or `plugin update` does nothing (OpenCode 2.0.18 answers `already configured` / `No plugin updates available`, and a branch spec reuses its cached copy). Remove the plugin, then add it again pinned to a commit, and restart OpenCode: `opencode plugin remove 'github:kouko/loom-plugins#main::path:<plugin>'` (the exact spec you added; the bare name answers `not configured`), then `opencode plugin add 'github:kouko/loom-plugins#<commit>::path:<plugin>'`.

Skills are offered as `loom-design:<skill>`. Start loom with the command `/loom-design:using-loom-design`, which stays a skill too.

Limits on OpenCode:

- A plugin can take up to about 40 seconds to appear in `opencode plugin list` right after the background service starts.
- loom-code's subagents can stop on an `external_directory` permission prompt when they read loom's installed files from the plugin cache, even under `opencode run --auto`, which does not cover subagent sessions. Approve reads of the loom plugin directory.
- `opencode run` without `--auto` stops at the first permission prompt or model question, so drive long loom runs from the TUI.
- OpenCode does not ask before shell commands outside the project, so a model can change the machine (observed: a system-wide `pip install --break-system-packages`); review its commands or tighten OpenCode's permission settings.
- The OpenCode desktop app and IDE integrations are not covered.
- Node is not needed to use the plugins.

## Tests

```sh
python3 -m pytest loom-design/tests/
```

One invocation collects the `interface/`, `principles/` and `spec/`
directories; `tests/pytest.ini` sets `--import-mode=importlib` so
same-named test modules can sit side by side. The complete package suite
for all three plugins runs from the repository root:

```sh
uv run --isolated --with-requirements requirements-package-tests.lock python scripts/run_package_tests.py --loom-family -q
```

## Provenance

loom-design was developed in the `monkey-skills` repository and extracted
into this one; the `homepage` and `repository` fields in `plugin.json` still
name that historical origin.

## License

MIT. See [LICENSE](https://github.com/kouko/loom-plugins/blob/main/LICENSE).
