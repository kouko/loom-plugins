# TypeScript comment and docstring conventions

This file states TypeScript's comment rules under coding-style. Layout rules
belong to Prettier; run Prettier before review and do not restate indentation,
semicolon or formatting rules here.

## Doc comments (public interface)

- **MUST** — every public exported function, class, interface, type, method and
  constant carries a doc comment (TSDoc / JSDoc style) saying what it means,
  not what its signature already says. `processItems(items)` needs a purpose,
  not "process items".
- **MUST** — document parameters and return value when they are not self-evident
  from names and types alone.
- **MUST** — doc comments are written for someone reading only this export,
  with no upstream context.

## Inline comments

- **MUST** — comments inside a function explain only *why* or non-obvious
  intent: a surprising branch, a workaround for an external service, a
  type-cast justified by runtime shape.
- **FORBIDDEN** — comments restating what the code does (`// increment the
  counter` on `counter++`).
- **FORBIDDEN** — change-narration comments ("this change added X",
  "fixed issue #123 here"). History and PRs own what changed.
- **MAY** — inline comments at important flow nodes and non-obvious logic,
  one line, attached to the node they explain.

## Temporary and throwaway code

One-off scripts, probes and scratch files follow the same four lines above:
public exports documented, in-function comments say why only, no restatement,
no change narration. Temporary code is not exempt.

## Formatter

Prettier owns layout. Prettier's output outranks a hand-formatted comment: if
Prettier moves or reflows a comment, keep the comment attached to its node and
accept Prettier's layout. Do not add indentation rules to this skill.

## Self-check

After writing or editing TypeScript, confirm:

- Every public export has a doc comment saying what it means.
- No in-function comment repeats code that speaks for itself.
- No comment records a past change.
- Every remaining comment explains *why* or non-obvious intent.
- Prettier was run and its layout accepted.
