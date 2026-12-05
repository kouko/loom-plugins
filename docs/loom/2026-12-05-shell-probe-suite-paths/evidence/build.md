# Build evidence

## Post-acceptance trunk conflict

The maintainer authorized merging PR #205. The canonical land command exited 1
without merging: `BLOCK land.merge: PR #205 is DIRTY`. All registered CI checks
still passed. The fetched trunk had advanced to PR #204, which releases
loom-workflow 5.32.0. Three-way diagnostics identified only the adjacent plugin
version rows in root README.md as conflicting. The source fix and tests had no
conflict.

The defect class is overlapping independent release metadata. The search
covered all three-way conflict sections and both release-version sections in
README.md; this was the sole conflict instance. Build task W3-01 preserves both
loom-code 3.97.1 and loom-workflow 5.32.0. It merges trunk without rewriting the
published branch, preserves upstream files, and leaves requirements unchanged.
This is the second functional-content digest of the same bounded review episode;
the existing reviewers will verify the fix delta after renewed package and
adversarial executions. Existing maintainer acceptance and merge authorization
are retained; they do not replace renewed machine verification.

## Trunk synchronization

The installed `loom-python --repair sync-trunk` exited 0 and reported:

```text
sync-trunk: rebased fix-tool-issue onto origin/main (75fcdafb54928091a6205911872a42373c573c8a); HEAD is now f2a67bae14da5d244787bb2c691c50c140179091.
sync-trunk: the branch's commit ids changed -- re-pin any commit-sha reference recorded on this branch (for example a plan's intent: line).
sync-trunk: content changed -- re-run the package suite and adversarial programs before dispatching reviewers.
```

The observed tool behavior was a rebase, although the loaded station guidance
describes merging. No separate history operation was issued. Trunk added only
a source-reference correction in an unrelated memory entry. The plan's intent
reference was refreshed to the rewritten intent commit. Subsequent adversarial
and package verification use the synchronized content.

## W1-01 — Shell inventory path identity

Consulted the installed implementer contract and engineering-quality baseline,
including the tests, code-design and docs standards, before editing.

Hypothesis: `suite_collection` compares a repository-relative artifact with an
absolute inventory token as strings. Changing only the inventory token from a
relative path to the same absolute path should turn membership from true to false.
The regression cases exercise that difference in ordinary checkouts and checkouts
with spaces, and through the real `finalize-review` subprocess fixture.

### RED (before production changes)

Command:
`python3 -m pytest -q loom-code/tests/test_probe_shell_suite_collection.py`

Result: exit 1; **3 failed, 4 passed in 2.60s**.

- `test_shell_relative_absolute[repo-absolute]`: `(False, '')` instead of `(True, '')`.
- `test_shell_relative_absolute[checkout with spaces-absolute]`: same mismatch.
- `test_finalize_absolute_shell[absolute-listed]`: exit 1, `BLOCK finalize.adversarial`,
  stating that the artifact must be in the probe store or a program the package suite runs.
- Relative inventory, unlisted/alias/local/missing/outside membership and unlisted
  finalization controls passed.

The locked isolated command could not run in this environment:
`uv run --isolated --no-project --with-requirements requirements-package-tests.lock python -m pytest -q loom-code/tests/test_probe_shell_suite_collection.py`
failed to write the default uv cache. Retrying with
`UV_CACHE_DIR=/private/tmp/loom-shell-probe-uv` reached a PyPI DNS failure for
`mdurl`. The available `python3` environment supplied pytest; no dependencies were installed.

### Implementation and scope

Shell tokens and artifacts are compared as normalized absolute lexical paths,
with an explicit repository containment check. Paths are not resolved through
symlinks, so an arbitrary symlink alias does not gain membership. The existing
file-existence check remains. Pytest, Cargo, Go, runner-launcher and execution
command policies are unchanged; shell contents are not parsed.

### GREEN

Command:
`python3 -m pytest -q loom-code/tests/test_probe_shell_suite_collection.py loom-code/tests/test_probe_artifact_path_escape.py loom-code/tests/test_probe_language_suite_collection.py loom-code/tests/test_probe_pytest_summary.py`

Result: exit 0; **48 passed in 25.61s**. This includes the three original RED cases.

Final added assertions also check an absolute artifact spelling against the same
listed file and reject an outside artifact even when the outside file itself is
listed. Follow-up focused results are recorded below.

Command:
`python3 -m pytest -q loom-code/tests/test_probe_shell_suite_collection.py loom-code/tests/test_probe_pytest_config_added_file.py loom-code/tests/test_selection_finalize.py -k 'shell or collect or suite'`

Result: exit 0; **23 passed, 47 deselected in 25.30s**. All seven final shell
cases passed, alongside existing collection and finalization cases.
`git diff --check` also passed. Refactor review found no duplication or abstraction
that warranted expanding the six-line production change.

Self-review checked the evidence's names, counts, obligation words, cross-references
and missing sentences against the commands and final diff. Net test lines: +73.
No release metadata or commits were changed by W1-01.
