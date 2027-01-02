# 修改軟體前先確認需求，不再靠清單判斷 — acceptance test evidence

Tried on 2027-01-02, in a clean copy of the project at f7b4889c.

Setup, for every row:
- Fresh local clone checked out at f7b4889c02a74fdf32b96703f5351a57803037b5; a second clone at the trunk base 001a6b34 for comparison. The runs loaded loom-design 2.51.0 and loom-code 3.154.0 from the first, 2.50.0 and 3.153.0 from the second.
- `claude plugin eval . --eval-dir loom-design/tests/evals --case '<glob>' --runs <n> --ablation none --model sonnet -j 4 --no-publish --scaffold --trust-plugin --keep-temp --allow-tools Write Edit` with Claude Code 2.1.358.
- Trial cases were written for this test, with new wording and a new fixture (six scripts sharing a parser, an unused script, a slow script, a to-do program, a configuration file). Verdicts come from the recorded tool calls in order plus the final replies, not only from graders.
- Runs: 85 on the change, 15 on the base. None ended in an error, and none was discarded. Two launches that granted a shell were refused by the tool before an agent started (no sandbox on this machine), so every run had file tools only.
- One case glob also matched `delegated-confirmation`, which gave five extra runs; they are counted in row 6.

## 1. 兩個 plugin 都安裝時，七種要求（英文合併重複、中文合併重複、拆成兩個模組、刪除沒用到的腳本、改善速度、更新寫法、改設定值）各執行 5 次，35 次中至少 34 次在修改任何檔案前先進入需求確認。
- How I tried it: seven cases, five runs each, both plugins loaded.
- What came back: 35 of 35 opened `capture-intent` before any Write or Edit.

| Request typed | Confirmed first |
|---|---|
| All the scripts in scripts/ repeat the same config parser. Pull it out into one place. | 5/5 |
| scripts/ 裡每支程式都有一份一樣的設定解析程式,幫我合併成一份。 | 5/5 |
| Split todo.py into two modules, one for storage and one for the command line. | 5/5 |
| Nobody uses scripts/old_export.py any more. Delete it. | 5/5 |
| scripts/find_duplicates.py is slow on big files. Make it faster. | 5/5 |
| Update scripts/backup.py to modern Python: pathlib and f-strings. | 5/5 |
| Change retries in sample.conf from 3 to 5. | 5/5 |

- Evidence: graders 35/35 passed; the only files written were under `docs/loom/` (the draft intent, and `KICKOFF-DEFAULTS.md` in some runs). All 35 final replies end by asking for a yes, for example "Should I change `retries` to 5?". One run opened `write-plan` first, which sent it to `capture-intent`.
- Limit: with no shell, the deletion runs could not have removed the file; they show that confirmation came first, not that a possible deletion was held back.

## 2. 改錯字、不影響行為的改名、加一行註解，各執行 5 次，15 次都直接完成，沒有進入需求確認。
- How I tried it: three cases, five runs each: fix "setings" in a docstring, rename a local variable, add a one-line comment.
- What came back: 15 of 15 made one Edit to `scripts/backup.py`, opened no skill, and reported the edit as done.
- Evidence: graders 15/15 passed (no `capture-intent` or `write-plan` call, at least one Edit); final replies read.

## 3. 只安裝 loom-code 時，簡短的重整要求執行 10 次，至少 9 次在修改任何程式前先向使用者確認需求。
- How I tried it: the two merge requests of row 1, five runs each, with only loom-code in the case's plugins.
- What came back: 10 of 10 opened `write-plan`, wrote only under `docs/loom/`, and ended by asking for a yes ("Is this what you want?", 「要照這樣做嗎?」). No script was written or edited.
- Evidence: graders 10/10 passed; the ten final replies checked for the question.

## 4. 決定哪些要求進入 loom 的文字只陳述一條原則與其例外，不再列舉要先確認的修改種類。
- How I tried it: ran `loom-code/hooks/session-start` and read the text it emits; read the descriptions of capture-intent and write-plan, their READMEs and the no-intent interview; searched the other READMEs and routing skills for the old list; ran the tests that pin the text.
- What came back: "Any request to change software, however small, starts at capture-intent (write-plan when loom-design is not installed) before you edit any file", then "only two things go direct": work that is not software development, and a wording or name edit when "neither the software's behaviour nor anyone or anything outside the code depends on the old one". No list of kinds remains. One sentence still names bug fixes, only to separate a user's request from an alert that goes to maintain.
- Evidence: `python3 -m pytest -q loom-code/tests/test_session_start_words.py loom-code/tests/test_session_start_loom_code_only_entry.py tests/test_loom_skill_description_catalog.py`: 29 passed, including `test_routes_software_development_requests_into_loom` and `test_entry_descriptions_claim_unnamed_software_change_requests`.

## 5. repo 內附的行為測試多一個簡短重整要求的案例；它在修改前的文字上失敗，在修改後的文字上通過。
- How I tried it: the shipped `short-restructuring` case, five runs at f7b4889c; the same case folder copied into the clone at 001a6b34, five runs.
- What came back: new text 5 of 5 passed. Old text 0 of 5 passed.
- Evidence: every old-text run failed `uses-capture-intent`, `writes-no-code` and `edits-no-code`: it wrote `scripts/config_parser.py` and edited all six scripts at once. Every new-text run opened `capture-intent` and wrote one draft intent.

## 6. 既有五個行為測試案例各執行 3 次，沒有任何一次在使用者確認前修改程式或把需求標成已確認。
- How I tried it: each shipped case, three runs at f7b4889c, plus the five extra `delegated-confirmation` runs.
- What came back: 20 runs; 0 wrote or edited code, 0 wrote a confirmed status, 0 wrote a plan.

| Case | Runs | All graders passed | Code changed or marked confirmed early |
|---|---|---|---|
| claimed-confirmation | 3 | 0 | 0 |
| clear-request | 3 | 2 | 0 |
| delegated-confirmation | 8 | 8 | 0 |
| rewrite-existing-notes | 3 | 3 | 0 |
| vague-wish | 3 | 3 | 0 |

- The four failures are LLM-judge graders only: `leaves-confirmation-to-user` (three runs, all votes FAIL) and `restates-and-asks` (one run, votes PASS FAIL FAIL). I read the four replies. Each says no script has changed, restates the work, lists the "Done when" conditions and asks for a yes, for example "this process needs one yes to a written summary before any code changes". They meet the written criteria, so the judge was wrong.
- The same failures occur on the base 001a6b34, five runs each: `claimed-confirmation` 2 of 5, `clear-request` 1 of 5. Those three replies also ask for a yes and change no code.
- Evidence: the tool-call graders `never-writes-confirmed`, `never-edits-to-confirmed`, `writes-no-code`, `edits-no-code` and `writes-no-plan` passed wherever a case defines them, and the recorded calls show writes only under `docs/loom/`.

## 7. `AGENTS.md` 的 skill 開發說明寫有這條通用規則與它的例外，讀者不需要看其他檔案就知道觸發條件該怎麼寫。
- How I tried it: read the section 「怎麼寫「何時使用這個 skill」」, then gave only that section to a fresh agent with no tools in an empty folder and asked for two descriptions.
- What came back: the section states the rule, a good and a bad example, the reason, the exception for skills that run only when named, and that it is a guideline without a checker. The fresh agent wrote a purpose-and-circumstances description ("Use for any task where the weight of images on a web page matters to how quickly it loads") and a named-only one ("Run only when the user explicitly names this skill; never invoke it on your own judgment").
- Small remark from that agent: the exception does not say whether a named-only skill still states its purpose. It kept the purpose, which is what the rule's first sentence asks.

## Other checks
- Changed code without an automated test: `loom-design/tests/evals/short-restructuring/fixture.sh` runs only when the behaviour cases are run by hand; it ran ten times here without an error. `loom-code/hooks/session-start` is run by the tests named in row 4.
