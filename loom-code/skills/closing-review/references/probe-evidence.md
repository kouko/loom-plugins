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
