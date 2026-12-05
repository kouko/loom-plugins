# Shell probe suite paths — plan
intent: 2026-12-05-shell-probe-suite-paths@f6ecf13fe
charter: 1.1

## Current State Evidence
- Forward: `loom-code/scripts/loom_checker/probes.py::suite_collection` compares normalized command tokens against a repository-relative artifact.
- Reverse: `scripts/run_package_tests.py::loom_family_commands` emits absolute shell script paths from the repository inventory.
- Error: `loom-code/scripts/loom_checker/probes.py::suite_collection` returns false for the same shell script when its inventory token is absolute; temporary-repository reproduction confirmed.
- Data: `file-preview/tests/test-file-preview-unit.sh` directly runs Node unit files; shell-content dependency inference is not part of suite membership.
- Boundary: `loom-code/tests/test_probe_artifact_path_escape.py` rejects artifacts escaping the repository; existing collection tests preserve pytest filters and local-test exclusions.

## Task DAG

### Wave 1

**W1-01 Recognize repository-contained shell inventory paths** after: none acceptance: 1, 2, 3
- Files: loom-code/scripts/loom_checker/probes.py (entry: suite_collection), loom-code/tests/test_probe_shell_suite_collection.py
- Test: A1 positive: shell_relative_absolute; boundary: checkout_spaces. A2 positive: listed_shell; negative: unlisted_external. A3 positive: finalize_absolute_shell; negative: finalize_unlisted_shell. New cases detect absolute shell inventory rejection; reuse test_probe_artifact_path_escape.py and test_probe_pytest_summary.py.
- Risk: agent-decided — compare repository-contained lexical paths, preserving pytest collection and artifact restrictions. Existing test_probe_language_suite_collection.py and test_probe_artifact_path_escape.py coverage is preserved; do not infer shell dependencies or widen symlink aliases.

### Wave 2

**W2-01 Record lesson and release patch** after: W1-01 acceptance: 1, 2, 3
- Files: docs/loom/memory/, loom-code/.claude-plugin/plugin.json, loom-code/CHANGELOG.md, loom-code/README*.md, README.md, loom-code/tests/test_write_plan_station_text.py, generated manifests
- Test: A1 positive: shell_relative_absolute; boundary: checkout_spaces. A2 positive: listed_shell; negative: unlisted_external. A3 positive: finalize_absolute_shell; negative: finalize_unlisted_shell. Reuse W1-01 cases; run release metadata synchronization and complete package suite.
- Risk: agent-decided — patch release because this corrects internal implementation without changing station guidance, fields, rules or contract manifests. Record the inventory path lesson before finalization.

### Wave 3

**W3-01 Preserve both release versions when merging trunk** after: W2-01 acceptance: 1, 2, 3
- Files: README.md, docs/loom/2026-12-05-shell-probe-suite-paths/evidence/build.md
- Test: A1 positive: shell_relative_absolute; boundary: checkout_spaces. A2 positive: listed_shell; negative: unlisted_external. A3 positive: finalize_absolute_shell; negative: finalize_unlisted_shell. Reuse existing cases and both plugins' release metadata checks; rerun complete package suite.
- Risk: agent-decided — merge origin/main without rewriting published history; preserve loom-code 3.97.1 and upstream loom-workflow 5.32.0 in adjacent README rows. No implementation or requirements change.

## Simplicity check
- none found

## Questions asked
① — what — 這是否就是你要的修正？

## Risks
1. agent-decided — retain the runner inventory as authority; normalize path identity at the consumer instead of changing every inventory producer. No shell-content parsing or arbitrary Node collection.
2. user-decided — use the existing fix-tool-issue worktree and branch; the user explicitly selected it during resume.
3. agent-decided — no architecture document exists; preserve the current module boundary and public signature.
4. agent-decided — PR #204 changed adjacent README release metadata after review. Preserve its content; renewed verification replaces the old digest's delivery evidence, while the original RED and unchanged implementation tests remain applicable.
