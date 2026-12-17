# Python comment and docstring conventions

## File opening

- The opening is the module docstring: a PEP 257 summary line, then an
  optional blank line and short paragraph. When the file has a shebang or an
  encoding line, the docstring comes right after them, before any import.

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

## Formatter

| Project formatter | Check command |
|---|---|
| Black | `black --check` |

For the one-shot runner option in Self-check, use `uvx black --check`.
