# Python comment and docstring conventions

This file states Python's docstring and comment rules under coding-style.
Layout rules belong to Black; run Black before review and do not restate
indentation, line length or blank-line rules here.

## Docstrings (public interface)

- **MUST** — every public module, class, function, method and exported
  constant carries a docstring saying what it means, not what its signature
  already says. `process_items(items)` needs a purpose, not "process items".
- **MUST** — follow PEP 257 shape: one-line summary for short items, then a
  blank line and detail for Args / Returns / Raises when useful.
- **MUST** — docstrings are written for someone reading only this item, with
  no upstream context.

## In-function comments

- **MUST** — comments inside a function explain only *why* or non-obvious
  intent: a surprising branch, a workaround for an external service, a
  performance-critical choice.
- **FORBIDDEN** — comments restating what the code does (`# increment the
  counter` on `i += 1`).
- **FORBIDDEN** — change-narration comments ("this change added X", "fixed
  bug #123 here"). History and PRs own what changed.
- **MAY** — inline comments at important flow nodes and non-obvious logic,
  one line, attached to the node they explain.

## Temporary and throwaway code

One-off scripts, probes and scratch files follow the same four lines above:
public items documented, in-function comments say why only, no restatement,
no change narration. Temporary code is not exempt.

## Formatter

Black owns layout. Black's output outranks a hand-formatted comment: if Black
moves or reflows a comment, keep the comment attached to its node and accept
Black's layout. Do not add indentation rules to this skill.

## Self-check

After writing or editing Python, confirm:

- Every public item has a docstring saying what it means.
- No in-function comment repeats code that speaks for itself.
- No comment records a past change.
- Every remaining comment explains *why* or non-obvious intent.
- Black was run and its layout accepted.
