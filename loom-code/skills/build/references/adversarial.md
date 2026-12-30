# Adversarial — attack the change, then keep what matters

## Which recipe to read

Read the recipe the table names for every artifact type among the changed paths.
For a type marked `none`, attack with this protocol alone and say so in the
report. Before attacking, consult `loom-code:engineering-quality` on `tests`. An
incomplete consultation is a blocker, not a no-program outcome.

| Artifact type | Recipe file |
|---|---|
| `code` | [`adversarial-code.md`](adversarial-code.md) |
| `spec` | [`adversarial-spec.md`](adversarial-spec.md) |
| `skill` | [`adversarial-skill-gate.md`](adversarial-skill-gate.md) |
| `gate` | [`adversarial-skill-gate.md`](adversarial-skill-gate.md) |
| `intent` | none |
| `plan` | none |
| `standing` | none |
| `evidence` | none |
| `map` | none |
| `memory` | none |
| `docs` | none |

## Attack

Error Guessing and fault attack (ISTQB CTFL Syllabus v4.0.1, 4.4.1)

- List the likely errors, defects and failures, then design tests that expose
  them.

Independence of Testing (ISTQB CTFL Syllabus v4.0.1, 1.5.3)

- Someone other than the author tests, because they recognise different
  failures.

Session-Based Test Management (Jonathan Bach)

- Each session has a mission: what is tested, or what problems are looked for.
- Leave a report that someone else can examine.

Start with the risk the dispatch names, then follow the recipes. In both, try
what the change wrongly lets through and what it wrongly breaks or refuses. Trial
cases stay uncommitted. The report gives each finding its reproduction input and
result, and only summarises the failed attacks.

## Keep

Exploratory Testing (Software Engineering at Google, ch. 14)

- Replicate a defect that was found with an automated test.

## Commands

Build's hand-off names every program and existing test holding a kept case, and
`finalize-review` runs each:

```json
{"command": "python3 -m pytest tests/test_import.py", "artifact": "tests/test_import.py"}
```

- A Python file that defines tests must be recorded as any supported Python
  invocation followed by `-m pytest <artifact>` or
  `-m unittest [-v] [-q] <artifact>`; `python3.12`, a full path, `uv run` and
  `conda run -n <env>` work. `finalize-review` refuses a bare
  `python3 <artifact>` run.
- A pytest command names only the artifact. Its output must include the summary,
  with a passed test and none deselected; a doubled `-q` hides it.
- A Python script without tests runs as `python3 <artifact>`, a shell script as
  `bash` or `sh <artifact>`.
- Of these, only `unittest` may start with `env NAME=value...`; an `env` option or
  runner-configuration variable such as `PYTEST_ADDOPTS` is refused.
- For any other language, read [Runner commands](runner-commands.md) before
  placing the case. For Swift or a completed Xcode result, read
  [Swift and Xcode evidence](swift-evidence.md).

## This project's rules

What to keep:

- Keep one row for each cause of a behaviour defect.
- A design change that makes the defect impossible needs no test; its task
  removes the case.
- A documentation or test-wording problem is fixed without a new test: report
  it and commit no case.
- When total test lines grow, the report names duplicate or dead tests for Build
  to remove first; if none, the new tests stay.

Committing a case:

- It fails against the change as it stands, without editing the product.
- Its file's first 20 lines must hold a `concern:` comment naming the kind of
  defect it guards against. In an existing test, add only the case and any
  missing comment.
- It uses the repository's test helpers, and its command runs in a clean tree.
- A new test file, in the suite or store, is a program. A change has **at
  most five** programs; the checker currently refuses more. At the limit, keep
  those guarding the most serious defects and report useful cases left out. The
  ceiling counts distinct program paths, including every existing test supplied
  to `finalize-review`.

Where a case goes: commit it in the first of 1 and 2 that fits, then run
`"<loom-code>/scripts/loom-python" --repair finalize-review <change-id> --check --input <temporary-json>`
(`<loom-code>` is the plugin root) with `verdicts` empty and only that case in
`adversarial`. If `finalize.adversarial` says it must be in the store, move it to
3. Ignore `finalize.verdicts` and `finalize.acceptance`; reviewers and
acceptance testing come later.

1. The feature's one table test. Of several, use the best fit; if only an
   ordinary test, use that. Never start a second table.
2. A new test in the repository's suite, at most one per feature.
3. The change's store, `docs/loom/<change-id>/evidence/probes/`.

When no case is kept, record only a `no_program` outcome. Its one-line reason says
what was found and why nothing was kept. Supply no existing test beside it, and
leave no program of this change in the suite or store.

## On a re-dispatch

To attack a fix, attack only that fix. Keep a new case under the rules above,
including their limits. When you keep no new case, say so; what the change
already recorded stands.

After a scope change or trunk sync, update only your own programs and cases. If
one failed because the product is wrong, leave it unchanged and return a finding.

- An update never deletes, skips or weakens a case to make it pass.
- An update shows it can still fail, as the `tests` standard §1
  requires. Mutate what the committed case tests, not a copy of its logic:
  restore the behaviour the old case rejected, and try one change a careless
  update would let through.
- Undo a mutation with the edit tool, never a discard command such as
  `git checkout --` or `git restore`.

## Severity

Rate a finding `nit` when only a loom agent or user deliberately defeating one of
loom's internal rules could trigger it; it is recorded as a known
limitation. A finding that untrusted input or a deliberate attacker can reach, or
that needs no such intent, keeps its severity.
