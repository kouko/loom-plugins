# Shell comment conventions

This file states Shell's comment rules under coding-style. Layout rules belong
to shfmt; run shfmt before review and do not restate indentation, quoting or
formatting rules here.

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

## Temporary and throwaway code

One-off scripts, probes and scratch files follow the same four lines above:
public functions documented, in-function comments say why only, no restatement,
no change narration. A throwaway script is not exempt.

## Formatter

shfmt owns layout. shfmt's output outranks a hand-formatted comment: if shfmt
moves or reflows a comment, keep the comment attached to its node and accept
shfmt's layout. Do not add indentation rules to this skill.

## Self-check

After writing or editing Shell, confirm:

- Every public function has a comment saying what it means.
- No in-function comment repeats code that speaks for itself.
- No comment records a past change.
- Every remaining comment explains *why* or non-obvious intent.
- shfmt was run and its layout accepted.
