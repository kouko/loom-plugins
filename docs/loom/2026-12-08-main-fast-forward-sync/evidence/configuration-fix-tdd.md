# Configured merge semantics — Build fix evidence

Defect class: Git configuration overrides bounded synchronization semantics.
The root's bounded search covered the complete changed guard/help/header,
tests, three README protection paragraphs, changelog, plan and evidence.
It found one shared `_remote_trunk_sync` inherited-option blind spot and
documentation assuming Git alone guarantees obstruction refusal. Independent
acceptance reported implicit autostash advancing HEAD before a conflict, and
branch merge options turning the operation into a squash. Its original report
and programs were left untouched.

## Test-first reproduction

Before production edits, the existing unsafe-source/option test was extended
with nonempty branch merge options. Command:

```sh
PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 python3 -m pytest -q loom-code/tests/test_main_branch_hook.py -k unsafe_sources
```

Observed RED: **1 failed, 64 deselected**, exit 1 (1.98 s). The public
`push --hook` returned 0 with `branch.main.mergeoptions=--squash`, expected 2.
A separate small case covered enabled autostash with staged content:

```sh
PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 python3 -m pytest -q loom-code/tests/test_main_branch_hook.py -k implicit_autostash
```

Observed RED: **1 failed, 65 deselected**, exit 1 (0.50 s). The public hook
returned 0 instead of 2 with `merge.autostash=true` and a staged tracked file.

## Minimal fix and verification

The shared exception now refuses nonempty inherited branch merge options rather
than parsing another option language. It accepts explicit `--no-autostash`, and
requires it when autostash is enabled and tracked/index changes are present.
The tracked-only porcelain status query uses `--no-optional-locks` to avoid
index refresh writes. No stash, reset or merge runs in the hook. Clean and
untracked-only checkouts keep the original Viewfinder command form.

The existing preservation test now explicitly enables autostash and uses
`--no-autostash`. All previous divergence/untracked obstruction boundaries
remain, with a tracked obstruction added. It confirms actual Git refusal
preserves HEAD, file contents and an empty stash list.

Initial GREEN: **67 passed** (14.83 s) for the complete main-hook file.
This supersedes the unconditional Git-safety assumption in `w1-tdd.md`;
the original RED observations there remain valid for the original defect.
Final focused verification across the main hook, both host adapter test files
and release/station test file passed **171 cases** (43.69 s). The final
main/master positive case, explicitly enabling autostash with an untracked
file, passed **2 cases** (1.37 s) using the original command form.
`git diff --check` passed. Net regression test lines added in this fix: **24**.

## Grounding

- [git-merge](https://git-scm.com/docs/git-merge): configuration documents inherited branch merge options and `merge.autostash`; explicit `--no-autostash` overrides automatic stashing. The same source warns that applying the temporary stash can conflict after a successful merge.
- [git-status](https://git-scm.com/docs/git-status): porcelain output and `--untracked-files=no` distinguish tracked/index changes; BACKGROUND REFRESH recommends `--no-optional-locks` to avoid index writes.
- Local `git merge -h` confirmed support for `--[no-]autostash` (exit 129 is Git's usage-help result).

Suggested commit message: `fix(loom-code): constrain inherited trunk merge options`.
Its body should name the defect class above and the bounded guard/help/header,
test, README, changelog, plan and evidence search sites.
