# Match Markdown comments and refuse unknown reviewer defaults — plan
intent: 2026-12-29-match-markdown-comments-and-reviewer-defaults@cc7b3aec7cdb912a1b4e2477becc403f9ea993ed
charter: 1.1

## Current State Evidence
- Forward: `rule_checks/publish.py::_visible_part` opens a comment at any opener outside a code span; CommonMark hides later headings only from an HTML block starting at line start.
- Reverse: `_body_sections` serves PR-body rules and `reviewers.py::selected_outside_family`; reviewer-count, finalize and attestation call the latter.
- Error: `selected_outside_family` reads the KICKOFF default with its own pattern, so any other spelling is no selection; `check_second_vendor` refuses only `none`.
- Data: `helpers.py::kickoff_defaults_text` already parses the same line and splits the reason at a dash, but not at a hyphen or a bracketed date.
- Boundary: `finalize.py::_input_problems` serves `--check` and the real run; `check_intent_version` runs only after every execution.
- Decisions: #294 followed backticks and kept comments open from mid-line; replaced, because Markdown shows those headings. Its single place deciding what a line is stays.

## Task DAG
Wave 1 changes the reader, the reviewer names, the early check and the guidance. Wave 2 bumps the release.

**W1-01 Open a comment only from an HTML line**  after: none  acceptance: 1
- Files: `loom-code/scripts/loom_checker/rule_checks/publish.py`, `loom-code/tests/test_loom_publish.py`, `loom-code/tests/test_loom_attestation.py`
- Test: A1 positive: `heading-after-midline-opener-read`; negative: `heading-in-line-start-comment-ignored`.
- Risk: agent-decided: only a line starting with a tag or comment, autolinks excepted, can leave a comment open; closed one-line comments are still removed outside code. Narrows `test_loom_publish.py` rows pinning mid-line hiding; preserves the rest.

**W1-02 Read reviewer defaults strictly and accept agy**  after: W1-01  acceptance: 2, 3
- Files: `loom-code/scripts/loom_checker/reviewers.py`, `loom-code/scripts/loom_checker/rule_checks/standing.py`, `loom-code/scripts/loom_checker/rules.py`, `loom-code/scripts/loom_checker/probe_attribution.py`, `loom-code/skills/write-plan/references/`, `loom-code/tests/test_loom_attestation.py`, `loom-code/tests/test_loom_checker_standing.py`
- Test: A2 positive: `agy-selects-google`; negative: `agy-with-other-family-refused`. A3 positive: `hyphen-reason-accepted`; negative: `unknown-default-refused-listing-names`.
- Risk: agent-decided: one default reader in `reviewers.py`, on `kickoff_defaults_text`, used by both checks and validated before any per-change selection; `agy` joins only the name lookup, so verdicts still name their model's vendor. Preserves existing cases.

**W1-03 Refuse a missing confirmation before reviewers**  after: none  acceptance: 5, 6
- Files: `loom-code/scripts/loom_checker/command_handlers/finalize.py`, `loom-code/skills/build/SKILL.md`, `loom-code/tests/test_selection_finalize.py`, `loom-code/tests/test_build_mechanical_checks.py`
- Test: A5 positive: `changed-intent-committed-alone`; negative: `negated-rule-fails`. A6 positive: `confirmed-intent-passes-check`; negative: `unrecorded-confirmation-refused-by-check`.
- Risk: agent-decided: `_input_problems` reuses `check_intent_version`, so `--check` and the real run both refuse early; no new rule id. Extends `test_finalizer_anchors_the_latest_confirmed_intent`.

**W1-04 List untested code and older defects before merging**  after: none  acceptance: 4, 7
- Files: `loom-code/skills/ship/references/result-message.md`, `loom-code/skills/build/references/integration.md`, `loom-code/tests/test_ship_station_text.py`, `loom-code/tests/test_adversary_protocol.py`
- Test: A4 positive: `before-merging-lists-both`; negative: `omitted-when-empty`. A7 positive: `cases-rerun-before-attack`; negative: `reversed-order-fails`.
- Risk: agent-decided: one clause in `integration.md` step 2 follows `fix.md`, because a rerun takes seconds and an attack minutes. No new stop; a close-out shows both in its final report.

**W2-01 Bump loom-code to 3.139.0**  after: W1-01, W1-02, W1-03, W1-04  acceptance: 1
- Files: `loom-code/.claude-plugin/plugin.json`, `loom-code/CHANGELOG.md`, `loom-code/README.md`, `loom-code/README.ja.md`, `loom-code/README.zh-TW.md`, `README.md`, `loom-code/tests/test_write_plan_station_text.py`
- Test: A1 positive: `release-metadata-synced`; negative: `stale-version-rejected`.
- Risk: agent-decided minor bump; derived manifests through `scripts/sync_codex_manifests.py --all`. Open PR #289 edits the same version files, so a trunk sync may conflict.

## Simplicity check
- Replace the `_HTML_OR_CODE` tokenizer with a line-start test plus one substitution for closed one-line comments — taken
- Leave `probe_attribution.py` untouched — declined: the user agreed to that import cleanup
- Add one clause to `integration.md` step 2 instead of reordering its steps — taken

## Questions asked
① — what — 這是你要的內容嗎？

## Risks
1. user-decided — only a line-start opener starts a comment; plain text right after a comment opened mid-line then counts, accepted because headings and list items still read correctly.
2. user-decided — `agy` means `google` in the project default and the per-change record.
3. user-decided — an unknown project default is refused at planning and again before review; the user's seven local repositories all hold valid values.
4. user-decided — untested changed code and at most three older defects appear before merging, without a new stop when merge was accepted in advance.
5. user-decided — a requirement added during Build needs its own confirmation commit, and its absence is refused before reviewers are dispatched.
6. Open PR #289 also edits version files; if it lands first, the trunk sync conflicts and Build resolves it.
