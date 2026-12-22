# Restructure capture-intent by step — plan
intent: 2026-12-22-trim-capture-intent@8873cebd0
charter: 1.1

## Current State Evidence
- Forward: `loom-design/skills/capture-intent/SKILL.md` "Step 4" holds 1659 of 3275 words: message content, question rules, record keeping, confirmation, commit and branch handling.
- Reverse: `loom-design/skills/write-spec/SKILL.md` defers to this skill's branch rule by name; `loom-code/skills/write-plan/references/confirm-intent.md` is a separate copy for hosts without loom-design.
- Error: `loom-design/skills/capture-intent/SKILL.md` "On yes" carries every branch exception, although most runs start on the trunk.
- Data: an engineering run reads 5027 words: `SKILL.md`, station summary, `loom-design/skills/capture-intent/references/interview.md` 1052, confirmation template, intent template.
- Boundary: `loom-code/tests/test_adversarial_product_one_way_door_without_spec.py`, `test_probe_existing_change_branch.py` and `test_capture_intent_complexity_check.py` freeze `SKILL.md` text; `test_adversarial_idea_offer_returning_brief.py` freezes `## New idea` in `interview.md`.

## Task DAG

### Wave 1 — restructure

**W1-01 One entry in step order, exceptions read on demand**  after: none  acceptance: 1, 2, 3, 4, 5, 6, 7
- Files: loom-design/skills/capture-intent/SKILL.md, loom-design/skills/capture-intent/README.md, loom-design/skills/capture-intent/references/, loom-design/tests/spec/test_capture_intent_contract.py, docs/loom/2026-12-22-trim-capture-intent/evidence/rule-map.md
- Test: A1 positive: engineering-read-under-3518; negative: summary-still-required. A2 positive: product-routes-to-product-rules; negative: engineering-route-omits-product-bank. A3 positive: one-message; negative: no-confirm-without-answer. A4 positive: intent-check-passes; negative: missing-needs-design-refused. A5 positive: exception-routes-to-branch-rules; negative: no-commit-on-unrelated-branch. A6 positive: total-words-fewer; negative: no-added-question. A7 positive: every-rule-mapped; negative: unmapped-rule-listed.
- Risk: agent-decided: field rules live once in the entry; `templates/intent.md` is a shared copy. Two new references: product rules, branch recovery; branch prohibitions and `## New idea` stay. No loom-code file changes. `test_capture_intent_contract.py` coverage preserved.

### Wave 2 — release

**W2-01 Release loom-design 2.33.0**  after: W1-01  acceptance: 6
- Files: loom-design/.claude-plugin/plugin.json, loom-design/CHANGELOG.md, loom-design/README.md, loom-design/README.ja.md, loom-design/README.zh-TW.md, README.md, loom-design/tests/spec/test_capture_intent_contract.py, derived manifests
- Test: A6 positive: release-metadata-synchronized; negative: stale-version-rejected.
- Risk: agent-decided: minor bump because station guidance changes; derived manifests come from `scripts/sync_codex_manifests.py --all`.

## Simplicity check
- Keep the file layout and only delete repeated sentences — declined: the maintainer chose the restructure over deletion only
- Share one confirmation procedure with write-plan — declined: plugins cannot read each other's files at run time
- One product reference instead of separate files for questions, value case and principles — taken

## Questions asked
① — what — 這是你要的嗎？
① — what — 要用重構版，還是只刪字？

## Risks
1. A rule can disappear while text moves; `evidence/rule-map.md` maps every old rule to its new place, and the adversary checks it against the base text.
2. An agent may skip the product or branch reference when it applies; acceptance testing runs both cases with fresh agents.
3. Close-out: the confirmation message said 「對」 means merging once checks pass; the user answered 「對，用重構版」, a request to carry this change through its merge.
4. Another workspace changes loom-code and may merge first; sync main, then rerun the checks. Its complete suite must not run at the same time as this one.
