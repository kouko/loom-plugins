# Stale pre-execution context — review C1 fix

Defect class: stale pre-execution Git context across recognized shell sequences.
Review round 1 found one shared walker discarding leading assignments and
ignoring earlier commands before permitting synchronization from current
metadata. The root's bounded search covered every changed guard, help, header,
test, README, changelog, plan and evidence file; host adapters delegate to the
same walker. No acceptance report or independent program was edited.

## RED before production edits

Extended the existing public-hook unsafe-input case with environment overrides,
preceding configuration/export/ref changes and explicit fetch remapping. Ran:

```sh
PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 python3 -m pytest -q loom-code/tests/test_main_branch_hook.py -k unsafe_sources
```

Observed **1 failed, 66 deselected** (2.43 s): all ten initially listed unsafe
prefixes returned permission instead of exit 2. The first was the
GIT_CONFIG_COUNT/KEY/VALUE assignment form; the same batch included preceding
`git config branch.main.mergeoptions --squash`, export, update-ref, symbolic-ref
and explicit fetch remapping. Nothing executed those shell command strings;
the test supplied them to the real `push --hook` entry.

The initial conservative fix passed **67 main-hook cases** (15.83 s).
A follow-up boundary first reproduced the option-shaped configured remote:
`remote.--all.url` plus a canonical `remote.--all.fetch` made `git fetch --all`
look like a literal remote fetch. The same focused command failed **1 case,
67 deselected** (1.50 s) before rejecting remote tokens starting with `-`.

## Bounded fix

One monotonic context flag makes synchronization ineligible after any leading
assignment, redirection, or prior command other than recognized `cd` or literal
`git fetch <configured-remote>`. The fetch must have no options/refspecs and
only the standard wildcard mapping into that remote's own namespace. The hook
does not execute, infer or emulate arbitrary shell side effects. The safe
original fetch-then-merge pipeline and effective `cd` / `git -C` remain covered.

All assignments are conservatively excluded from the synchronization exception,
including `FOO=1`; there is no variable-name blacklist or test-shaped inert
allowlist. Feature operations and an already configured explicit opt-out retain
their behavior, including assignment-prefixed merges. Other preceding commands
must be split into separate tool calls so their resulting metadata is checked.
This bounds the new exception; unsupported wrappers remain unsupported.

The ordinary configured-remote and wildcard fetch interfaces are grounded in
[Git fetch: configured remote-tracking branches](https://git-scm.com/docs/git-fetch).
No new shell or Git mutation interface is executed by the hook.

## Verification

The four changed focused test files passed **172 cases** (45.07 s) before the
final option-shaped-remote boundary. The final complete main-hook run passed
**68 cases** (16.28 s), including that boundary. `git diff --check` passed. Net test
lines added for C1: **22**. Existing independent acceptance/adversarial files
remain untouched; full package tests and commits belong to the root agent.

The new boundary supersedes any earlier evidence suggesting arbitrary compound
commands or assignment-prefixed synchronization can use the exception. Prior
RED/GREEN counts remain historical observations of those earlier targets.
Help, three README translations, CHANGELOG, walker docstring and plan risks now
state the conservative boundary. Re-read those edits for dropped sentences,
numbers, names, changed obligations and cross-references.

Suggested commit: `fix(loom-code): invalidate stale synchronization context`.
Body: name the defect class and the bounded guard/help/header/test/README/
changelog/plan/evidence search sites above, including the single shared walker
and delegating host adapters.
