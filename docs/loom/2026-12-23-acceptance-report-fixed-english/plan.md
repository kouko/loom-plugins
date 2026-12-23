# Name the acceptance report words that stay English — plan
intent: 2026-12-23-acceptance-report-fixed-english@09ee40c44
charter: 1.1

## Current State Evidence
- Forward: `loom-code/skills/closing-review/references/acceptance-test-report.md` lines 8-10 ask for the user's language and exempt only technical terms.
- Reverse: `loom-code/agents/acceptance-tester.md` "What you write" says the report itself stays in the user's language, with no exception.
- Error: `loom-code/scripts/loom_checker/rule_checks/commit_identity.py` `report_tested_commit` returns None for a translated line; finalize blocks with `intake.commit-identity`.
- Data: `loom-code/scripts/loom_checker/rule_checks/evidence_coverage.py` `VERDICTS` accepts the four English verdicts only (any case); other cells are unreadable.
- Boundary: headings, table headers and Re-run cells are not parsed, so they stay in the user's language.

## Task DAG

### Wave 0

**W0-01 Name the fixed English in the template and the tester contract**  after: none  acceptance: 1, 2, 3
- Files: loom-code/skills/closing-review/references/acceptance-test-report.md, loom-code/agents/acceptance-tester.md, loom-code/tests/test_acceptance_test_report_shape.py
- Test: A1 positive: fixed-english-named; negative: contract-without-exception. A2 positive: fresh-agent-zh-and-ja-trials; negative: unreadable-verdict-blocked. A3 positive: existing-checker-tests-pass; boundary: empty-checker-diff.
- Risk: agent-decided — the template owns the word list and says the Verdict cell holds only the English word; the contract points to it. Existing shape tests keep their coverage.

**W0-02 Close out: roadmap and loom-code release**  after: W0-01  acceptance: 4
- Files: docs/loom/ROADMAP.md, loom-code/.claude-plugin/plugin.json, derived manifests, loom-code/CHANGELOG.md, three loom-code READMEs, README.md, loom-code/tests/test_write_plan_station_text.py
- Test: A4 positive: item-gone; negative: riding-fixes-still-listed. Both read from the file; the existing release-metadata test covers the version.
- Risk: agent-decided — minor bump because station guidance changes; the open external-review change holds 3.121.0, so take the next free version.

## Simplicity check
- Add only the A1 prose test; prove A2 by fresh-agent trials and A3 by existing tests plus an empty checker diff — taken
- Merge the roadmap edit and the release into one close-out task — taken

## Questions asked
none — the intent needed no question before the decision point ① restatement.

## Risks
1. A prose rule cannot force compliance; acceptance testing uses fresh agents without a reminder, in Chinese and Japanese.
2. The open external-review change edits the same release files; sync with main before review and renumber if needed.
