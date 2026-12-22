Build's hand-off gives each command in its accepted form; `finalize-review`
refuses a listed runner, or a `.py` or `.sh` artifact, in any other form. Obtain
a reviewer confirmation when:

- the artifact is not `.py` or `.sh`, and its command neither executes it
  directly nor is a listed runner (go, unittest, `node --test`, deno, bun, jest,
  vitest, mocha, cargo test, nextest, rspec, minitest, phpunit); any `env` before
  direct execution, or an `env` option such as `env -i` before a runner, makes it
  such a command;
- a listed runner's output is unreadable to the checker; or
- the artifact is a Swift file outside the change's store, reused on the text route.

A listed runner's readable result with no passing test of the artifact is
refused; a confirmation cannot stand in for it.

For that reused Swift file, the confirmation also carries
`source_to_test: {suite, test}`, even when collection is known. The reviewer
inspects the committed source and build membership, which the checker does not
prove, and maps the file to the named suite and test. Its whole-line quote must
show the named XCTest case passing, or both the named Swift Testing test and
suite passing. An unqualified Swift Testing name must have one declaration
across the committed Swift files; display-name and parameterized output is
refused. A zero-test summary from another framework does not override these
positive lines.
