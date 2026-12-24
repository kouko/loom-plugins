# Remove the outside-review consent record and treat a fixed CLI as standing authorization — plan
intent: 2026-12-24-remove-external-review-consent-record@a81e169ca
charter: 1.1

## Current State Evidence
- Forward: `loom-code/scripts/external_review.py` `main` requires `--consent-record`; `discover`, `check_consent` and `execute` refuse through `_consent_problem`.
- Reverse: `loom-code/skills/external-review/SKILL.md`, `closing-review/references/external-dispatch.md`, `write-plan/references/second-vendor*.md`, capture-intent `references/second-vendor.md` and `loom-workflow/skills/second-opinion` describe the record.
- Error: `external-dispatch.md` "Validate the result", the `review.external-dispatch` gate and `_claude_failure_action` require new authorization for a retry.
- Data: `second-vendor-fixed.md` rejects a fixed choice without recorded consent. Guidance baseline: 7254 words at 92a9bd1bc, Risk 8 names the files.
- Boundary: `loom-code/scripts/loom_checker/reviewers.py` imports only `EFFORTS`, `claude_model_matches` and `provider_family`; receipts and result validation stay unchanged.

## Task DAG

### Wave 1 — runner and guidance

**W1-01 Run outside reviews without a consent record**  after: none  acceptance: 4
- Files: loom-code/scripts/external_review.py (entry: `main`, `discover`, `execute`), loom-code/tests/test_external_review.py, docs/loom/evidence/mechanisms.yaml
- Test: A4 positive: list-and-review-without-record; negative: unusable-profile-launches-nothing, removed-flags-rejected.
- Risk: agent-decided: delete record parameters, flags and `check_consent`; keep profile, root and family refusals. `test_external_review.py` narrows only for record rules and failure advice. The mechanism registry points to a surviving refusal test.

**W1-02 Rewrite external-review and closing-review for direct execution**  after: W1-01  acceptance: 1, 2, 5, 6, 7
- Files: loom-code/skills/external-review/SKILL.md, loom-code/skills/external-review/README.md, loom-code/skills/external-review/references/*.md, loom-code/skills/closing-review/SKILL.md, loom-code/skills/closing-review/references/external-dispatch.md, loom-code/tests/test_review_convergence_contract.py, loom-code/tests/test_external_review_agy.py, loom-code/tests/test_external_review.py
- Test: A1 positive: fixed-runs; negative: no-question. A2 positive: named-runs; negative: no-second-question. A5 positive: brief-notice; negative: no-wait. A6 positive: one-retry; negative: no-third-run. A7 positive: replaced-choice-used; negative: cancelled-not-sent.
- Risk: agent-decided: external-review alone states the retry: failed runs and malformed output, never cancellation or host refusal; rapid-refill diagnostics first. Gate markers stay. The three tests narrow only for reauthorization and record wording.

**W1-03 Align second-vendor setting rules**  after: W1-02  acceptance: 1, 3
- Files: loom-code/skills/write-plan/references/second-vendor.md, loom-code/skills/write-plan/references/second-vendor-fixed.md, loom-code/skills/write-plan/references/second-vendor-ask.md, loom-code/skills/write-plan/references/second-vendor-record.md, loom-design/skills/capture-intent/references/second-vendor.md, loom-design/skills/capture-intent/SKILL.md
- Test: A1 positive: fixed-authorizes; negative: no-intent-question. A3 positive: suggest-notice-only; negative: no-discovery-without-choice.
- Risk: agent-decided: delete repeated disclosure and dispatch text; keep question conditions. `second_vendor_policy.py` and `second-vendor-suggest.md` stay unchanged. `test_write_plan_second_vendor.py` loses only its record assertion, by the adversary.

**W1-04 Align second-opinion with direct execution**  after: W1-02  acceptance: 8
- Files: loom-workflow/skills/second-opinion/SKILL.md, loom-workflow/skills/second-opinion/references/executor-detection.md, loom-workflow/skills/second-opinion/README*.md, loom-workflow/skills/second-opinion/references/audit.md, loom-workflow/skills/second-opinion/test-prompts.json, loom-workflow/tests/scripts/test_second_opinion_compaction.py
- Test: A8 positive: total-below-7254; negative: record-text-absent.
- Risk: agent-decided: delete `executor-detection.md` and repeated execution rules; outside runs always go through external-review. `test_second_opinion_compaction.py` narrows only for those; modes, cost, independence and report rules stay.

### Wave 2 — release

**W2-01 Release loom-code 3.125.0, loom-workflow 5.44.0 and loom-design 2.36.0**  after: W1-03, W1-04  acceptance: 8
- Files: three .claude-plugin/plugin.json files, three CHANGELOG.md files, three plugins' README*.md, README.md, loom-code/tests/test_write_plan_station_text.py, loom-design/tests/spec/test_capture_intent_contract.py, loom-workflow/tests/scripts/test_release_metadata.py, derived manifests
- Test: A8 positive: release-metadata-synchronized; negative: stale-version-rejected.
- Risk: agent-decided: minor for all three because station guidance changes. CHANGELOG states that repositories with a fixed CLI now send without asking and that `--consent-record` is gone.

## Simplicity check
- Delete second-opinion's `executor-detection.md` and its repeated execution rules — taken
- State the retry rule once, in external-review — taken
- Delete repeated disclosure and record text in the second-vendor files — taken

## Questions asked
① — what — **你要的是哪一種？** A（建議）：repo 設定一次，或當次指定工具，就直接傳。 B：所有 repo 預設都直接傳，不需要設定。
① — what — 要照 A 做嗎？如果要，這個 repo 要固定用哪個工具，還是維持 `suggest`？
① — consequence — 這是你要的嗎？

## Risks
1. user-decided — option A: a fixed CLI in the repository, or a tool named for this change, authorizes sending; no repository sends by default.
2. user-decided — this repository's `second-vendor` stays `suggest`.
3. user-decided — accepted consequence: repositories already set to a fixed CLI send to that vendor without asking after updating, and transmitted material cannot be recalled.
4. user-decided — accepted consequence: the runner no longer refuses an agent that starts without a choice; only guidance limits it.
5. Tests with a `# concern:` line that pass a record or require its wording break. Only the adversary narrows them, at the end of Build; `test_second_opinion_readmes.py` and `test_closing_review_recovery_rules.py` are included.
6. Refusal cases for cancelled, replaced or excluded executors in `test_excluded_executor_no_egress.py` lose their mechanism; Acceptance 7 is then shown by walkthroughs, not code.
7. Acceptance testing uses fake CLIs and written walkthroughs. No material leaves this machine, so a real outside review's success stays unproven.
8. Counted: external-review SKILL and references, external-dispatch, `second-vendor*.md`, capture-intent second-vendor, second-opinion SKILL and executor-detection. READMEs and closing-review SKILL must not grow. W2-01 takes the final count.
9. Outside-root access, quota use, host-refusal, independence and secret-exclusion rules must survive the deletions.
10. Prose is checked by review, acceptance testing and word counts, following `docs/loom/intent/2026-09-27-prose-evidence-class.md`; no new literal-sentence tests.
