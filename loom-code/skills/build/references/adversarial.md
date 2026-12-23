# Adversarial — attack the change, then keep what matters

Make the change fail. The adversary attacks and reports; Build fixes.

## Which recipe to read

Read this protocol and the recipe the table names for every artifact type among
the changed paths. For a type marked `none`, attack with this protocol alone and
say so in the report. Before attacking, consult `loom-code:engineering-quality`
on `tests`. An incomplete consultation is a blocker, not a completed attack or a
no-program outcome.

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

The dispatch names the risk most worth attacking. Start there, then follow the
recipes. Trial cases stay uncommitted. The report gives each finding its
reproduction input and result, and summarises the failed attacks without listing
each one.

## Keep

Exploratory Testing (Software Engineering at Google, ch. 14)

- Replicate a defect that was found with an automated test.

## This project's rules

What to keep:

- Add the case as a row in the feature's one table test.
- A design change that makes the defect impossible needs no test. The
  task that makes the change removes the case.
- A documentation or test-wording problem is fixed without a new test. Report
  the finding and commit no case.
- Total test lines do not grow: remove duplicate or dead tests first, or ask the
  user. The report names the tests to remove; Build removes them or asks.

Where a case goes, taking the first that fits:

1. That row. A feature has at most one table test; if it has only an ordinary
   test, add the case there.
2. A new test in the repository's suite.
3. The change's store, `docs/loom/<change-id>/evidence/probes/`, only when the
   suite cannot collect the file.

How to commit a case:

- It fails against the change as it stands, without editing the product.
- Its file has a `concern:` comment near the top naming the kind of defect it
  guards against; the checker refuses a file without one. In an existing test,
  add only the case and, if missing, that comment.
- It uses the repository's test helpers, and its command runs in a clean tree.
- A new test file, in the suite or the store, is a program. A change has **at
  most five** programs; only the user can allow more. The ceiling counts distinct
  program paths, including every existing test supplied to `finalize-review`.

When no case is kept, for whatever reason, record only a `no_program` outcome. Its
one-line reason says what was found and why nothing was kept. Supply no existing
test beside it, and leave no program of this change in the suite or the store.

## Update your own programs

On a re-dispatch, update only your own programs and cases. If one failed because
the product is wrong, leave it unchanged and return a finding.

- An update never deletes, skips or weakens a case to make it pass.
- An update shows that it can still fail, as the consulted `tests` standard §1
  requires. Mutate what the committed program tests, not a copy of its logic:
  restore the behaviour the old case rejected, and try one change that a careless
  update would let through.
- Undo a mutation with the edit tool, never with a discard command such as
  `git checkout --` or `git restore`, which can destroy uncommitted work.

## Commands

Build's hand-off names every program and existing test that holds a kept case,
and `finalize-review` runs each one:

```json
{"command": "python3 -m pytest tests/test_import.py", "artifact": "tests/test_import.py"}
```

- A Python file that defines tests must be recorded as any supported Python
  invocation followed by `-m pytest <artifact>`; `python3.12`, a full path,
  `uv run` and `conda run -n <env>` all work. `finalize-review` refuses a bare
  `python3 <artifact>` run of it, which skips its tests.
- A pytest command names only the artifact. Its output must include the summary,
  with a passed test and none deselected; a doubled `-q` hides the summary.
- A Python script without tests runs as `python3 <artifact>`, a shell script as
  `bash <artifact>` or `sh <artifact>`. No pytest, script or shell command may
  start with `env`.
- For `unittest` or any other language, read [Runner commands](runner-commands.md)
  before placing the case. For a Swift file or a completed Xcode result, read
  [Swift and Xcode evidence](swift-evidence.md).

## Severity

Rate a finding `nit` when only a loom agent or user deliberately defeating one of
loom's own internal rules could trigger it; it is then recorded as a known
limitation. A finding that untrusted input or a deliberate attacker can reach, or
that needs no such intent, keeps its severity.
