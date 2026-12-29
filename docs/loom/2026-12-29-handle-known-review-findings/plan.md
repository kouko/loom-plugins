# Handle known review findings before merge — plan
intent: 2026-12-29-handle-known-review-findings@327b127f8134dcf060198f44db5533c0504a536b
charter: 1.1

## Current State Evidence
- Forward: `loom_checker/command_handlers/finalize.py::_verdict_problems` accepts PASS_WITH_NOTES with one important finding and asks nothing further.
- Reverse: `refusal.md` maps every finalize refusal to a next step; a new refusal needs an entry there.
- Error: `lenses.md` says older defects do not block, yet `reviewers.py::_strictness_required` still blocks one filed as `fatal`.
- Data: the acceptance report is publication-only, so editing it after review keeps the functional digest.
- Boundary: verdict rows are copied unchanged from reviewers, and the report is in the user's language without file paths.
- Decisions: `acceptance.md` sends late dismissals to the PR body (#244, #256); replaced, because the report is what the user reads.

## Task DAG
Wave 1 adds the refusal, then the guidance that names it. Wave 2 bumps the release.

**W1-01 Refuse a passing verdict whose important finding has no recorded reason**  after: none  acceptance: 1, 5
- Files: `loom-code/scripts/loom_checker/command_handlers/finalize.py`, `loom-code/scripts/loom_checker.py`, `loom-code/tests/test_verdict_content.py`, `loom-code/tests/test_loom_attestation.py`
- Test: A1 positive: `important-with-reason-in-report-finalizes`; negative: `important-without-reason-refused`; boundary: `reason-absent-from-report-refused`. A5 positive: `important-with-reason-in-report-finalizes`; negative: `fatal-or-two-important-refused-despite-reason`.
- Risk: agent-decided: input map `unfixed` (reviewer to reason); the reason appears verbatim in the committed report; no report means refused. Entry: `finalize-review`. Preserves strictness cases in `test_verdict_content.py`; lone-important cases move to `make_reported_repo`.

**W1-02 Give every finding a destination in the review guidance**  after: W1-01  acceptance: 2, 3, 4
- Files: `loom-code/skills/closing-review/SKILL.md`, `loom-code/skills/closing-review/references/`, `loom-code/agents/reviewer.md`, `loom-code/agents/acceptance-tester.md`, `loom-code/skills/ship/references/draft.md`, `loom-code/tests/test_acceptance_test_report_shape.py`, `loom-code/tests/test_reviewer_mechanical_evidence.py`
- Test: A2 positive: `reproduced-malfunction-at-least-important`; negative: `never-nit`. A3 positive: `report-has-older-defects-section`; negative: `older-defect-not-a-finding`. A4 positive: `round-batches-all-reviewers`; negative: `nit-not-fixed-in-round`.
- Risk: agent-decided: a reproduced malfunction is never `nit`, so W1-01 covers it; older defects go in one `notes` bullet, not `findings`. Existing pinned phrases preserved.

**W2-01 Bump loom-code to 3.137.0**  after: W1-02  acceptance: 1
- Files: `loom-code/.claude-plugin/plugin.json`, `loom-code/CHANGELOG.md`, `loom-code/README.md`, `loom-code/README.ja.md`, `loom-code/README.zh-TW.md`, `README.md`, `loom-code/tests/test_write_plan_station_text.py`
- Test: A1 positive: `release-metadata-synced`; negative: `stale-version-rejected`.
- Risk: agent-decided minor bump; derived manifests through `scripts/sync_codex_manifests.py --all`. Open PR #289 bumps the same files, so a trunk sync may conflict.

## Simplicity check
- An `unfixed` map from reviewer to reason instead of rows with anchors — taken
- One destination for reasons, refusing a lone important when no report exists — taken
- Adding the new rules to `lenses.md` in place without reordering — declined: the user asked about reordering the touched text, and the section already mixes levels, counts and exceptions

## Questions asked
① — what — 確認人選要採用「全部 reviewer 同時確認」，並照以上內容開始嗎？

## Risks
1. user-decided — after a fix all reviewers confirm at the same time; the checker keeps requiring the latest content, because skipping one reviewer saves almost no time.
2. user-decided — a defect older than the change does not block but must reach the user in the acceptance report.
3. W1-02 reorders only `lenses.md` "Severity and verdict" (origin, severity, merge and count, verdict, unchecked claims) and collapses `acceptance.md`'s dismissal branch; every other rule keeps its meaning, compared one by one.
4. With no acceptance report, `acceptance.md` has older defects told to the user in the conversation.
5. The checker proves a reason is present in the report, not that it is a good one; the user judges it there.
6. user-decided — second-vendor selection-confirmed: gemini
7. user-decided — the checker looks for the reason in the report's raw text; a reason hidden in a comment or code block passes, because judging what the reader sees refused visible reasons.
