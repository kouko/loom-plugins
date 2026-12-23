# Restructure write-plan by step — plan
intent: 2026-12-23-restructure-write-plan@c2d51c505
charter: 1.1

## Current State Evidence
- Forward: `loom-code/skills/write-plan/SKILL.md` puts 1,000 words of setup, skips, vocabulary and policies before "Step 1".
- Reverse: `loom-code/skills/build/SKILL.md` consumes the plan; `scripts/controlled_role_dogfood.py` `CONTRACTS` cuts excerpts at "Simplicity check", "After both checks pass" and "Step 6".
- Error: `loom-code/skills/write-plan/SKILL.md` "Planning policies" makes every run read `references/second-vendor.md` whole, 1,773 words covering three settings.
- Data: a confirmed run under `suggest` reads 6,015 words: entry 2,494, station summary 318, second-vendor 1,773, docs-lint 88, plan template 326, simplicity check 145, dispatch profile 871.
- Boundary: `loom-code/tests/test_probe_existing_change_branch.py`, `test_probe_spec_exists_product_gate.py`, `test_adversarial_product_one_way_door_without_spec.py` and `test_adversarial_no_reask_pin_flipped_polarity.py` freeze sentences where they stand.

## Task DAG

### Wave 1 — restructure and release

**W1-01 Entry in step order, second-vendor settings read separately**  after: none  acceptance: 1, 2, 3, 4, 5, 6, 7
- Files: loom-code/skills/write-plan/, loom-code/tests/, docs/loom/2026-12-23-restructure-write-plan/evidence/rule-map.md, loom-code/.claude-plugin/plugin.json, loom-code/CHANGELOG.md, loom-code/README files, README.md, derived manifests
- Test: A1 positive: suggest-read-under-4512; negative: summary-still-required. A2 positive: setting-routes-one-file; negative: no-send-without-consent. A3 positive: gate-in-entry; negative: unconfirmed-stops. A4 positive: plan-check-passes; negative: bad-plan-refused. A5 positive: absent-design-interview; negative: installed-hands-off. A6 positive: total-fewer; negative: no-added-question. A7 positive: every-rule-mapped; negative: unmapped-listed.
- Risk: agent-decided: A6 and A7 use one-off evidence, not permanent tests. Existing cases in `test_write_plan_*.py` are preserved, following moved text. Minor bump comes last, at the next free number.

## Simplicity check
- Keep `references/second-vendor.md` as the shared core and move only the suggest, ask and fixed sections to setting files — taken
- Point to the shipped `contract/templates/KICKOFF-DEFAULTS.md` instead of embedding a copy — taken
- Prove total-fewer and every-rule-mapped by one-off evidence, no permanent tests — taken
- Fold the release into W1-01 — taken

## Questions asked
① — what — 這是你要的嗎？

## Risks
1. A rule can disappear while text moves; `evidence/rule-map.md` maps every old rule to its new place, and the adversary checks it against the base text.
2. An agent may miss an on-demand reference when it applies; acceptance testing runs the three settings and the loom-code-only case with fresh agents.
3. Close-out: the confirmation message said 「對」 means merging once review and checks pass; the user answered 「對」, a request to carry this change through its merge.
4. Another branch changes build and closing-review and may merge first; sync main, then rerun the checks. Complete suites must not run at the same time.
5. agent-decided: rare branch states and skipped steps move to on-demand references; the entry keeps their triggers and prohibitions, and copies shared between stations stay byte-identical.
6. Guidance, scripts and tests together must shrink in lines; added tests need at least as many lines removed.
