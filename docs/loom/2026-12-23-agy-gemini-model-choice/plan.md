# Default agy reviews to Carbon, Neon or Helium by risk — plan
intent: 2026-12-23-agy-gemini-model-choice@03388fedc
charter: 1.1

## Current State Evidence
- Forward: `loom-code/skills/external-review/references/agy.md` paragraph 3 says "select one listed model"; no series or tier is named.
- Reverse: `loom-code/skills/external-review/SKILL.md` "Before discovery" makes the caller read `agy.md` in full before consent.
- Error: `loom-code/scripts/external_review.py` `execute` rejects unlisted slugs; nothing compares a slug's effort suffix with `--effort`.
- Data: `agy models` on 1.6.3 lists `gemini-4-carbon-high`, `gemini-4-neon-xhigh`, `gemini-helium-low`; Helium has no `4`, Carbon no `xhigh`.
- Boundary: `loom-code/tests/test_external_review_agy.py` pins five literals in `agy.md`; none concerns model choice.

## Task DAG

### Wave 1 — guidance and release

**W1-01 Choose the agy model by review risk and release 3.119.0**  acceptance: 1, 2, 3, 4
- Files: loom-code/skills/external-review/references/agy.md, loom-code/tests/test_external_review_agy.py, loom-code/tests/test_write_plan_station_text.py, loom-code/**/plugin.json, loom-code/package.json, loom-code/README*.md, loom-code/CHANGELOG.md, README.md
- Test: A1 positive: three_series_with_risk; negative: excluded_defaults. A2 positive: live_list_choice; boundary: helium_without_4. A3 positive: suffix_equals_effort; negative: carbon_xhigh. A4 positive: user_named_model; boundary: same_family_named.
- Risk: agent-decided — name series, not full slugs, so a new list needs no edit. `test_external_review_agy.py` coverage is preserved and widened. Minor version, because station guidance changes.

## Simplicity check
- Keep case ids as acceptance-test scenarios and only extend the existing field tuple, no new test function — taken
- One short passage with one suffix-matching rule, without an exclusion list or a per-series effort table — taken

## Questions asked
① — what — 這樣可以嗎？

## Risks
1. user-decided — tier by review risk: high risk Carbon, ordinary Neon, small and low risk Helium (2026-12-23).
2. A future series rename makes the guidance stale; the agent then finds no listed match and must report it, not guess.
3. Open change `2026-12-23-restructure-dispatch-profile` may also release loom-code; take the next free version when syncing with main.
