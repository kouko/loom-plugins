# coding-style self-check names machine checks — plan
intent: 2026-12-12-coding-style-machine-checks@0ad0bb071
charter: 1.1

## Current State Evidence
- Forward: loom-code/skills/coding-style/SKILL.md "## Self-check" lists only read-through items; no command to run.
- Reverse: loom-code/tests/test_coding_style_contract.py pins references, boundary and checker behaviour; nothing pins Self-check text.
- Error: SKILL.md Self-check last bullet says comment rules "were checked by reading", so an agent following it skips the bundled checker.
- Data: formatter per language is in SKILL.md "## Formatting" table (Black, Prettier, shfmt, swift-format).
- Boundary: loom-code/skills/coding-style/scripts/checker_minimal.py CLI exits 1 on findings, 0 clean; covers # and // line comments only.

## Task DAG
Wave 1 — single task; one prose surface plus its contract test.

**W1-01 Self-check names formatter check and bundled checker**  after: none  acceptance: 1, 2
- Files: loom-code/skills/coding-style/SKILL.md, loom-code/tests/test_coding_style_contract.py
- Test: A1 positive: self_check_names_formatter_then_checker; negative: self_check_no_read_only_checking_claim (same test function). A2 positive: self_check_checker_command_path_resolves; boundary: existing test_checker_flags_change_narration_comment.
- Risk: agent-decided — edit Self-check only, reuse Formatting table for per-language check flags, no new script (intent Constraints); existing contract tests preserved, coverage widened.

**W1-02 Graduate Self-check cwd probe into package suite**  after: W1-01  acceptance: 2
- Files: docs/loom/2026-12-12-coding-style-machine-checks/evidence/probes/test_self_check_command_cwd.py, loom-code/tests/test_coding_style_self_check_cwd.py
- Test: A2 positive: test_self_check_checker_command_from_target_repo_cwd_reports_narration; boundary: existing test_checker_flags_change_narration_comment.
- Risk: agent-decided — probe caught the wrong-base command path, so it moves into loom-code/tests unchanged except its root path depth; graduation per closing-review probe rule.

## Simplicity check
- Replace two A2 subprocess tests with one path-resolves check; reuse existing checker exit-code tests — taken
- Merge A1 negative into the A1 positive test as one more assertion — taken

## Questions asked
① — what — 可以評估純文字邏輯 跟 用程式碼檢查 的優缺點以及穩定度嗎
① — what — 可以看一下業界其他 coding skill / agent 專案是怎樣做的嗎
① — what — docstring 字詞檢查 是？
① — consequence — 選項 A／B／C（只改 Self-check／加 docstring 字詞檢查／都不做），以及 A 對 A+ → 選 A，改寫 intent
① — done — 這是你要的嗎？ → 是

## Risks
1. A2 is behavioural (fresh agent obeys prose); the contract test only proves the named commands exist and work, acceptance testing proves an agent runs them.
2. user-decided — run only the project's own formatter, check mode only; missing tool may use a one-shot runner such as uvx; no formatter means skip and say so (user, 2026-12-12).
