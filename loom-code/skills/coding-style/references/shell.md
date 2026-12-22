# Shell comment conventions

## File opening

- The opening is a block of `#` comment lines on the line right after the
  shebang (`#!/usr/bin/env bash`), before `set` options or any command.
  In a zsh completion file, the `#compdef` line stays first and the opening
  follows it.

## Comments

- **MUST** — every non-trivial public function (a function sourced or called by
  other scripts) carries a comment at its definition saying what it does and
  what it returns or exits with, not what its name already says.
- **MUST** — comments inside a function explain only *why* or non-obvious
  intent: a surprising branch, a workaround for an external command, a
  portability choice.
- **FORBIDDEN** — comments restating what the code does (`# increment the
  counter` on `counter=$((counter + 1))`).
- **FORBIDDEN** — change-narration comments ("this change added X",
  "fixed issue #123 here"). History and PRs own what changed.
- **MAY** — inline comments at important flow nodes and non-obvious logic,
  one line, attached to the node they explain.

## Formatter

| Project formatter | Check command |
|---|---|
| shfmt | `shfmt -d` |
