# Adversarial evidence

Attack points tried: 6. Attacks that succeeded: 0. New programs committed: 0.
Existing repository programs reused: 1.

Target: `f669f1a8908f21fc657326427329251cb605bc1e` against
`75fcdafb54928091a6205911872a42373c573c8a`.

Read the intent, plan, changed production code and related tests independently.
Consulted the installed adversary protocol, code recipe and public
engineering-quality `tests` standard. Intent, plan, docs, memory and evidence
have no artifact-specific recipe. No mutation/fuzz configuration was found
for this changed module; executable boundary attacks were used.

## Attempts

Each attempt called the real `suite_collection` entry with a temporary runner
that declared the indicated shell token. None replaced the collection seam.

| Attack | Input | Expected and observed |
|---|---|---|
| Non-ASCII and spaces | Absolute shell path in a Unicode checkout containing spaces | Listed relative artifact accepted |
| Redundant path segments | Absolute inventory token containing `tests/../tests`, artifact beginning `./` | Same lexical path accepted |
| Prefix collision | Absolute token and artifact in a sibling named with the checkout prefix | Rejected |
| Parent traversal | Outside token with artifact using `../` | Rejected |
| Symlink alias | Inventory names a symlink while artifact names its target | Rejected |
| Missing absolute token | Both inventory and artifact name a missing file | Rejected |

The six exploratory trials ran successfully through
`python3 /tmp/loom_shell_path_attacks.py`. That temporary trial script is not
committed, so this command is an observed local run rather than a clean-tree
reproduction declaration. No green trial program is added to the tree.

A later check of a generated report-command transcription was blocked by DCG
twice and was not executed. The first check requested a shell subprocess;
the second used tokenized arguments without a shell. Both received this
verbatim diagnostic:

```text
Command blocked by PreToolUse hook: BLOCKED by dcg
Reason: Embedded shell command blocked: POSIX command substitution could not be parsed without shell-grammar recovery (python3 inline script)
Rule: heredoc.posix:substitution-unverified
```

The transcription and its reproduction claim have been removed. Neither
blocked check is counted as an attack run or passing verification. The
adversary stopped after the second block; no further execution of that
transcription was attempted.

## Retained program and verification

Reused `loom-code/tests/test_probe_shell_suite_collection.py`, adding only its
line-start `concern:` comment. This existing program covers relative/absolute
inventory spellings, checkout spaces, unlisted/missing/external/local files,
symlink aliases, and actual finalize-review acceptance/rejection. No new
RED program was earned. No product code or test assertions were changed.

```sh
python3 -m pytest loom-code/tests/test_probe_shell_suite_collection.py loom-code/tests/test_probe_artifact_path_escape.py loom-code/tests/test_probe_language_suite_collection.py loom-code/tests/test_probe_pytest_summary.py
```

Observed: **48 passed in 28.02s**. Includes the 7 cases in the reused artifact.
The permanent adversarial declaration is:

```yaml
command: python3 -m pytest loom-code/tests/test_probe_shell_suite_collection.py
artifact: loom-code/tests/test_probe_shell_suite_collection.py
```

Findings: none. These attempts do not prove absence of defects; full package
verification and document reconciliation remain with the owning workflow.
