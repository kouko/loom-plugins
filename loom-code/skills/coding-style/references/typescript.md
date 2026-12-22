# TypeScript comment and docstring conventions

## File opening

- The opening is a leading `/** ... */` block or a run of `//` lines at the
  top of the file, before the first import. A `#!` line, when present, stays
  first and the opening follows it. A Jest docblock such as
  `/** @jest-environment jsdom */` also stays first and the opening follows it.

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

## Formatter

| Project formatter | Check command |
|---|---|
| Prettier | `prettier --check` |
