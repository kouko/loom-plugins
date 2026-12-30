# UI flows — the grammar of the `## UI flows` section

The user reads this section back at decision point ②, so write it in their
words: what they do, and what they then see. No mechanism names, module
names or file paths.

## The line

One line per operation is the default, for a short flow:

```
- UI-1 — <what the user does> → <what they see or what changes>
```

Give every flow its own `UI-<n>`, path lines included; acceptance testing
reports on each. The id comes first in a top-level list item or a table's first
cell; a diagram or wireframe carries it inside or on the line just before.
Lines indented under a numbered item belong to it. Never reuse an id.

- **GUI** — `UI-1 — taps Add on the list screen → the create sheet opens,
  title focused`.
- **TUI** — `UI-2 — presses Tab in the tree pane → focus moves to the
  content pane, the status bar names the new binding`.
- **CLI** — `UI-3 — todo add "pay rent" --due 2026-09-10 → prints "added
  #4, due Sep 10" and exit 0`.

For a command, the reaction is its output text and exit code; for a
screen, the region that changed. "It works" and "the item is saved" are
not reactions: the user cannot check them by looking.

Several parallel cases on one surface: a table, `case | what the user does |
what they see`. States or paths that branch or go back and forth: a Mermaid
`stateDiagram-v2` or `flowchart`; ASCII still for layout. The
sections below still hold inside either. Rules: `spec-forms.md`.

## What every surface owes

Group the lines under one `###` heading per surface, with all four variants
that apply. Specs fail on missing variants, not the happy path:

- **Empty** — nothing to show yet. `todo list` with no todos → what does
  it print, and does it say how to add one?
- **In progress** — anything the user waits for. Spinner, progress line,
  or a statement that it is instant.
- **Error** — one line per way it can fail, each with the exact message
  and, for a command, the exit code. Every error line names the way out:
  what the user does next to recover.
- **Success** — the populated, ordinary case.

## Paths, not just screens

After the per-surface lines, walk the graph once: for every legal move
between surfaces — forward, back, skip, abandon, resume, escape from an
error, retry in place — say where the user lands, what is preserved, and
what is revalidated. Leave out edge pairs.

A surface no line arrives at is orphaned, and a state no line leaves is a
dead end. Fix both before the closing-review station raises them.

## Irreversible steps get a sentence of their own

Where a flow rewrites, deletes or sends existing user data, the line
says so, naming the safeguard: `todo migrate → rewrites todos.json to a
format the old program cannot read; backup at todos.json.bak`.
At ②, disclose the consequence and request explicit consent if absent,
even without alternatives. Consent given at ① is not requested again.

## When there is no interface

Write exactly `N/A — <one-line reason>`. An internal refactor with no
surface the user reads or types into has no UI flows; do not invent any.

## Layout, when the shape matters

A wireframe is worth its lines when position carries meaning — which
region is where, what the columns of a listing are, how a pane splits.
Draw it in ASCII: Mermaid has no wireframe form. Keep it narrow and to the
surfaces this change touches.

## Reading it back

At decision point ② these lines become one plain sentence per operation:
「你下 ___ 會看到 ___；___ 的情況會 ___。對嗎？」 — "you type ___ and you
see ___; when ___ happens it will ___. Is that right?" Before showing it,
rewrite any line that cannot be said that way without naming a mechanism.

With parallel cases or branches, lead with a table or a text (ASCII)
diagram, then the per-case sentences. Never put Mermaid in the message: a
terminal shows it as raw code.
