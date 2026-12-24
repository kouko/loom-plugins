# Retire two tools without a caller — plan
intent: 2026-12-24-retire-uncalled-tools@d92cef838
charter: 1.1

## Current State Evidence
- Forward: `loom-code/scripts/rehearse_probes.py` "NESTED_ENV" and `loom-code/scripts/coldread_role_split.py` "run_once" are imported only by their own ten test files.
- Reverse: `docs/loom/memory/pre-branch-end-ci-rehearsal-uses-full-history-without-a-local-main.md` "What matches CI" tells people to run the rehearsal tool.
- Error: `loom-code/scripts/claude_reviewer.py` "_argv" cites `run_once` for why the prompt goes on stdin.
- Data: the two tools have 981 lines and their test files 2,974; no real run was found in the local session records.
- Boundary: `loom-code/scripts/repo_files.py` "does not tell those cases apart" names the rehearsal tool; its functions stay.

## Task DAG

### Wave 1 — removal

**W1-01 Remove both tools, their tests and code references**  acceptance: 1, 2, 4
- Files: loom-code/scripts/coldread_role_split.py, loom-code/scripts/rehearse_probes.py, loom-code/scripts/claude_reviewer.py, loom-code/scripts/repo_files.py, loom-code/tests/test_*coldread*.py, loom-code/tests/test_*rehears*.py, loom-code/tests/test_adversary_protocol.py
- Test: A1 positive: no_live_reference; negative: import_fails. A2 positive: tool_only_deleted; negative: other_subject_kept. A4 positive: only_listed_files; boundary: docstrings_only.
- Risk: agent-decided — one short kept test covers the adversary's scope; the README checks go, because they guard only explanation and history. A1 to A4 are one-off checks kept as evidence. Coverage of the tools ends.

**W1-02 Point the lessons at the manual steps**  acceptance: 3
- Files: docs/loom/memory/pre-branch-end-ci-rehearsal-uses-full-history-without-a-local-main.md, docs/loom/memory/a-probe-that-runs-the-probe-suite-in-a-clone-needs-a-nesting-marker-or-it-recurses.md, docs/loom/memory/a-graduated-probe-that-clones-the-repo-asserts-the-subprocess-exit-code.md, docs/loom/memory/index.md
- Test: A3 positive: manual_steps_run; boundary: no_local_main.
- Risk: agent-decided — three lessons are shortened, not rewritten; the manual steps gain the missing removal of the local trunk ref.

### Wave 2 — release

**W2-01 Release loom-code**  after: W1-01, W1-02  acceptance: 5, 6
- Files: README.md, loom-code/**/plugin.json, loom-code/package.json, loom-code/README*.md, loom-code/CHANGELOG.md, loom-code/tests/test_write_plan_station_text.py
- Test: A5 positive: lines_down; boundary: counted_against_trunk. A6 positive: complete_suite; boundary: live_agy.
- Risk: agent-decided — minor version, because shipped scripts are removed.

## Simplicity check
- Keep only the adversary's scope rule, as one short test without helper or old evidence — taken
- Edit three lessons and regenerate the index instead of touching the whole lesson store — taken
- Check removal, references and the manual steps once and record them, without permanent tests — taken
- Delete both README checks without a new home and record why — taken

## Questions asked
① — what — 要淘汰 C 批的兩支工具嗎？

## Risks
1. user-decided — retire both tools with their tests; the cost is fetching them from git history when needed again (2026-12-24).
2. user-decided — merge without asking again when acceptance, reviews and CI all pass; stop and report when any Acceptance line fails; no outside review (2026-12-24).
3. The local session records do not prove that nobody ran the tools elsewhere.
4. Both tools can be restored from git history.
