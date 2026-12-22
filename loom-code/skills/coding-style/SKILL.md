---
name: coding-style
description: |
  Define cross-language comment and interface documentation standards for supported languages in temporary and production code; also use when writing, editing or reviewing dbt SQL models.
user-invocable: true
---

# Cross-language coding style and comment doctrine

This skill covers comment style and interface documentation for the languages
listed below. Naming, abstraction and the Rule of Three live in
loom-code:engineering-quality (§Boundaries below).

`<skill-dir>` is this skill's folder: `${CLAUDE_SKILL_DIR}` on Claude Code;
on any other host, the directory that holds this SKILL.md.

## Applicability

This doctrine applies whenever you author, edit or review code in a listed
language — **including temporary and throwaway code** such
as one-off scripts, probes, probes left in a worktree or scratch files that
will be deleted later. Temporary code gets the same comment treatment:
interface items carry doc comments, in-function comments say only *why* or
non-obvious intent, and no change-narration or restatement comments anywhere.

When you author, edit or review a dbt model, read
[references/dbt-model.md](references/dbt-model.md) in full and follow it. It
links its own supporting references,
[references/model-header.md](references/model-header.md) and
[references/dotstar-passthrough.md](references/dotstar-passthrough.md). The
paths it names (`references/...`, `checklists/...`,
`<skill-dir>/scripts/validate_header.py`) resolve from this skill's folder.
Plain SQL outside dbt is not covered yet.

## Generic comment doctrine

Use MUST/SHOULD/MAY as in loom-workflow:dbt-model-style: MUST = required,
SHOULD = default, MAY = situational.

### Mandatory (MUST)

**MUST — every public interface item carries a doc comment.** This covers
public functions, classes, methods, modules, packages, exported constants and
hooks anyone else will call. The doc comment answers: what it is, what it
returns or raises, and who calls it. Do not restate the signature in prose —
say what the item means, not that `process_items(items)` processes items.

**MUST — every file opens with a one-sentence purpose.** Start every
Python, TypeScript, Shell and Swift file that holds content beyond blank lines
and a shebang, temporary and throwaway files included, with the language's
native leading comment (a module docstring in Python) whose first line states
the file's purpose in one sentence. Keep that whole sentence on the first line,
within the project's configured line length, or PEP 8's 72 characters as a
reference when the project configures none.
Shorten a longer sentence rather than wrap it onto a second line. A short
paragraph may follow: who calls the file, and context
the code cannot show. The opening forbids author, date and changelog lines;
history and git own them. Add structured fields, such as YAML-like keys, only
when a tool reads them. Each language reference names where the opening goes.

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

## Language references

Read the matching reference for each language before writing or reviewing
code. Follow its documentation rules and use its check command in Self-check
when the project uses that formatter. For another configured formatter, use
its own check mode. Leave layout rules to the formatter.

| Language | Comment conventions and formatter check |
|---|---|
| Python | [references/python.md](references/python.md) |
| TypeScript | [references/typescript.md](references/typescript.md) |
| Shell | [references/shell.md](references/shell.md) |
| Swift | [references/swift.md](references/swift.md) |

The formatter owns layout; this skill owns comment content. If formatter
output collides with an inline comment, prefer the formatter's layout and move
the comment to stay attached.

## Boundaries

**coding-style vs engineering-quality:** coding-style owns comment style and
interface documentation (this file). engineering-quality owns naming,
abstraction and Rule of Three design-level rules (loom-code:engineering-quality).
A comment that says what a badly named function does belongs under
engineering-quality's naming rule; this skill repeats none of it.

**coding-style vs dbt-model-style:** coding-style carries the dbt model rules
in its own `references/`, `checklists/` and `scripts/` folders. During a
transition, loom-workflow:dbt-model-style keeps the same rules, and a
repository test keeps the two copies in step.

## Self-check

After writing or editing code and before requesting review, run these on each
changed file, in order:

1. Run the project's own formatter in check mode using the language reference,
   only when the project already uses one (its config file is present or its
   docs name it). If that formatter is missing, use a one-shot runner if
   available, otherwise report that it was not run. If the project uses no
   formatter, skip this step and say so. Report any difference and do not
   reformat files in this step.
2. The bundled comment checker: `python3 <skill-dir>/scripts/checker_minimal.py <file>`.
   Check each finding against the comment and the code. Fix only a comment that
   breaks a rule here; leave a false report unchanged and say which findings
   were false. A false report left in place is reported again and keeps the
   exit code at 1, and the step still succeeds. The checker reads `#` and `//`
   line comments, and reports a Python, TypeScript, Shell or Swift file with no
   file opening when it holds content beyond blank lines and a shebang; add the
   missing opening.

For a dbt model, run the after-writing steps in `references/dbt-model.md`: its
checklist and `python3 <skill-dir>/scripts/validate_header.py <file-or-dir>`.

Report each step's result: passed, findings fixed, findings judged false, or
not run and why.

Then read the code once through and confirm:

- Every public item has a doc comment saying what it means, not its signature.
- No comment repeats code that speaks for itself.
- No comment records what a past change did.
- Every in-function comment explains *why* or non-obvious intent.
- Temporary or throwaway files follow the same four lines above.

Fail any line → fix the comment, then re-read the changed block.
