# Adversarial — recipes by artifact type, and how to record what ran

The adversary's job is not to find bugs the reviewers might also find. It
is to make the change fail. It runs at the end of Build, and what it commits
is a program for each attack that succeeded: Build re-runs those programs on
every fix loop, and `finalize-review` executes them on committed content. If a
case needs the code changed to fail, it is not a case.

## Which recipe to read

Every changed path has an artifact type, from the `artifact_types` list in
`contract/manifest.yaml`. Read this protocol, then the recipe file this table
names for every artifact type among the changed paths: that protocol and those
recipes are the whole procedure, and there is nothing else to find. A type
whose row says `none` has no recipe today — attack it with this protocol
alone, and say in the report that it has none. Load `loom-code:engineering-quality`
for standards consultation on `tests` before attacking. Use the host's named
skill loader or its advertised public `SKILL.md` entry, resolved from the
active loom-code installation, not the target repository.
If consultation is incomplete, report it as a blocker, not as a completed
attack or no-program outcome.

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

Giving a type a recipe is one new file beside this one plus its own row here;
no existing recipe file is edited. Taking one away deletes its file, deletes
the test module named after that kind where it has one, and puts its row back
to `none`.

## Two parts: attack, then pin

The adversarial step runs in two parts. The first part reads the change and
attacks it, and it commits no new program: it may write and run trial cases to
make its attacks, but leaves them uncommitted, and besides its report it may
only add a `concern:` line to an existing test it names as its program. The report names
every attack point it found and what each one did. Only an attack that succeeded opens the second
part, where a program is written and committed under
`docs/loom/<change-id>/evidence/probes/` to pin what that attack exposed. A change the
first part leaves standing ends there, with its report and, when one exists,
the existing test it names as its program under How many cases.

A probe program is committed only when it is red against the change as it
stands, because a program that is green the moment it is written restates a
behaviour instead of demonstrating a defect. An attack the change survives is
still reported as an attempt, and the second part writes no new program for it.

The report states three numbers: how many attack points the first part found,
how many of them earned a program, and how many programs were committed.

## How many cases

This section is the one place that says how many cases a change may commit. A
recipe, a station, an agent contract or a README may point here; none of them
states a number of its own.

The count is a ceiling and there is no minimum. A change commits **at most
five** probe programs, whatever its artifact types are, and that ceiling has
no written-reason escape: a user who wants more programs, or wants this step
skipped, says so in plain words. The checker rule
`adversarial.proportionate` recomputes the ceiling from the committed tree.

Nothing here asks for a number of cases to be reached. Each program earns its
place by the `concern:` line it carries, which says what kind of defect it
defends against; a program that cannot name one is a program not worth
committing. An attack the change survives is still reported as an attempt;
when no attack earned a new program, the adversary names one existing
repository test that covers the change as this change's program, adding the
`concern:` line the reuse rule below describes, when such a test exists,
rather than padding a new one. When no such test exists either, the adversary
records a no-program outcome and its reason, and Build's hand-off carries it
to closing review as the `no_program` record `finalize-review` accepts in place
of any program. The ceiling counts distinct program paths across this change's
store, the programs it graduated and the programs supplied to
`finalize-review`, so re-running a path already counted adds none, while a
repository test named as this change's program is a path like any other.

Automatic discovery excludes a prerequisite only when another change's
canonical attestation, committed before this intent first appeared, validates
at its historical tree and records a passing execution of that program. The
same path, blob and file mode must persist through every relevant tree after
that evidence; an unchanged merge preserves identity, while copying, changing
or changing then restoring a program does not. Missing or invalid evidence
grants no exclusion. Existing treatment of moves and renames is unchanged.
Explicitly supplying a prerequisite to `finalize-review` still counts it in
this change's union. Attribution changes only automatic counting: branch-wide
review, required reviewers, automatic skips and full package testing retain
their existing scope, and historical evidence remains unchanged rather than
becoming this change's passing attestation.

## Reuse first, update with evidence

Before writing any probe, the adversary checks what already covers the
target: this change's programs under `docs/loom/<change-id>/evidence/probes/`
and the repository's related tests. It reuses a program that covers a case,
modifies one when a small change covers it, and writes a new probe only when
nothing covers the case. A permanent repository test that already covers a
case counts as reuse: when the adversary names it as this change's
adversarial program, it adds that test's line-start `concern:` comment
naming the defect kind it defends against in the same dispatch and commits
it, and the test otherwise stays unchanged. Its report marks
each probe `reused`, `modified` or `new`, with a one-line reason for every new
one. A stale case that is rewritten or flipped to its positive form counts as
`modified`. Each probe program stays small and reuses the repository's
existing test helpers; no harness built for one case.

When Build re-dispatches it for a widened scope or for trunk content brought
in by `sync-trunk`, the adversary updates only its own programs and fixes
nothing in the product. When a failing program caught a product defect, the
adversary keeps that program unchanged and returns a finding, and Build then
fixes the product. Every update to a program that was carried into the suite
that runs on every later change carries mutation evidence run against the
committed probe program itself: at least one mutation per kind of change the
update touches, plus one that an over-broad update would wrongly accept, such
as a generic-word substitution that a global replace with a case-insensitive
comparison lets through. A copy of the probe's logic proves nothing about that
program. One mutation restores the original behaviour the stale program
rejected, and the updated probe must turn RED on it. Each mutation must turn
the probe RED and is then reverted, and the report gives each one's command,
observed result and how the mutation was confirmed landed, as
the consulted `tests` standard §1 requires. The adversary
commits the updated probe before it makes a copy, because `git worktree add` and
`git archive` hold only committed content, and an uncommitted update takes the
edit-tool route in the working tree. The adversary
applies each mutation in a throwaway copy of the working tree, such as a
temporary `git worktree add` or a `git archive` extract, and runs the committed
probe program there unchanged, or applies and undoes the mutation with the
host's edit tool. Running the unchanged probe inside a copy of the tree still
exercises its own assertion, unlike a copy of its logic. The adversary undoes
each mutation in a worktree copy with the host's edit tool before
`git worktree remove` removes that copy, and prefers a `git archive` extract
when the copy will be left behind in a temp directory. Discard commands
(`git checkout --`, `git restore`, `git reset --hard`, `git clean`,
`git worktree remove --force`) are never used to undo a mutation, because host
guards refuse them and they can destroy uncommitted work. An update never deletes, skips or xfails
a case to make it pass.

## Recording

Build's hand-off names every committed program, and Build re-runs each one on
every fix loop. Closing review supplies them to `finalize-review`, which
executes each one and records the command, artifact, functional-content digest
and observed result in the generated attestation:

```json
{"command": "python3 -m pytest docs/loom/<change-id>/evidence/probes/test_abuse_empty_input.py",
 "artifact": "docs/loom/<change-id>/evidence/probes/test_abuse_empty_input.py"}
{"command": "python3 -m pytest tests/test_adversarial_empty_input.py",
 "artifact": "tests/test_adversarial_empty_input.py"}
```

The first entry is a probe still in this change's store; the second is the
same probe after graduation, named where the selected commit holds it.

## Probe evidence

A pytest probe's command names only its artifact: `finalize-review` refuses a
run whose pytest summary shows deselected tests, no passed test, or no
summary at all (for example `-q` stacked with a config file's `-q` into `-qq`).
A probe file that defines test functions or test classes must be recorded as
any supported Python invocation followed by `-m pytest <artifact>`, such as a
versioned interpreter (`python3.12`), an interpreter named by its full path,
or one wrapped in `uv run` or `conda run -n <env>`: `finalize-review` refuses a
bare `python3 <artifact>` run of it, because that run calls none of its tests.

For another runner, record the command in exactly one of these forms
(`<A>` = the artifact; `[w]` = an optional `npx`, `npx --yes`, `pnpm exec`,
`pnpm` or `yarn` launcher, or `bundle exec` for rspec and minitest; a runner
or launcher is recognised by its file name, so a full path such as
`/opt/homebrew/bin/go` counts as `go`; any form may start with
`env NAME=value...`, except that an assignment to a runner-configuration
variable such as `GOFLAGS`, `NODE_OPTIONS` or `PYTEST_ADDOPTS` is refused,
while an `env` option such as `env -i` makes the command one no row claims,
so it needs a reviewer confirmation):

| Runner | Accepted command |
|---|---|
| go | Single file: `go test -json [-v] [-race] [-count N] [-timeout D] [-tags T] <A>`, `<A>` ending `_test.go`. Package with sibling helpers: `go test -json [-v] [-race] -count=1 [-timeout D] [-tags T] -run '^TestName$' ./<package-dir>` (use `.` for a root package), where `TestName` is declared in committed `<A>`, Go selects `<A>` for that package, no other selected file declares the same name, and its JSON result shows that test passing. |
| unittest | `python -m unittest [-v] [-q] <A>` (pytest's python/uv/conda launchers) |
| node | `node --test --test-reporter=junit [--experimental-strip-types] <A>` |
| deno | `deno test --reporter=junit [-A] [--allow-*] <A>` |
| bun | `bun test ./<A>` |
| jest | `[w] jest --json --runTestsByPath <A>` |
| vitest | `[w] vitest run --reporter=json --outputFile=/dev/stdout <A>` |
| mocha | `[w] mocha --reporter json <A>` |
| cargo test | `cargo test [--release] [-q] --test <n>`, `<n>` resolving to `<A>` |
| nextest | `cargo nextest run [--release] [--no-tests=fail] --test <n>`, `<n>` resolving to `<A>` |
| rspec | `[w] rspec --format json <A>` |
| minitest | `[w] ruby [-I<dir>]... <A>`, `<A>` named `*_test.rb` or `test_*.rb` |
| phpunit | `phpunit <A>` (any path to `phpunit`, such as `vendor/bin/phpunit`) |

Every runner except cargo test, nextest, and Go package mode runs the probe from the change's
store. A Go package probe may be a test file that the declared Go package suite selects.
For Go package mode, use the test's exact Go identifier in `-run`: Go also
discovers names such as `Test`, `Test1`, and `TestΩ`, and permits an alias for
the `testing` import. A skipped parent does not count even if a child passes.
A cargo or nextest probe cannot remain in the store: it graduates to `tests/<n>.rs` or `tests/<n>/main.rs`
(or the `[[test]]` path Cargo.toml names; each `required-features` entry
must be listed directly in `[features] default`) through a task of the change and is
recorded at that path. Any option not shown, a test-name filter other than the exact Go package form, or a
claimed runner in another form is refused. Any other subcommand of go, deno,
bun or cargo (such as `go vet`, `deno check`, `bun build` or `cargo build`)
is a claimed runner in another form. Any other command (for example
`node X.mjs` without `--test`, `mvn ...`) is accepted only with a reviewer
confirmation that closing review obtains. The `concern:` line may use the
language's line comment (`//`).

For a reused Swift file on the standalone text route outside the change's store, the same confirmation
also carries `source_to_test: {suite, test}`, even when collection is known. The
unknown-collection admission is limited to Swift; unsupported collection
for other languages still refuses reuse. The
reviewer inspects the committed source and build membership and maps that
file to the named suite and test. Its whole-line quote must show the named
XCTest case passing, or both the named Swift Testing test and suite passing;
Swift Testing's unqualified test name must have one declaration across the
committed Swift files. This bounded format rejects display-name and
parameterized output it cannot bind. The checker checks declarations and
positive result lines; it does not parse Swift or prove build membership.
An unsupported collector is unknown, while supported collection errors and
confirmed non-membership still refuse the artifact. A zero-test summary
from another framework does not override these positive result lines.

## Native evidence and hand-off

For completed Xcode bundles, hand off the native-result declaration
`{"command":"native-xcresult","artifact":"<committed Swift source>",
"native_result":{"bundle":"<xcresult path>","target":"<target>","test_id":"<nodeIdentifier>"}}`
and committed build/run provenance for independent `native_run` confirmation.
This route checks pinned structured outcomes and target-qualified identity;
it needs no source_to_test or global method-name uniqueness. The reviewer
independently inspects committed build/run provenance. Native known negatives,
unknown formats and incomplete results cannot fall back to text confirmation.

- Record every attempt that failed to break anything, for every artifact
  type — that is what makes the attempts an eval rather than an anecdote.
- Executable `command` must be re-runnable by someone else in a clean tree;
  `native-xcresult` instead declares ingestion of a completed bundle and starts no test.
- Every probe program carries a `concern:` line among its first lines, naming
  in free text the kind of defect it defends against. The checker rule
  `adversarial.proportionate` refuses a program without one.
- `artifact` is where the case now lives. That is the path the program holds
  in the commit `finalize-review` selects, which stays its store path until it
  graduates. Put probes under
  `docs/loom/<change-id>/evidence/probes/` — that path is the `evidence`
  artifact type. Promote a
  probe into the repo's real test suite only through a plan task. A graduated
  probe is named at its suite path, such as
  `loom-code/tests/test_adversarial_empty_input.py`; `finalize-review`
  accepts exactly these two homes and counts either against the cap and the
  `concern:` line.
- Anything the adversary found that matters
  becomes a `finding` with an anchor and a fix. A finding that only a loom agent or
  user deliberately defeating one of loom's own internal rules (a budget, a
  cap, a check) could trigger is rated `nit` and so recorded as a known
  limitation; a finding reachable by untrusted input, including a deliberate
  attacker, or without that intent keeps its severity. Build fixes every fatal or
  important finding before hand-off and lists any left unresolved in its
  hand-off, and closing review passes those into the `findings` input of `finalize-review`.
