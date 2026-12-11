# Swift comment conventions

This file states Swift's comment rules under coding-style. Layout rules belong
to swift-format; run swift-format before review and do not restate indentation,
spacing or formatting rules here.

## Doc comments (public interface)

- **MUST** — every public or open type, function, method, property and
  initializer carries a doc comment (`///`) saying what it means, not what its
  signature already says. `processItems(_ items:)` needs a purpose, not
  "process items".
- **MUST** — document parameters and return value when they are not self-evident
  from names and types alone.
- **MUST** — doc comments are written for someone reading only this declaration,
  with no upstream context.

## Inline comments

- **MUST** — comments inside a function explain only *why* or non-obvious
  intent: a surprising branch, a workaround for a framework behaviour, a
  performance-critical choice.
- **FORBIDDEN** — comments restating what the code does (`// increment the
  counter` on `counter += 1`).
- **FORBIDDEN** — change-narration comments ("this change added X",
  "fixed issue #123 here"). History and PRs own what changed.
- **MAY** — inline comments at important flow nodes and non-obvious logic,
  one line, attached to the node they explain.

## Temporary and throwaway code

One-off scripts, probes and scratch files follow the same four lines above:
public declarations documented, in-function comments say why only, no
restatement, no change narration. Temporary code is not exempt.

## Formatter

swift-format owns layout. swift-format's output outranks a hand-formatted
comment: if swift-format moves or reflows a comment, keep the comment attached
to its node and accept swift-format's layout. Do not add indentation rules to
this skill.

## Self-check

After writing or editing Swift, confirm:

- Every public declaration has a doc comment saying what it means.
- No in-function comment repeats code that speaks for itself.
- No comment records a past change.
- Every remaining comment explains *why* or non-obvious intent.
- swift-format was run and its layout accepted.
