# Tighten reviewer blocking rules and supply locked test prefix — plan
intent: 2026-12-29-tighten-reviewer-blocking-rules@2bddc854a21b0597817926d2f6dbb69c68703d5b
spec: docs/loom/2026-12-29-tighten-reviewer-blocking-rules/spec.md@552decd
charter: 1.1

## Task DAG
Wave 0 updates the review policy prose and tests, then updates `reviewers.py` and `reviewer.md`; Wave 1 bumps `loom-code` release metadata.

**W0-01 Clarify lenses.md blocking/severity rules and reviewer-dispatch locked test prefix**  after: none  acceptance: 1, 2, 4
- Files: `loom-code/skills/closing-review/references/lenses.md`, `loom-code/skills/closing-review/references/reviewer-dispatch.md`, `loom-code/tests/test_reviewer_mechanical_evidence.py`, `loom-code/tests/test_architecture_doc_consumers.py`
- Test: A1 positive: `opaque-routes-malformed-retry`; negative: `no-auto-send-back`. A2 positive: `consequence-split-and-dedup`; boundary: `initial-diff-only-scope`. A4 positive: `locked-prefix-changed-tests`; negative: `no-full-suite-in-packet`.
- Risk: REQ-1/2/4; preserves `"at least \`important\`"` for `test_architecture_doc_consumers.py` and extraction phrases for `controlled_role_dogfood.py`.

**W0-02 Require non-nit finding for NEEDS_REVISION in reviewers.py and reviewer.md**  after: W0-01  acceptance: 3
- Files: `loom-code/scripts/loom_checker/reviewers.py`, `loom-code/agents/reviewer.md`, `loom-code/tests/test_verdict_content.py`, `loom-code/tests/test_reviewer_mechanical_evidence.py`
- Test: A3 positive: `non-nit-backs-needs-revision`; negative: `empty-or-nit-only-rejected`; boundary: `pass-with-notes-no-findings-allowed`.
- Risk: REQ-3; preserves existing `PASS_WITH_NOTES` tests in `test_verdict_content.py` while rejecting unsupported `NEEDS_REVISION` dimension or overall verdicts.

**W1-01 Bump loom-code release metadata to 3.136.0**  after: W0-02  acceptance: 1
- Files: `loom-code/.claude-plugin/plugin.json`, `loom-code/CHANGELOG.md`, `loom-code/README.md`, `loom-code/README.ja.md`, `loom-code/README.zh-TW.md`, `README.md`, `loom-code/tests/test_write_plan_station_text.py`
- Test: A1 positive: `release-metadata-synced`; negative: `stale-version-rejected`.
- Risk: REQ-1; agent-decided minor bump (`3.135.0` -> `3.136.0`) synchronized via `scripts/sync_codex_manifests.py --all`.

## Simplicity check
- none found

## Questions asked
① — what — 這樣符合你的意思、可以開始嗎？

## Risks
1. user-decided — keep existing `>= 1 fatal` / `>= 2 important` thresholds and `reviewer-count` policy (default 2 with existing exceptions).
2. user-decided — adopt the reshaped minimal end state (non-`nit` backing findings, initial-diff-only base comparison); defer `dispatch_profile.py` precedence to a separate change.
3. Existing tests checking prose patterns in `lenses.md`, `reviewer.md`, and `reviewer-dispatch.md` (`test_architecture_doc_consumers.py`, `test_reviewer_mechanical_evidence.py`, `controlled_role_dogfood.py`) must remain green.
4. user-decided — second-vendor selection-confirmed: openai
