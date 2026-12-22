Build's hand-off gives each command in its accepted form; `finalize-review`
refuses a `.py` or `.sh` artifact in any other form. Obtain a reviewer
confirmation when:

- the artifact is not `.py` or `.sh`, and its command, `native-xcresult` aside,
  neither executes it directly nor is a listed runner (go, deno, bun, cargo, jest, vitest, mocha,
  rspec or phpunit with any subcommand; unittest; `node --test`; `ruby` on a
  `*_test.rb` or `test_*.rb` file); any `env` before direct execution, or an
  `env` option such as `env -i` before a runner, makes it such a command;
- a listed runner's output is unreadable to the checker; or
- the artifact is a Swift file outside the change's store, reused on the text route.

A listed runner outside its accepted form, or whose readable result shows no
passing test of the artifact, is refused; a confirmation cannot stand in for it.

For that reused Swift file, the confirmation also carries
`source_to_test: {suite, test}`, even when collection is known. The reviewer
inspects the committed source and build membership, which the checker does not
prove, and maps the file to the named suite and test. Its whole-line quote must
show the named XCTest case passing, or both the named Swift Testing test and
suite passing. An unqualified Swift Testing name must have one declaration
across the committed Swift files; display-name and parameterized output is
refused. A zero-test summary from another framework does not override these
positive lines.

Before preparing the round's packets, run once at HEAD each adversarial
program or reused test that uses a listed runner or meets a case above, writing its
combined output to a temporary directory outside the repository. Hand the
reviewers those output paths together with the commit they ran at, HEAD (the
packet's `review_target_sha`); a returned confirmation's `reviewed_sha` names
that commit, never the packet's diff base.
