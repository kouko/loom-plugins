# W1-01 TDD evidence

## Scope and diagnosis

Defect class: overbroad protected-trunk merge refusal. The dispatch's bounded
search covered the current intent and plan, `push.py`, the main hook tests,
and host adapters. One shared `_git_on_main` refusal covered every merge;
adapters delegate to that public hook. No host-specific production change
was needed. Standards consultation read the installed 3.98.0 Build,
implementer, engineering-quality baseline, and its tests, code-design and docs
dependencies in full.

## RED before production edits

Command:

```sh
python3 -m pytest -q loom-code/tests/test_main_branch_hook.py -k remote
```

Observed: **5 failed, 59 deselected** (26.89 s), exit 1. The first main/master
cases called the existing subprocess `_hook`, invoking `loom_checker.py push
--hook`; `git merge --ff-only upstream/main` returned 2 and the existing
protected-branch refusal instead of the expected 0. Both preservation cases
also failed at this public-hook permission check before any Git merge executed.
This reproduced the refusal, rather than an import or fixture failure.

## GREEN and refactor

The minimum exception lives beside the existing protection decision. It requires
explicit `--ff-only`, optionally `--no-edit`, exactly one short or fully qualified
corresponding remote-trunk reference, unambiguous Git DWIM ref resolution, and a
configured standard wildcard or exact corresponding-trunk fetch mapping.
Custom mappings and unrecognized Git global context overrides are conservatively
refused. Existing `-C` directory handling and `-c core.pager=...` are retained.
The hook reads metadata; Git performs and validates the actual merge.

After the first implementation, the full main-hook test file passed:

```sh
PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 python3 -m pytest -q loom-code/tests/test_main_branch_hook.py
```

Observed: **64 passed** (11.97 s). Refactoring kept the exception in one private
predicate, preserving the shared host entry. Extended existing adapter cases,
added the remapped-fetch rejection and obstructing-file boundary, and corrected
the two stale protection docstrings. No existing case was removed or weakened.

```sh
PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 python3 -m pytest -q loom-code/tests/test_main_branch_hook.py loom-code/tests/test_agy_adapter.py loom-code/tests/test_opencode_loader.py
```

Observed: **126 passed** (42.37 s). A final main-hook-only run after the last
option-boundary edit passed **65 cases** (12.59 s). `git diff --check` passed.
The tests confirm the hook leaves HEAD untouched, actual fast-forward preserves
tracked and untracked edits, and Git rejects divergence or an obstructing
untracked file without discarding work. The existing feature, opt-out, protected
mutation and host-adapter cases remain present.

## Environment and limits

The isolated locked command `uv run --isolated --with-requirements
requirements-package-tests.lock python -m pytest ...` could not write the default
host uv cache. Retrying with `UV_CACHE_DIR=/tmp/loom-main-sync-uv` failed fetching
`git-filter-repo` because DNS to pypi.org was unavailable. Verification therefore
used the existing Python environment without installing dependencies; plugin
autoload was disabled for focused runs. The root agent owns locked-environment
and full package verification, release metadata, adversarial checks and commits.
No full package suite, release edits, or commits were performed by W1.

Net test lines added: **68** across the three existing test files. The evidence
file is the only output outside the plan's production/test file list, explicitly
requested by the dispatch. Custom fetch mappings outside the accepted standard
or exact trunk mapping are intentionally unsupported by this bounded exception.
