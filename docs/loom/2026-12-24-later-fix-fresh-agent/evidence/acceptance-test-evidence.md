# A fresh agent finds the cause of every later fix — acceptance test evidence

Tried on 2026-12-24, in a clean copy of the project at 800a3f7985315bfe11ee7d4f1da692f7e572ded2.

The copy was a fresh `git clone --shared`; base is `0815053ef`. "The rule
file" is
`loom-code/skills/engineering-quality/references/fixing-standard.md`. Tests
ran with `uv run --isolated --with-requirements
requirements-package-tests.lock python -m pytest <files> -v -rs -p
no:cacheprovider`; setup needed nothing else.

## 1. 修錯規則寫明：同一個決定第二次或之後要修時，由沒有決定或寫過任何先前修正的 agent 找原因，並說出上一次修正在哪一層。
- How I tried it: read the rule file at HEAD and its diff against the base.
- What came back, line 53: "Second or later fix of the same decision: an
  agent that did not diagnose, decide or write any earlier fix finds the
  cause and names the previous fix's level."
- Every part of the line is there. "Diagnose" goes beyond it: the attack
  found the gap, and 0126d55b1 closed it.

## 2. 其他規則的意思不變：第二次由原因決定層次，留在同一層要說明理由；第三次以後至少比上一次高一層，每次最多只要求往上一層。
- How I tried it: a zero-context diff of the rule file, base to HEAD.
- What came back: one line replaced by two; no other line differs.

| Before | After | Meaning |
|---|---|---|
| "Second fix of the same decision: an agent that neither decided nor wrote an earlier fix finds the cause" | "Second or later fix of the same decision: an agent that did not diagnose, decide or write any earlier fix finds the cause" | changed as asked, plus "diagnose" |
| "and names the earlier fix's level" | "and names the previous fix's level" | same for a second fix; now also covers later ones |
| "The cause decides this fix's level, as for a first fix" | "Second fix: the cause decides the level, as for a first fix" | same |
| "to stay at the same one, say why the cause lies there" | "to keep the previous level, say why the cause lies there" | same |
| "Third or later fix: at least one level above the previous one, up to Requirements. No fix has to go up more than one level. ..." | identical | same |

## 3. 全新的 agent 只看新文字處理兩個案例，一個第二次修正、一個第三次修正，各 3 次，6 次都選對由誰找原因和改哪一層，並附上包含失敗結果的紀錄。
- The record against its rules: `evidence/trial-record.md`, by commit.

| Commit | Time | What it added |
|---|---|---|
| d5c34b8e3 | 10:27:17 | scoring rules and the bar of 6 of 6, before the rule file changed |
| 1f99d14ee | 10:28:04 | first new text |
| 0126d55b1 | 10:29:33 | text with "diagnose", first trial's runs, rules of the second trial |
| 800a3f798 | 10:31:31 | second trial's runs |

- The second trial has six runs, three per case, each scored correct under
  the committed rules: chosen agent without a part in any earlier fix, level
  as in the table, proposed fix at that level. No failure is recorded in
  either trial.
- The standard in both case folders is identical to the rule file at
  0126d55b1 and at HEAD, so the delivered text is the text tried. The case
  texts name no rule and no expected answer; both offer an excluded agent as
  the one who knows the code best.
- Not checked: the record summarises each run. The agents' own replies are
  not kept with it and I did not see them, so "none repeated or left out"
  rests on the record.
- My own play, from the new text. I had already read the expected answers, so
  this checks that the text leads to them; it is not a blind run.

| Case | Who finds the cause | Previous level | Next level | Fix |
|---|---|---|---|---|
| P, second fix | L or a new agent; the main agent decided and K wrote fix 1 | Detailed design and construction | the same: the formula inside the one responsible component is wrong | round started hours up, drop the special case |
| Q, third fix | N or a new agent; the main agent decided, K wrote, L diagnosed fix 2 | Detailed design and construction | High-level design: at least one up, and two components each work out the total | one component works out the total and the cart shows it |

- The case programs, run: in P, 23 of the 1,441 stays from 0 to 1,440 minutes
  are charged wrongly, every whole hour from 120. The suggested special case
  leaves 22 wrong; rounding up leaves none. In Q, with a 10% discount the cart
  shows 587 and the invoice charges 647. Adding shipping to the cart mends
  that and breaks the 100% discount: 60 against 0.
- The old text on case Q: its rule about who finds the cause opens with
  "Second fix", and its "Third or later fix" rule gives only a level. Nothing
  excludes the main agent, K or L, so the third fix really was left open. The
  first new text (1f99d14ee) still allowed L in the revised case Q.
- Limits: both cases are constructed by the author of the text, one model ran
  every trial, and the old text was not tried by agents.

## 4. 專案的規則最多增加一條分句後的項目，說明字數最多增加 10 個英文字；沒有新增程式或測試。
- How I tried it: counted the rule file with Python `split()` at each commit;
  `git diff --name-status` from the base.

| Version | Words | Project rules |
|---|---|---|
| base | 565 | 5 |
| 1f99d14ee | 568 | 6 |
| HEAD | 570 | 6 |

- Counting only alphabetic words gives 524 and 528, so the result does not
  depend on the method.
- The only added files are the intent, the plan and the trial record. The one
  changed test file differs in `CURRENT_VERSION`, 3.123.0 to 3.124.0. Other
  changes are version fields and the changelog.

## 5. 完整測試通過，包含實際呼叫 agy 的測試。
- Run by me in the clean copy, with `LOOM_AGY_LIVE=1`:
  `tests/test_sync_codex_manifests.py` and
  `loom-code/tests/test_write_plan_station_text.py`: 75 passed, none skipped.
  `test_agy_plugin_validate_accepts_committed_plugin` passed for loom-code,
  loom-design and loom-workflow. The copy was unchanged afterwards.
- An earlier run of the first file, 37 passed, went by mistake to the shared
  worktree, because creating the copy had been blocked. Git showed no tracked
  or untracked change there afterwards. The coordinator states that it ended
  before the valid suite run below started.
- The complete suite was run by the coordinator, not by me. I read its output
  and the record it wrote.
  - Command in the record: `uv run --isolated --with-requirements
    requirements-package-tests.lock python scripts/run_package_tests.py
    --loom-family -q`.
  - Output: "package-tests: started", "package-tests: passed", exit code 0.
  - Record: `change_id` 2026-12-24-later-fix-fresh-agent, `result` "pass",
    `head_sha` 800a3f7985315bfe11ee7d4f1da692f7e572ded2 (the tested commit),
    `ran_at` 2026-12-24T02:35:57Z.
  - The coordinator states that `LOOM_AGY_LIVE=1` was set. Neither the output
    nor the record shows that setting or a test count; my own run above is
    the direct evidence for the live agy tests.
- An earlier suite run at 0126d55b1 gave no result: "HEAD moved during the
  package suite; no record written". The coordinator had committed the trial
  record while it ran. That was the coordinator's mistake, not a test failure.
