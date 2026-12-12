---
name: coding-style
description: |
  Define cross-language comment and interface documentation standards for Python, TypeScript, Shell and Swift; apply to temporary and production code; SQL-specific rules reserved for dbt integration.
user-invocable: true
---

# Cross-language coding style and comment doctrine

This skill defines how to comment and document code written in Python,
TypeScript, Shell and Swift, plus temporary or throwaway scripts. It covers
comment style and interface documentation only — naming, abstraction and the
Rule of Three live in loom-code:engineering-quality (§Boundary below).

`<skill-dir>` is this skill's folder: `${CLAUDE_SKILL_DIR}` on Claude Code;
on any other host, the directory that holds this SKILL.md.

## Applicability

This doctrine applies whenever you author, edit or review code in Python,
TypeScript, Shell or Swift — **including temporary and throwaway code** such
as one-off scripts, probes, probes left in a worktree or scratch files that
will be deleted later. Temporary code gets the same comment treatment:
interface items carry doc comments, in-function comments say only *why* or
non-obvious intent, and no change-narration or restatement comments anywhere.

SQL-specific rules (dbt interface comments, final-CTE column selection,
no-emoji comments, three-places-simultaneously edits) are **not enforced
here**. They are reserved, marked `待 dbt 整合後補足`, and will be re-adopted
when coding-style integrates with dbt-model-style (§Boundaries).

## Generic comment doctrine

Use MUST/SHOULD/MAY as in loom-workflow:dbt-model-style: MUST = required,
SHOULD = default, MAY = situational.

### Mandatory (MUST)

**MUST — every public interface item carries a doc comment.** This covers
public functions, classes, methods, modules, packages, exported constants and
hooks anyone else will call. The doc comment answers: what it is, what it
returns or raises, and who calls it. Do not restate the signature in prose —
say what the item means, not that `process_items(items)` processes items.

**MUST — function-internal comments explain only *why* or non-obvious intent.** A
comment inside a function may justify a surprising choice, record a decision
that code alone cannot show, or flag a risk to maintain. It must not narrate
"we filter the list then sort it" when the code says so.

**MUST — change-narration comments are forbidden.** Do not record "this change
added X", "fixed bug #123 here" or "v2 rewrites this block" in comments.
History and PRs own what changed; a comment that does reads as stale the moment
the code moves on.

**MUST — comments restating what the code does are forbidden.** If `i += 1`
increments the counter, writing `# increment the counter` is noise; delete it
or replace it with why the counter advances.

### Allowed (SHOULD / MAY)

**SHOULD — inline comments at important flow nodes and non-obvious logic.**
Guard clauses, hand-rolled state transitions, performance-critical branches and
integrations with external systems may carry a short inline comment stating why
that node exists. Keep it one line, at the node it explains.

**MAY — complex algorithms or subtle invariants get a block comment above the
block they explain.** When a few lines implement a paper, a spec formula or a
known-workaround bug, comment the intent once before the block, not per line.

## Formatting

Do not restate indentation, brace or whitespace rules. Each language section
below points at the project's existing formatter; run it before asking anyone
to review.

| Language | Docstring / comment convention | Formatter |
|---|---|---|
| Python | [references/python.md](references/python.md) | Black |
| TypeScript | [references/typescript.md](references/typescript.md) | Prettier |
| Shell | [references/shell.md](references/shell.md) | shfmt |
| Swift | [references/swift.md](references/swift.md) | swift-format |

The formatter owns layout; this skill owns comment content. If formatter
output collides with an inline comment, prefer the formatter's layout and move
the comment to stay attached.

## Boundaries

**coding-style vs engineering-quality:** coding-style owns comment style and
interface documentation (this file). engineering-quality owns naming,
abstraction and Rule of Three design-level rules (loom-code:engineering-quality).
A comment that says what a badly named function does belongs under
engineering-quality's naming rule; this skill repeats none of it.

**coding-style vs dbt-model-style:** dbt-model-style (loom-workflow) stays
separate and unchanged; nothing here duplicates its SQL rules. Any mention of
dbt rules in this skill is marked `待 dbt 整合後補足` and is not enforced
until integration. Neither skill edits the other.

## Self-check

After writing or editing code, run these on each changed file, in order:

1. The project's own formatter in check mode, only when the project already uses
   one (its config file is present or its docs name it): `black --check`,
   `prettier --check`, `shfmt -d` or `swift-format lint`. If it uses one that is
   not installed, run it through a one-shot runner such as `uvx black --check`,
   otherwise say it was not run. If the project uses no formatter, skip this
   step and say so. If the check reports a difference, report it; do not
   reformat files in this step.
2. The bundled comment checker: `python3 <skill-dir>/scripts/checker_minimal.py <file>`.
   Fix every finding it reports. It reads only `#` and `//` line comments.

Report each step's result: passed, findings fixed, or not run and why.

Then read the code once through and confirm:

- Every public item has a doc comment saying what it means, not its signature.
- No comment repeats code that speaks for itself.
- No comment records what a past change did.
- Every in-function comment explains *why* or non-obvious intent.
- Temporary or throwaway files follow the same four lines above.

Fail any line → fix the comment, then re-read the changed block.