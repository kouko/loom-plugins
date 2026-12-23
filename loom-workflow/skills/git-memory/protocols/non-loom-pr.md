# Protocol: Non-Loom PR layout and capture checks

Use this file when the PR's caller is not Loom. The diagram formats apply to
every such caller. The body template, Memory layout and placement rules apply
only when the caller has no owning schema. The capture checks apply to a PR
using the generic carriers; the squash caveat describes any squash-merged
default branch.

## Body template

Use the repository-provided PR template. If none exists, a minimal body may use:

```markdown
## Summary
<1-3 bullets>

## Test plan
- [ ] ...

🤖 Generated with [Claude Code]...
```

## Diagram format

Choose a format the forge renders:

- PR body → **Mermaid** preferred (GitHub renders it natively)
- Complex diagrams (class / ER / sequence / gantt / sankey) → Mermaid only
- For very small diagrams (< 4 nodes, pure flow), ASCII also fine
  — but Mermaid is the default for PR body

## Memory layout

Skip `## Memory` **only** when the PR is not memory-worthy. Typical cases are
dependency bumps, formatting-only PRs, typo fixes, routine docs updates, and
tests-only PRs that don't change behavior.

For a memory-worthy PR, use this layout and omit any sub that has nothing to
say:

````markdown
## Memory
### Decision
<one paragraph — core decision, alternatives referenced inline>

### Learnings
- <point 1>
- <point 2>

### Gotchas
- <trap 1>
- <trap 2>

### Architecture
<!-- only when arch/flow/state changes enough to warrant a diagram -->
```mermaid
flowchart LR
    ...
```
````

- **Decision**: mirrors the commit `Decision:` trailer, but can go longer (one
  paragraph) and can reference rejected alternatives as explicit bullets. Good
  Decision prose survives six months.
- **Learnings**: one line per learning, specific enough to be recognized by a
  future reader who didn't live through this PR.
- **Gotchas**: name the trap and the correct path. Not "be careful with X" but
  "X misleading surface feature; correct path is Y".
- **Architecture**: a Mermaid diagram **only** when the PR changes architecture,
  data flow, or state transitions. Skip for trivial changes.

## Non-Loom placement and anchoring

A memory-worthy body has two mandatory carriers, in this exact order. Neither
substitutes for the other:

1. **Prose carrier** — a `## Memory` prose section inserted after the caller's
   last standard section and before any generated-attribution footer.
2. **Raw trailer footer** — a blank-line-separated raw trailer block
   (`Decision:` / `Learning:` / `Gotcha:` — unbolded, one key per line) as the
   **absolute last block in the PR body**, placed **after even the
   `🤖 Generated with` footer**. Any non-trailer line after this block —
   another heading, a stray comment, an unclosed fence — empties `%(trailers)`
   outright (live-found in #575). Keep each trailer line short; a wrapped
   continuation without leading whitespace breaks trailer parsing too.

Anchor rule for the `## Memory` section (carrier 1 above):

1. Search PR body for the line starting with `🤖 Generated with`
2. Insert one blank line + `## Memory` section + one blank line,
   immediately before that line
3. If the footer is absent (user has set `attribution.pr = ""`),
   append `## Memory` to the end of the body

Anchor rule for the raw trailer footer (carrier 2 above):

1. After everything else is assembled (including `## Memory` and any generated
   footer), append one blank line, then the raw trailer block, with **nothing
   after it**.
2. The trailer block is blank-line-separated from the prose above
   it — not internally; its own lines run consecutively.

### Worked example — before (broken) / after (parses)

Before — the trailer block is present but is **not** the true last
block (a stray line follows it), so `%(trailers)` parses empty:

```
🤖 Generated with [Claude Code](https://claude.com/claude-code)

Decision: adopt two-layer i18n split
Learning: Google Auth Console 2025-01 UI relabels scopes

<!-- opened via gh pr create -->
```

After — the raw trailer block IS the true last block in the PR body, so
`%(trailers)` parses correctly against this body as authored:

```
🤖 Generated with [Claude Code](https://claude.com/claude-code)

Decision: adopt two-layer i18n split
Learning: Google Auth Console 2025-01 UI relabels scopes
```

### Complete example

````markdown
## Summary
- Two-layer i18n split: technical EN-native, design trilingual, docs ZH
- 25 files, +2,189 / −1,775, no functional change
- Tier 1 smoke green

## Test plan
- [x] `bash -n` on all scripts
- [x] `jq empty` on all JSON
- [x] SKILL.md frontmatter validation
- [ ] Post-merge production validation on 0.5.x metrics

## Memory
### Decision
Split i18n by layer rather than one-policy-fits-all. The API surface
(enum values, scope URLs, param names) is natively English, so forcing
CJK into technical skills hurts LLM readability. The design layer,
in contrast, needs to align with the user's spoken language. These
are fundamentally different needs — hence two layers.

Rejected alternatives:
- **Full English everywhere** — loses user-language alignment in design
- **Full trilingual everywhere** — bloats technical layer, hurts LLM
  parse of API code

### Learnings
- Google Auth Platform Console (2025-01 UI refresh) localizes to
  ブランディング / 対象 / クライアント in JP — keep untranslated in
  walkthroughs so users see the same strings on-screen

### Gotchas
- `gws -s` is a service filter, not a scope specifier; use
  `--scopes=<URL>,<URL>` for scope elevation

### Architecture
Before/after layer boundary:

```mermaid
flowchart LR
    subgraph before["Before"]
        tech1["technical\n(CJK mixed)"]
        design1["design\n(ZH only)"]
    end
    subgraph after["After"]
        tech2["technical\n(EN-native)"]
        design2["design\n(EN/日本語/中文)"]
    end
    tech1 --> tech2
    design1 --> design2
```

🤖 Generated with [Claude Code](https://claude.com/claude-code)

Decision: two-layer i18n split — technical EN-native, design trilingual
Learning: Google Auth Console 2025-01 UI relabels scopes in JP
````

## Merge and capture verification

For a non-Loom PR using the generic carriers, verify capture rather than
assuming the authoring step worked:

- Run `scripts/memory-grep.sh --verify <ref>` for the commit carrier. It proves
  a key is visible in the message text, including a squash mid-body. Exit `0`
  means at least one memory key is text-retrievable; exit `4` means empty.
- Confirm its PR `## Memory` section is present.
- Use `--verify-merged <ref>` after merge to catch a discarded PR body or
  Memory section, or a heading whose keys were silently dropped, including a
  title-only squash result.
- Use `--verify-strict <ref>` only as a footer-parse diagnostic: it asks whether
  git still recognizes a real trailing footer. Its failure can coexist with
  successful grep-level capture, and it is not the durable-lesson path.

An empty result is a flag for that non-Loom caller to fix **before** merge.
This verification proves commit-bound capture landed; it does not create a
Loom lifecycle gate or mean that a durable lesson was filed. Filing one in
`docs/loom/memory/` is a separate repository workflow.

## Squash-merge caveat

> **On a squash-merged default branch, `%(trailers)` is unreliable.**

A squash can relocate per-commit trailers into the merged commit's mid-body.
Under `squash_merge_commit_message = PR_BODY`, this repo's squash mode, the PR
body becomes the squash commit's message verbatim, so a true last block is a
**precondition** for structured parsing. It is not a guarantee: GitHub may
still append a `---------` divider and `Co-authored-by:` block after the
authored footer, or hard-wrap a long line (both live-observed on PR #576).

Treat footer-only parsing through `%(trailers)` or
`git interpret-trailers --parse` as best-effort, and never promise it. The
**guaranteed floor** is grep-level retrieval: `git log --grep` and
`memory-grep.sh --verify` still find keys that begin at a line start. The
`## Memory` section remains human-readable on GitHub. Both are commit-bound
evidence; the committed memory store remains authoritative.

A merge commit is also valid when preserving each commit's real footer matters.
On feature branches, merge-commit histories, and rebase-merge histories, a
genuine footer remains available to `%(trailers)`; on squash `main`, prefer the
grep-level paths above.
