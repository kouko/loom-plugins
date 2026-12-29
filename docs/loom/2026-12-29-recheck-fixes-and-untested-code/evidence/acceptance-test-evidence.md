# Recheck fixes and name untested code — acceptance test evidence

First run on 2026-12-29, in a clean copy of the project at de296fd8e, by two
independent testers (rows 1, 2, 3, 7, 8 and rows 4, 5, 6). Re-run after a fix at
827bd68c6 by a third. Test prefix, run in a fresh `git clone --no-hardlinks`:
`uv run --isolated --with-requirements requirements-package-tests.lock python -m pytest`.

Rows 1, 2, 3, 7, 8: each rule was read as the agent that must follow it, from
the station entry through its pointers, then `loom-code/skills`, `loom-code/agents`
and `loom-code/contract` were searched for contradicting text. Tests:
`test_acceptance_test_report_shape.py`, `test_build_mechanical_checks.py`,
`test_contract_charter.py`: 63 passed, 0 skipped. They show the rule text is
present and not negated, not that an agent obeys it.

## 1. 規則寫明：修好 `important` 以上的問題後，對抗 agent 對修正處再攻擊一次；同一處寫明不需要再攻擊的情況，以及每個修正回合最多一次。
- How I tried it: followed `build/SKILL.md:26` to `fix.md:16-36`.
- What came back: when to attack (22-25), when not to (25-27), one attack per fix round (29-33). `adversarial.md:115-119` and `adversary.md:37-40` agree; the old "do not dispatch the adversary again" wording is gone; `recovery.md:43-52` is declared separate.
- Evidence: `test_fix_procedure_important_fix_attacked_once[important-fix-dispatches-adversary]`, `[records-only-fix-not-attacked]`, `[one-attack-per-fix-round]`.

## 2. 驗收規則寫明：只用替代品模擬過的部分不能算 `works`。
- How I tried it: read `acceptance-tester.md:62-64` and `74-79`; `acceptance.md:21-23` defers to them.
- What came back: a part checked only with a mock, stub, fake or simulated run is untested and untried; the row is `not verified`, or `fails` if something failed.
- Evidence: `test_unverified_part_is_stated[stand-in-not-works]`, `[stand-in-test-covers-nothing]`.

## 3. 規則寫明：改到的程式沒有任何測試會執行時，必須告訴使用者；報告範本有放它的位置。
- How I tried it: read `acceptance.md:65-75` and the template at `acceptance-test-report.md:84-93`.
- What came back: the main agent must add each such file to the report; without a report the user is told in the conversation before Ship; it does not block.
- Evidence: `test_unverified_part_is_stated[untested-code-in-report]`, `test_template_section_tells_the_user[report-names-untested-code]`.

## 4. PR 說明的行內程式碼含註解開頭符號，或有一行以三個反引號開頭但不是程式碼區塊時，後面的段落仍讀得到；真正的註解與程式碼區塊裡的標題仍不算數，註解結束後同一行直接接的標題也不算數。
- How I tried it: named tests cover every part; run in the clean copy with the attestation tests, 89 passed, 0 skipped.
- What came back: all three parts behave as the line says.
- Evidence: in `test_loom_publish.py`, `test_headings_after_inline_marker_read` (8 cases), `test_headings_in_comment_or_fence_ignored` (6 cases, including `<!-- note -->## Scope`), `test_contextual_body_gate_ignores_headings_inside_html_comments`, `test_contextual_body_gate_respects_commonmark_fence_length`, `test_contextual_body_gate_comment_inside_fence_hides_nothing`, `test_no_program_outcome_line_outside_verification_refused`.

## 5. 計畫裡在這類文字之後選定的外部審查仍然有效。
- How I tried it: tests, then the real `reviewer-count` in a scratch git repository whose change is docs-only, so no selection prints 1 and a counted one prints 2.
- What came back:

| Text before the selection | Change | Base 976b31108 |
|---|---|---|
| No selection (control) | 1 | 1 |
| Inline triple backticks, same section | 2 | 1 |
| Inline triple backticks holding a comment opener | 2 | 1 |
| Inline triple backticks, earlier section | 2 | 1 |
| Inline comment opener, earlier section | 2 | 1 |
| Either kind, in the intent's Constraints | 2 | 1 |
| Selection inside a real comment or fence | 1 | 1 |

- Evidence: table above; `test_loom_attestation.py::test_selection_after_inline_marker_counts`, `test_commented_selection_does_not_select_outside_reviewer`, `test_fenced_selection_and_heading_are_not_authoritative`.

## 6. 外部審查記成 `openai`、`google`、`anthropic` 與記成 `codex`、`gemini`、`claude` 效果相同；記成其他名稱會被拒絕，並列出可用的名稱。
- How I tried it: tests, then `reviewer-count` in scratch repositories.
- What came back at de296fd8e: `partly`. All six names selected and single unknown words were refused, but `Google Gemini`, `mistral ai`, `open ai`, `codex gpt-6` and `openai — chosen by user` printed 1 with no message. Fixed in 827bd68c6; see the re-run.
- Evidence: `test_loom_attestation.py::test_provider_name_selects_like_its_tool_name`, `test_unknown_outside_name_is_refused_listing_names`.

## 7. 修正規則寫明：被反駁但 reviewer 仍堅持的問題，不修的理由怎麼填。
- How I tried it: read `fixes.md:14-29` against `finalization.md:41-44`, `refusal.md:21-27`, the template and `reviewer.md:142-143`.
- What came back: such a finding counts as left unfixed; the rebuttal goes in the report as its reason and the same text goes in `unfixed`. Consistent everywhere.
- Evidence: `test_unverified_part_is_stated[rebutted-reason-recorded]`; `test_lone_important_finding_needs_its_reason_in_the_report[important-with-reason-in-report-finalizes]` and `[important-without-reason-refused]`.

## 8. 報告的內容規格列出舊缺陷段落，與報告範本一致。
- How I tried it: `python3 loom-code/scripts/loom_checker.py charter`, exit 0, compared with the template headings.
- What came back: the same seven sections in the same order; at 976b31108 the older-problems and untested-code entries were absent.
- Evidence: `test_contract_charter.py::test_acceptance_report_charter_requires_the_sections_the_user_needs`.

## Re-run on 2026-12-29, at 827bd68c6
The fix de296fd8e..827bd68c6 changes `selected_outside_family`, one test parameter list and one CHANGELOG line.
- 1: carried over — the adversary rule text is unchanged.
- 2: carried over — the acceptance rules are unchanged.
- 3: carried over — the disclosure rule and the template are unchanged.
- 4: carried over — the PR body reader is unchanged.
- 5: re-tested — six selections after an inline comment opener or inline triple backticks (five in the plan, one in the intent) each printed 2 where the base printed 1; inside a real comment or fence printed 1. 16 related tests passed.
- 6: re-tested — 16 related tests passed, and `reviewer-count` by hand:

| Recorded value | 827bd68c6 | de296fd8e |
|---|---|---|
| `openai`, `codex`, `google`, `gemini`, `anthropic`, `claude` | 2 | 2 |
| `Google Gemini`, `mistral ai`, `codex gpt-6`, `openai — chosen by user`, `none yet` | exit 2, names listed | 1, silent |
| empty value, or only a comment | exit 2, names listed | 1, silent |
| `mistral`, `OpenAI`, `openai.`, `openai` in backticks | exit 2, names listed | exit 2, names listed |
| `none` | 1 (cancelled) | 1 |
| `codex (draft)`, `mistral (draft)` | 1 (not final) | 1 |

  Message: `docs/loom/2026-12-29-try/plan.md selects an unknown outside reviewer 'Google Gemini' under Risks. Use one of: anthropic, claude, codex, gemini, google, openai; or none if the user cancelled the outside review.`
- 7: carried over — the fixing rules are unchanged.
- 8: carried over — the report charter and template are unchanged.
