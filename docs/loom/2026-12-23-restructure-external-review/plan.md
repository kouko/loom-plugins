# Put external-review in execution order and state shared outside-run rules once — plan
intent: 2026-12-23-restructure-external-review@386a277bb
charter: 1.1

## Current State Evidence
- Forward: `loom-code/skills/external-review/SKILL.md` "Before discovery" mixes authorization, record shape, re-evaluation and same-turn rules; `--check-consent` appears only later, in "Execute".
- Reverse: `loom-code/skills/closing-review/SKILL.md` gate `review.external-dispatch` routes to `references/external-dispatch.md`; second-opinion and write-plan invoke external-review by name only.
- Error: `loom-code/skills/closing-review/references/external-dispatch.md` "Disclose and authorize" and "Continue in the same turn" restate external-review; `loom-workflow/tests/second-opinion/test_second_opinion_readmes.py` requires that copy.
- Data: words at 2fab64041: entry 1311, external-dispatch 1213, sum 2524; agy 281, claude 261, codex 41; all five 3107. Twenty percent less is 2019.
- Boundary: `docs/loom/intent/2026-12-14-skill-capability-boundaries.md` allows collaboration through public entries only; `loom-workflow/skills/second-opinion` keeps its own copy and stays unedited.

## Task DAG

### Wave 1 — guide

**W1-01 Reorder external-review and remove its restatement from closing-review**  after: none  acceptance: 1, 2, 3, 4, 5
- Files: loom-code/skills/external-review/SKILL.md, loom-code/skills/closing-review/references/external-dispatch.md
- Test: A1 positive: steps-in-order; negative: record-check-after-discovery. A2 positive: entry-read-before-disclosure; negative: shared-rule-restated. A3 positive: pair-under-2019; boundary: total-below-3107. A4 positive: conditions-kept; negative: rule-lost. A5 positive: clear-request; negative: cancelled-request.
- Risk: agent-decided: surviving rules keep their wording. `test_second_opinion_readmes.py` narrows: closing-review leaves three copy-forcing checks; both other surfaces stay. `test_external_review.py` is preserved: keep `## Execute`. No new pin.

### Wave 2 — release

**W2-01 Release loom-code 3.121.0 and loom-workflow 5.43.1**  after: W1-01  acceptance: 3
- Files: loom-code/.claude-plugin/plugin.json and loom-workflow/.claude-plugin/plugin.json, both CHANGELOG.md, loom-code/README*.md, loom-workflow/README*.md, README.md, loom-code/tests/test_write_plan_station_text.py, loom-workflow/tests/scripts/test_release_metadata.py, derived manifests
- Test: A3 positive: release-metadata-synchronized; negative: stale-version-rejected.
- Risk: agent-decided: loom-code minor because station guidance changes, loom-workflow patch because only its test changes; a repository release rule, not proof of Acceptance 3; derived manifests come from `scripts/sync_codex_manifests.py --all`.

## Simplicity check
- Leave `loom-code/tests/test_external_review.py` unedited — taken
- Retire the closing-review half of the copy-forcing checks instead of keeping a second copy of the rules — taken

## Questions asked
① — what — 這是你要的嗎？

## Risks
1. A rule can be lost. Every removed sentence must map to a surviving sentence with the same conditions; reviewers and acceptance testing compare against 2fab64041.
2. Rules found only in external-dispatch must survive: Codex sandbox approval, fixed settings confirmed at the intent decision point, and the one-retry limit.
3. Also only there: check the record before the first outside call; correct a failing field only to what the user said; host denial is an authorization blocker, never a login diagnosis.
4. Acceptance testing uses simulated CLIs and written walkthroughs. No real outside review runs and no data leaves the machine, so a real review's success stays unproven.
5. user-decided — total words must fall and no rule is added, so moving text alone is insufficient.
6. Prose is checked by review, acceptance testing and word counts, following `docs/loom/intent/2026-09-27-prose-evidence-class.md`, rather than by new literal-sentence tests.
7. `test_second_opinion_readmes.py` holds a kept adversarial case and fails after W1-01 on its closing-review checks. Only the adversary may narrow it, at the end of Build.
8. user-decided — second-opinion is outside this change; it keeps its own complete copy because the plugins install separately.
