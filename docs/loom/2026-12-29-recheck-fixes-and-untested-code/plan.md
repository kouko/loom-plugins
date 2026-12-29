# Recheck fixes and name untested code — plan
intent: 2026-12-29-recheck-fixes-and-untested-code@37715b19f469fb4efbd57ab01a464cd13cbb90d9
charter: 1.1

## Current State Evidence
- Forward: `build/references/fix.md` forbids dispatching the adversary again after a fix; `acceptance-tester.md` step 4 rejects code reading but not stand-ins.
- Reverse: `rule_checks/publish.py::_body_sections` serves PR-body rules and `reviewers.py::selected_outside_family`, which finalize, attestation and reviewer-count call.
- Error: a line with an unrecognised name is skipped silently, so an earlier line, the intent or the default applies; `(draft)` deliberately means not final.
- Data: `second-vendor-record.md` tells agents to write the provider family, while the pattern accepts only `claude|codex|gemini|none`.
- Boundary: real comments and fenced blocks must keep hiding text; `test_loom_publish.py` and `test_loom_attestation.py` pin that.
- Decisions: #15 chose no repeat dispatch, to save a run, and named the gap; replaced for fixes only, one attack per round. #250's limits on kept cases stay.

## Task DAG
Wave 1 changes the reader, the names, and two independent sets of guidance. Wave 2 bumps the release.

**W1-01 Read text after inline comment markers and inline triple backticks**  after: none  acceptance: 4, 5
- Files: `loom-code/scripts/loom_checker/rule_checks/publish.py`, `loom-code/tests/test_loom_publish.py`, `loom-code/tests/test_loom_attestation.py`
- Test: A4 positive: `headings-after-inline-marker-read`; negative: `headings-in-comment-or-fence-ignored`. A5 positive: `selection-after-inline-marker-counts`; negative: `commented-selection-ignored`.
- Risk: agent-decided: two local edits: skip a comment opener inside a same-line code span; no fence when text after the backticks holds a backtick. Multi-line spans and HTML blocks stay unhandled. Entry: `_body_sections`. Existing cases preserved.

**W1-02 Accept provider names and refuse unknown ones**  after: W1-01  acceptance: 6
- Files: `loom-code/scripts/loom_checker/reviewers.py`, `loom-code/scripts/loom_checker/probe_attribution.py`, `loom-code/skills/write-plan/references/second-vendor-record.md`, `loom-code/tests/test_loom_attestation.py`
- Test: A6 positive: `provider-name-equals-tool-name`; negative: `unknown-name-refused-listing-names`; boundary: `draft-suffix-still-ignored`.
- Risk: agent-decided: both name sets valid through `_VENDOR_NAMES`, deleting `_OUTSIDE_FAMILIES`; one `UsageError` in `selected_outside_family`, caught in `probe_attribution.py` for past changes. Preserves `test_loom_attestation.py` cases.

**W1-03 Attack each important fix once**  after: none  acceptance: 1
- Files: `loom-code/skills/build/SKILL.md`, `loom-code/skills/build/references/`, `loom-code/agents/adversary.md`, `loom-code/tests/test_build_mechanical_checks.py`
- Test: A1 positive: `important-fix-dispatches-adversary`; negative: `records-only-fix-not-attacked`; boundary: `one-attack-per-fix-round`.
- Risk: agent-decided: the condition lives in `fix.md`, replacing its last sentence; `recovery.md` loses ", exactly as after a fix" and keeps its other rules. The `adversarial` skip still waives it.

**W1-04 Report stand-ins, untested code and the two leftover gaps**  after: none  acceptance: 2, 3, 7, 8
- Files: `loom-code/agents/acceptance-tester.md`, `loom-code/skills/closing-review/references/`, `loom-code/contract/manifest.yaml`, `loom-code/tests/test_acceptance_test_report_shape.py`, `loom-code/tests/test_contract_charter.py`
- Test: A2 positive: `real-part-works`; negative: `stand-in-not-works`. A3 positive: `report-names-untested-code`; negative: `none-line`. A7 positive: `rebutted-reason-recorded`; negative: `no-silent-drop`. A8 positive: `charter-lists-new-sections`; negative: `dropped-section-fails`.
- Risk: agent-decided: the main agent lists untested code through `acceptance.md`'s existing add-to-report step, which covers the no-report case; no coverage tool. The charter lists both the older-problem and untested-code sections.

**W2-01 Bump loom-code to 3.138.0**  after: W1-01, W1-02, W1-03, W1-04  acceptance: 1
- Files: `loom-code/.claude-plugin/plugin.json`, `loom-code/CHANGELOG.md`, `loom-code/README.md`, `loom-code/README.ja.md`, `loom-code/README.zh-TW.md`, `README.md`, `loom-code/tests/test_write_plan_station_text.py`
- Test: A1 positive: `release-metadata-synced`; negative: `stale-version-rejected`.
- Risk: agent-decided minor bump; derived manifests through `scripts/sync_codex_manifests.py --all`. Open PR #289 edits the same files, so a trunk sync may conflict.

## Simplicity check
- Raise one error inside `selected_outside_family` instead of editing its three callers — taken
- Reuse `_VENDOR_NAMES` and delete `_OUTSIDE_FAMILIES` — taken
- Limit the reader to two local edits without multi-line state — taken
- One table-style check of the re-attack rule in one test module — taken
- Extend the existing charter test instead of comparing charter with template — taken
- Remove the contradicting words from `recovery.md` rather than add an exception — taken

## Questions asked
① — what — 這是你要的內容嗎？
① — what — 如果內容沒問題，回答「對」，我就照原本六項加上這兩個 `nit` 開始，做到合併。只要原本六項的話，請說「不含 nit」。

## Risks
1. user-decided — a fix is attacked at most once per fix round, accepting one extra agent run per such round to catch faults a fix introduces.
2. user-decided — changed code no test runs does not block; the user is told in the report, or in conversation without one.
3. user-decided — an unrecognised outside reviewer name is refused instead of read as no selection.
4. Whether a test runs a changed file is judged by reading, not measured, so the list can miss an untested branch inside a tested file.
5. Open PR #289 also edits `acceptance-tester.md`, `adversary.md` and `recovery.md`; if it lands first, the trunk sync conflicts and Build resolves it.
6. user-decided — requirement added during Build (「可以一起修嗎」): a heading directly after a comment on the same line does not count. It changes only Acceptance 4 and W1-01; all other landed work and evidence still apply.
7. agent-decided: a comment opener in backticks inside an HTML block spanning lines reads as code, so text GitHub hides there counts; following HTML blocks lost ordinary text twice.
8. agent-decided: a fix that changes only tests is not attacked, since the failing test itself is the evidence.
