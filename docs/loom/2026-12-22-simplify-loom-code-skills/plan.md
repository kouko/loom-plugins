# Simplify loom-code skill text — plan
intent: 2026-12-22-simplify-loom-code-skills@2d530d9f
charter: 1.1

## Current State Evidence
- Forward: `loom-code/skills/{write-plan,build,closing-review}/SKILL.md` link `references/dispatch-profile.md`; agents then feed `loom-code/scripts/dispatch_profile.py`, whose `HIGH_TRIGGERS` and `MECHANICAL_FIELDS` the prose never lists.
- Reverse: `tests/test_skill_capability_boundaries.py::test_station_copies_and_distinct_procedures` and `loom-code/tests/test_write_plan_station_text.py::test_planning_owns_local_guides_and_templates` require the copies to match.
- Error: prose wording as `failure_trigger` returns `no-legal-escalation`; `{"mechanical": true}` exits 2 (both executed on 2026-12-22).
- Data: `loom-code/contract/manifest.yaml` declares version 2.3.1, shipped with the skill that requires 2.1; the check cannot fail in a matched install.
- Boundary: `loom-code/skills/closing-review/references/reviewer-dispatch.md` already owns the `reviewer-count` failure rules; `cli-results.md` adds the literal command and protocol detail `checked_readonly.py` enforces.

## Task DAG

**W1-01 Dispatch profile keeps inputs, drops computed routing**  after: none  acceptance: 1, 2, 3
- Files: loom-code/references/dispatch-profile.md, loom-code/skills/write-plan/references/dispatch-profile.md, loom-code/skills/build/references/dispatch-profile.md, loom-code/skills/closing-review/references/dispatch-profile.md, loom-code/tests/test_dispatch_profile_contract.py
- Test: A1 positive: existing copy-identity cases; negative: one-time diff evidence, computed ladder gone. A2 positive: documented_values_equal_resolver_constants; negative: a_missing_value_is_detected. A3 positive: existing test_dispatch_profile_resolver.py; boundary: script has no diff.
- Risk: agent-decided — edit in place, no split file. Keep predicates, atomic apply, feedback events, gate marker, and input rules the script cannot infer (`conforming`, `effective_profile`, evidence honesty); `test_dispatch_profile_resolver.py` coverage preserved.

**W1-02 Closing review stops loading the CLI guide**  after: none  acceptance: 5, 6
- Files: loom-code/skills/closing-review/SKILL.md, loom-code/skills/closing-review/references/reviewer-dispatch.md, loom-code/skills/closing-review/references/cli-results.md, loom-code/skills/closing-review/references/acceptance-test-report.md, tests/test_skill_capability_boundaries.py, loom-code/tests/test_loom_runtime_skill_commands.py
- Test: A5 positive: reviewer_count_command_is_in_its_procedure; negative: existing checked_readonly invalid-output cases. A6 positive: existing test_acceptance_test_report_shape.py; negative: one-time grep evidence, no Gate-only.
- Risk: agent-decided — delete the unread copy. `tests/test_skill_capability_boundaries.py` narrows by one deleted copy; failure rules stay in reviewer-dispatch.

**W1-03 Planning drops its self version check**  after: W1-02  acceptance: 4
- Files: loom-code/skills/write-plan/SKILL.md, loom-code/skills/write-plan/references/codex-first-contact.md, loom-code/skills/write-plan/references/cli-results.md, loom-code/tests/test_loom_runtime_skill_commands.py, loom-code/tests/test_write_plan_station_text.py, loom-code/tests/test_legacy_contract_removed.py
- Test: A4 positive: existing contract CLI and Codex trust-gate cases; negative: one-time grep evidence, no skill requests it.
- Risk: agent-decided — delete the unread `cli-results.md` copy; drop `test_loom_runtime_skill_commands.py` and `test_legacy_contract_removed.py` cases pinning deleted text. Command coverage in `test_loom_checker_cli.py` is preserved.

**W1-04 Ship drops command and hook internals**  after: none  acceptance: 7
- Files: loom-code/skills/ship/references/ci.md, loom-code/skills/ship/references/delivery.md, loom-code/tests/test_ship_station_text.py
- Test: A7 positive: existing test_ship_routes_operations_separately; boundary: one-time word-count evidence.
- Risk: agent-decided — keep repair flow, no scheduler, observation never authorizes, `delivery` command, unconfirmed is not done, OpenCode/Antigravity limit; `loom-code/tests/test_loom_publish.py` still covers polling.

**W2-01 Guide, READMEs and release 3.110.0**  after: W1-01, W1-02, W1-03, W1-04  acceptance: 8, 9, 10
- Files: loom-code/references/cli-results.md, loom-code/README.md, loom-code/README.ja.md, loom-code/README.zh-TW.md, README.md, loom-code/CHANGELOG.md, loom-code/.claude-plugin/plugin.json, loom-code/tests/test_write_plan_station_text.py
- Test: A8 positive: one-time word total below 67018; negative: no added skill file. A9 positive: one-time README read, one station consumer; negative: no planning claim. A10 positive: package suite; boundary: existing release-metadata case.
- Risk: agent-decided — minor bump because station guidance changes; the sync script writes the derived manifests. Root README overlaps the git-memory branch; `sync-trunk` runs before review.

## Simplicity check
- run absence and word-count checks once as evidence instead of permanent tests — taken
- delete write-plan's unread CLI guide copy and the then-vacuous consumer test outright — taken

## Questions asked
① — what — 這是你要的嗎？（使用者先問：簡化的方式是？可以刪掉舊 branch 嗎？這是基於新模型夠聰明的前提嗎？得到說明後答：對；隨後補充：檢查沒問題就合併）

## Risks
1. A fresh agent reading only the shorter dispatch profile must still build accepted input; acceptance testing has one do so, not only text pins.
2. user-decided — this change's own merge: 「檢查沒問題就合併」 (2026-12-22). Stop when any check, review or Acceptance line does not pass.
3. The complete suite must not overlap the git-memory conversation's run; check for a running suite first, and never execute `agy`.
4. agent-decided — no outside reviewer unless the maintainer opts in before Closing Review.
