# Simplify loom-code logic and wording — plan
intent: 2026-12-22-simplify-loom-code-logic-and-wording@564196e6
charter: 1.1

## Current State Evidence
- Forward: station `SKILL.md` files link only their own `references/`; the plugin-level `loom-code/references/{dispatch-profile,antigravity-tools,opencode-tools,cli-results}.md` have no skill reader, only README links and test fixtures.
- Reverse: `tests/test_skill_capability_boundaries.py`, `loom-code/tests/test_adversary_routing.py` and `loom-code/tests/test_ship_risk_section_agent_decided_door.py` compare whole duplicated files, so each narrowed copy needs its comparison narrowed too.
- Error: `loom-code/skills/closing-review/references/refusal.md` sends a mistyped probe command to Build and another review round although the functional digest is unchanged.
- Data: `loom-code/hooks/hooks-codex.json` with a missing checker exits 0 for `git push`; `codex-first-contact.md` says every such command is blocked (executed 2026-12-22).
- Boundary: `loom-code/scripts/loom_checker/attestation.py` `adversarial_route` rejects malformed commands; `loom-code/scripts/dispatch_profile.py` returns `ordinary` when proven evidence is omitted.

## Task DAG

**W1-01 Delete unread plugin guides, tighten station copies**  after: none  acceptance: 2, 7
- Files: loom-code/references/*.md, loom-code/skills/*/references/dispatch-profile.md, loom-code/skills/*/references/antigravity-tools.md, loom-code/skills/*/references/opencode-tools.md, README.md, loom-code/README*.md, loom-code/tests/*.py, tests/test_skill_capability_boundaries.py
- Test: A2 positive: existing isolated-install and link cases; negative: one-time grep, no link to a deleted guide. A7 positive: resolver keeps trust_boundary with one fact missing; boundary: one-time grep, no `atomic host fallback`.
- Risk: agent-decided — tests reading root originals move to write-plan's copy; `loom-code/tests/test_dispatch_profile_contract.py` and `test_agy_tool_mapping.py` coverage preserved.

**W1-02 Closing review states rules once, corrects typed commands**  after: W1-01  acceptance: 4, 9
- Files: loom-code/skills/closing-review/SKILL.md, loom-code/skills/closing-review/references/*.md, loom-code/agents/reviewer.md, loom-code/agents/acceptance-tester.md, loom-code/tests/*.py, tests/fixtures/station-obligations/closing-review/*
- Test: A4 positive: existing Swift evidence case; negative: existing adversarial_route rejection cases. A9 positive: one-time finalize rerun, corrected command, same digest; negative: one-time failing probe still refused.
- Risk: user-decided — Acceptance 9. Same committed program; form comes from Build. `loom-code/tests/test_adversary_routing.py` narrows: byte equality goes, native-xcresult check stays. Keep the lens rule against commands that never run their artifact.

**W1-03 Planning states rules once and fixes the Codex guide**  after: W1-01  acceptance: 6, 8
- Files: loom-code/skills/write-plan/SKILL.md, loom-code/skills/write-plan/references/{confirm-intent.md;second-vendor.md;self-written-spec.md;codex-first-contact.md;plan-simplicity.md}, loom-code/tests/*.py, tests/fixtures/station-obligations/write-plan/*
- Test: A6 positive: one-time hook run with a missing checker; negative: no blocking claim. A8 positive: existing question-rule and second-vendor cases; boundary: consent ranges have no diff.
- Risk: agent-decided — final `intake` replaces both `plan` runs, equal on six plans. Keep the opt-in question wording; `one-way-door.md` has no diff. `test_one_way_door_question_rule.py` coverage preserved.

**W2-01 Build states adversarial rules once**  after: W1-02  acceptance: 5
- Files: loom-code/skills/build/SKILL.md, loom-code/skills/build/references/adversarial.md, loom-code/agents/adversary.md, loom-code/tests/*.py, tests/fixtures/station-obligations/build/*
- Test: A5 positive: existing test_adversary_protocol.py and test_probe_attribution.py; negative: deletion map has no row without a carrier.
- Risk: agent-decided — keep the full accepted-command list and the discard-command ban; `test_build_mechanical_checks.py`, `test_adversary_protocol.py` coverage preserved.

**W2-02 Ship keeps five classes; support skills trimmed**  after: W1-03  acceptance: 3, 5
- Files: loom-code/skills/ship/SKILL.md, loom-code/skills/ship/references/one-way-door.md, loom-code/skills/ship/references/open.md, loom-code/skills/ship/references/draft.md, loom-code/skills/engineering-research/SKILL.md, loom-code/skills/maintain/SKILL.md, loom-code/tests/*.py, tests/fixtures/station-obligations/ship/*
- Test: A3 positive: class section equals write-plan's; negative: a changed class fails. A5 positive: existing blocked-publish cases; boundary: every open-pr refusal executed.
- Risk: agent-decided — `test_ship_risk_section_agent_decided_door.py` narrows to the class section. `land.md` and `close-out.md` have no diff.

**W3-01 Release 3.111.0**  after: W2-01, W2-02  acceptance: 1, 10
- Files: loom-code/.claude-plugin/plugin.json, loom-code/CHANGELOG.md, loom-code/README*.md, README.md, loom-code/tests/test_write_plan_station_text.py
- Test: A1 positive: one-time word total at most 54000; negative: no added skill file. A10 positive: package suite; boundary: existing release-metadata case.
- Risk: agent-decided — minor bump because station guidance changes; the sync script writes derived manifests. Root README overlaps the loom-workflow change, so `sync-trunk` runs before review.

**W4-01 Restore rule scopes the cuts changed; graduate the probe**  after: W3-01  acceptance: 5, 8
- Files: loom-code/skills/**/*.md, loom-code/agents/*.md, loom-code/tests/test_graduation_spares_named_repository_test.py, loom-code/tests/*.py, docs/loom/2026-12-22-simplify-loom-code-logic-and-wording/evidence/deletion-map.md
- Test: A5 positive: test_graduation_named_repository_test_is_spared; negative: test_matcher_synthetic_examples_separated. A8 positive: every changed rule re-compared with base; boundary: rules with a closed scope.
- Risk: agent-decided — the adversary's program moves unchanged into `loom-code/tests/` because it caught a defect. Word total stays at most 54000.

## Simplicity check
- leave write-plan's one-way-door.md untouched; only ship's copy shrinks, with its test — taken
- name Build as the source of the accepted command form instead of keeping a second table — taken
- delete the runner-evidence byte-equality assertion, since Build's Swift text also shrinks — taken
- show Acceptance 9 by one-time executions, no permanent test — taken
- keep the lens clause against commands that never run their artifact — taken
- leave the three agent files untouched — declined: the user approved those wording cuts at decision point ①

## Questions asked
① — what — 這是你要的嗎？
① — what — 你要哪一種？（1. 照建議：目前的範圍，加上「填錯指令直接更正」；2. 只做目前的範圍；3. 先不改，盤點整個流程）（答：照建議做，檢查沒問題就合併）

## Risks
1. A deleted rule may look script-carried yet hold for one event only; every such row in the deletion map needs an executed case per branch.
2. user-decided — this change's own merge: 「照建議做，檢查沒問題就合併」 (2026-12-22). Stop when any check, review or Acceptance line does not pass.
3. The complete suite must not overlap another conversation's run, no commit may land while it runs, and `agy` is never executed.
4. One Codex review with gpt-6.3-astra at high effort, requested by the maintainer: 「用 codex review 一次吧」. A failed run is not retried without asking.

user-decided — second-vendor selection-confirmed: codex
