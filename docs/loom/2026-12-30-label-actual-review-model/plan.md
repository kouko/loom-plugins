# Label the model that actually ran each review — plan
intent: 2026-12-30-label-actual-review-model@ab686ddbe86bbacb004541e74a72744b2bcedef7
charter: 1.1

## Current State Evidence
- Forward: `reviewers.py::returned_verdict_failure` only asks that `vendor` and `model` are nonblank; `finalize.py::_finalize` copies both into the record.
- Reverse: `command_handlers/publish.py` reads the committed record and already demands exact lines through `rule_checks/publish.py::validate_disclosed_outcome`; no reader shows a model.
- Error: `finalize.py::_unfixed_problems` already refuses before any run when the committed report lacks required text; the report check reuses that point.
- Data: Claude Code logs `<session>/subagents/agent-<id>.jsonl`; `message.model` is the replied name, `modelUsage` and `resolvedModel` the requested one. A verdict sits in a text block or a `SubagentHandback` call.
- Boundary: a gateway that echoes the requested name leaves no trace in the log; commands do see `ANTHROPIC_BASE_URL`, `CLAUDE_CODE_USE_*` and `CLAUDE_CODE_SESSION_ID`.
- Prior decision kept: `outside_composition_problems` compares vendor names; it gains a comparison of observed models. No earlier decision about checking incumbent models was found.

## Task DAG
Wave 0 reads the logs and words the label, usable alone. Wave 1 records and demands it. Wave 2 is guidance and the release.

**W0-01 Read a review's model from the session log**  after: none  acceptance: 2, 3, 4, 8
- Files: `loom-code/scripts/loom_checker/review_model.py`, `loom-code/tests/test_review_model.py`
- Test: A2 positive: `direct-claude-confirmed`; negative: `mixed-log-not-claude`. A3 positive: `gateway-claude-unconfirmed`; boundary: `official-address-direct`. A4 positive: `no-log-unconfirmed`; negative: `other-review-log-ignored`. A8 positive: `address-never-shown`; boundary: `path-model-name-shortened`.
- Risk: agent-decided: match a log by the verdict's own content, not a supplied agent id, so no claim is trusted; only the current session is searched. Entry: observe one verdict, word one label.

**W1-01 Record the label and demand it in the report and PR**  after: W0-01  acceptance: 1, 5, 6, 7, 9
- Files: `loom-code/scripts/loom_checker/`, `loom-code/contract/manifest.yaml`, `loom-code/tests/`
- Test: A1 positive: `false-claude-claim-corrected`; negative: `report-without-label-refused`. A5 positive: `pr-with-labels-opens`; negative: `pr-label-missing-or-changed`. A6 positive: `local-model-review-finalizes`; boundary: `floor-unchanged`. A7 positive: `different-family-accepted`; negative: `same-family-refused`. A9 positive: `old-record-valid`; negative: `malformed-label-refused`.
- Risk: agent-decided: labels are fixed English lines, like the no-program line, so programs can compare them; existing publish and finalize tests are preserved and widened. Finalize overwrites any supplied label.

**W2-01 Explain the label in the station texts and release 3.151.0**  after: W1-01  acceptance: 1, 4
- Files: `loom-code/skills/closing-review/references/`, `loom-code/skills/ship/references/draft.md`, `loom-code/tests/`, `loom-code/CHANGELOG.md`, `loom-code/README*.md`, `README.md`, `loom-code/.claude-plugin/plugin.json`, derived manifests
- Test: A1 positive: `report-template-has-label-place`; negative: `label-line-removed`. A4 positive: `reader-told-of-extra-review`; negative: `sentence-removed`.
- Risk: agent-decided: the report offers an extra review only when a reviewer is not confirmed Claude; texts never tell the agent to ask. Minor bump: the record gains a field; manifests come from `sync_codex_manifests.py`.

## Simplicity check
- release the version in the same task as the station texts — taken
- show a model name that is a local path in full — declined: local servers use file paths as names, and the pull request can be public, so the home folder name would leak

## Questions asked
① — what — 確認這份需求嗎？審查不是 Claude 或無法確認時，要怎麼處理？

## Risks
1. user-decided — label only: a review that is not by Claude or cannot be confirmed is labelled, without asking and without an automatic extra review.
2. agent-decided: a gateway configured outside environment variables, such as organisation sign-in, could still show as confirmed; the code comment names this limit and the acceptance test report discloses it.
3. agent-decided: the check that keeps a review after a trunk update still states its own model, because acceptance testers are out of scope; disclosed in the pull request.
