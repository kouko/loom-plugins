# Runner commands

Record the command in exactly one of these forms. `<A>` is the artifact. `[w]` is
an optional `npx`, `npx --yes`, `pnpm exec`, `pnpm` or `yarn` launcher, or
`bundle exec` for rspec and minitest. A runner or launcher is recognised by its
file name, so `/opt/homebrew/bin/go` counts as `go`.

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

- Refused: any option not shown, a test-name filter other than the exact Go
  package form, a listed runner in another form, and any other subcommand of go,
  deno, bun or cargo, such as `go vet` or `cargo build`.
- Any other command, such as `node X.mjs` without `--test` or `mvn ...`, needs a
  reviewer confirmation, which closing review obtains.
- Any form above may start with `env NAME=value...`. Assigning a
  runner-configuration variable such as `GOFLAGS`, `NODE_OPTIONS` or
  `PYTEST_ADDOPTS` is refused. An `env` option such as `env -i` is refused for a
  `.py` or `.sh` artifact and otherwise needs a reviewer confirmation.
- In the Go package form, `-run` takes the test's exact Go identifier. Go also
  discovers names such as `Test`, `Test1` and `TestΩ`, and permits an alias for
  the `testing` import. A skipped parent does not count even if a child passes.
- The `concern:` line may use the language's line comment (`//`).

## Where the file goes

- A cargo or nextest case never goes in the store. Put it straight at
  `tests/<n>.rs` or `tests/<n>/main.rs`, or at the `[[test]]` path Cargo.toml
  names. List each `required-features` entry directly in `[features] default`.
- For every other runner, a suite path is accepted only when `finalize-review`
  can confirm that the declared suite collects the file. It refuses an
  unsupported collector (Swift excepted), a collection error and a file the suite
  does not collect; put the case in the change's store then.
