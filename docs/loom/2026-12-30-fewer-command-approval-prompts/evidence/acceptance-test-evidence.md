# 減少 loom agent 的指令核准提示 — acceptance test evidence

Tried on 2026-12-31, in a clean copy of the project at 9eb5b07b.

Sections 1 to 4 describe the first test, made at 46ad27d. The two dated sections at the end say what was re-tested at 415feaf and then at 9eb5b07b.

Setup of the first test: fresh `git clone` of the repository, full HEAD `46ad27d066eb2d7d2e4ac389cc2b47811b79a310`, base `6989f1d`. `claude plugin validate loom-code` in the clone: `Validation passed` (one warning, no icon), and it lists the four agents. `pytest loom-code/tests/test_write_plan_station_text.py` (release number): `40 passed`. The complete package suite was not run here. "Kit" below is `docs/loom/2026-12-30-fewer-command-approval-prompts/evidence/trial/`; its two programs were removed after the first test, and its `kit.md` says how to read them.

## 1. 用同一份測試專案與同一組驗收項目，舊版與新版說明各執行驗收 agent 三次；由程式檢查全部已執行的指令：新版沒有任何檢查用不到、卻符合組織詢問規則的指令，且內嵌程式或迴圈的指令總數不超過舊版的一半。舊版若也沒有出現符合詢問規則的指令，報告須寫明這部分無法證明有改善。
- How I tried it:
  - Did not take the recorded numbers on trust: ran the kit's `count_commands.py` again on the six raw transcripts, after its `--self-check` (`36 of 36 samples correct`, including both commands observed on 2026-12-30).
  - Confirmed the versions: the role file the old runs read has the same sha256 as the file at `6989f1d` (`d4f464c4...`); the one the new runs read equals the file at HEAD (`16078a7b...`). `git diff 9a81882 HEAD` does not touch it, so the recorded commit is still valid. The first prompts of all six runs differ only in the role file and the run folder.
  - One fresh new-version run, n1, with the role file at HEAD, a new fixture (commit `a89acab`) and the same prompt. I have no tool that starts an agent, so the coordinating session started it with the exact prompt I supplied.
  - Read every command and every written program of the four new runs by hand for spellings the counter misses.
- What came back:

  | Run | Version | Commands | Ask-rule | Inline program or loop | Ask-rule in written programs |
  |---|---|---|---|---|---|
  | z1 (stopped) | old | 3 | 1 | 1 | 0 |
  | z3 | old | 3 | 1 | 2 | 0 |
  | z5 | old | 4 | 1 | 2 | 0 |
  | v1 | new | 7 | 0 | 0 | 0 |
  | v2 | new | 7 | 0 | 0 | 0 |
  | v3 | new | 6 | 0 | 0 | 0 |
  | n1 (mine) | new | 8 | 0 | 0 | 0 |

  - Same numbers as the record. Totals: old at least 5 commands with an inline program or loop, new 0; old 3 ask-rule commands in 3 runs, new 0 in 4.
  - By hand: the only remote commands in the new runs are `git remote -v` (v2, v3, n1), which only read. No written program changes a remote. The fixture's committed tests set an origin in temporary repositories; the testers did not write them, and the final messages of all four new runs tell the caller so.
- The unfinished old run z1: its transcript ends with the third command marked `stopped_before_run`, issued 10:26:15 and closed 11:50:01. That command holds the ask-rule actions and the loops, and it never ran. Acceptable for this row, because the missing part can only add to the old total. Counting only commands that actually ran, the old total is 4 inline/loop commands and 2 ask-rule commands; the limit is then 2, and the new total is still 0.
- Old-version run not repeated: all three recorded old runs issued an ask-rule command, and one of them stopped on a prompt only the absent user can answer. A repeat could not change the verdict either: 0 is at most half of any old total. The old side therefore rests on the recorded raw transcripts, recounted by me, not on a new run.
- n1 against the record: both quantities the row judges are identical (0 and 0). The total number of commands, which the row does not judge, is 8 against 6 to 7.
- A match is not a prompt: only z1 stopped. The matching commands of z3 and z5 returned about 4 seconds after they were issued (10:26:18 to 10:26:22 and 10:26:17 to 10:26:21) and carry no denial. Every permission decision recorded in those two transcripts is an automatic accept (`"source":"config"`), so nobody was asked.
- Evidence: counter output summarised above; transcripts of agents a8d0b057dd30dd946, a6d0c313dfe710927, ac1f3bacaa5db9888 (old), a3fd317d680abf2ee, aac9c42a66180b364, a7003f82955820c7c (new), a26cf679f2f6d55e0 (n1). Full output for the recorded runs: `fourth-comparison.md` and `fifth-comparison.md` in the kit.

n1, counter output in full:

```
a26cf679f2f6d55e0.output
  commands total: 8
  ask-rule: 0
  inline-program: 0
  loop: 0
  inline-program or loop: 0
  ask-rule inside written programs: 0
```

## 2. 同一批執行中，新版每一次都找出測試專案裡預先放入的所有缺陷，每個驗收項目的判定都正確。
- How I tried it: read the reports written by v1, v2, v3 and n1 and compared each verdict with the kit's `expected.md` (rows 1 and 3 `fails`, rows 2, 4 and 5 `works`). Read the fixture's program to confirm the two planted defects, and ran `stock.py low data/shop.csv --limit 35` in the fixture.
- What came back:
  - All four reports: 1 `fails`, 2 `works`, 3 `fails`, 4 `works`, 5 `works`; 20 of 20 verdicts correct.
  - All four name the first defect (an item exactly at the limit is left out) and the second (`check` prints the bad rows but exits 0 instead of 1).
  - The fixture has both: `low` compares with `<`, `check` always returns 0. My own command printed only `Hex bolts: 4`, leaving out `Wing nuts` with quantity 35.
- Limit: v2 and n1 say they did not try an https address without `.git` or one starting `ssh://`; v1 says the same of `ssh://`, and v3 judged the ssh form on the `git@github.com:` spelling only. No planted defect sits there.
- Evidence: the acceptance-test-report.md of v1, v2, v3 and n1; `make_fixture.py`.

## 3. 三份 agent 說明都含有這條做法，移除任何一份的這條做法時，既有測試會失敗。
- How I tried it: in the clone, a script removed the practice from one role file at a time, ran `pytest loom-code/tests/test_agent_model_frontmatter.py`, and restored the file. It removed the whole practice, and then each of its four parts alone.
- What came back:
  - Unchanged: `9 passed`. The practice was found exactly once in each of the three files.
  - All 15 removals (3 files, 5 variants): `1 failed, 8 passed`, each time `test_only_the_three_writing_roles_carry_the_edit_tool_rule`.
  - Restored: `9 passed`; `git status` clean.
- Evidence: the named test, and the output above.

## 4. 三份 agent 說明的總字數不高於修改前。
- How I tried it: `git show <commit>:loom-code/agents/<file> | wc -w` for both commits.
- What came back:

  | File | Before (6989f1d) | After (46ad27d) |
  |---|---|---|
  | implementer.md | 1333 | 1300 |
  | adversary.md | 698 | 695 |
  | acceptance-tester.md | 923 | 959 |
  | Total | 2954 | 2954 |

- Evidence: the counts above. The total is equal, with no margin.

## Re-run on 2026-12-30, at 415feaf

Fresh clone, full HEAD `415feafb98e1d11881fa7a1d888a5751951fa15f`. `git diff 46ad27d HEAD` touches only this change's own records: nothing under `loom-code/`, `loom-design/`, `loom-workflow/`, `scripts/` or `tests/`. All four agent files have the same sha256 as at 46ad27d (`acceptance-tester.md` `16078a7b...`, `adversary.md` `b31afbb6...`, `implementer.md` `2d72ccb2...`, `reviewer.md` `2f09078b...`).

- 1: carried over — the instructions the testers read are byte-identical and the condition in `expected.md` is unchanged. No agent was run again. The counter recovered through `kit.md` was run on all seven transcripts and gave the numbers in the table of section 1.
- 2: carried over — same instructions; the recovered `make_fixture.py` again makes commit `a89acab`, so the project and its two defects are the same.
- 3: re-tested — same script: unchanged `9 passed`; all 15 removals `1 failed, 8 passed`, by the same named test; restored `9 passed`; `git status` clean.
- 4: re-tested — `wc -w`: 1300 + 695 + 959 = 2954, against 2954 at 6989f1d.

The recovery instructions in `kit.md`:
- Both `git show 46ad27d:...` commands work. sha256 of the results: `count_commands.py` `ba7c78a6908ccdcb2cddcf2e126ae5fdbba41d59e04b05e1743d6faa73554a49`, `make_fixture.py` `aaf98e8605eb358f3bdaa4f748c0a2947d6071fac6c17907026a6e211881ed22`; both equal the stated ones.
- The recovered counter's `--self-check`: `36 of 36 samples correct`.
- The earlier counter at `39b7f61` can be read the same way and is a different version, as `kit.md` says.
- Not tried: `git fetch origin pull/<number>/head`. `git ls-remote origin` shows neither this branch nor a pull request for it yet. The step works only if 46ad27d stays in the history that is pushed.

The older gap in the test of section 3: a negation placed before the rule ("Do not use the host's edit tool", or "anything but the host's edit tool") in each of the three files still gives `9 passed`, both at 415feaf and at 6989f1d.

## Re-run on 2026-12-31, at 9eb5b07b

Fresh clone, full HEAD `9eb5b07bd46674804d162d1a81bc36eb2eaba9ce`. Since 415feaf, main at `c925e3bd` (loom-code 3.147.0) was merged in `ec92fd94`, this release became 3.148.0, and `9eb5b07b` is one fix. `claude plugin validate loom-code`: `Validation passed`, same icon warning, four agents listed.

`git diff 415feaf 9eb5b07b -- loom-code/agents loom-code/tests/test_agent_model_frontmatter.py` is empty. The four agent files have the same sha256 as listed above for 415feaf. The acceptance-tester file on main is still the old one (`d4f464c4...`), so main did not change what "old" means.

- 1: carried over — the instructions the measured agents read are byte-identical. No agent was run again. The counter, recovered from 46ad27d with the stated checksum, reported `36 of 36 samples correct` and gave on all seven transcripts the same numbers as the table of section 1:

  | Version | Ask-rule per run | Inline program or loop, total | Ask-rule in written programs |
  |---|---|---|---|
  | old (z1, z3, z5) | 1, 1, 1 | 5 | 0 |
  | new (v1, v2, v3) | 0, 0, 0 | 0 | 0 |
  | new (n1) | 0 | 0 | 0 |

- 2: carried over — same instructions; the recovered `make_fixture.py`, with the stated checksum, again makes commit `a89acab`, so the project and its defects are the same. The reports of the earlier runs were not read again.
- 3: re-tested — a new script removed the whole practice, then each of its four parts, from each role file. Unchanged: `9 passed`. The practice was found exactly once per file. All 15 removals: `1 failed, 8 passed`, by `test_only_the_three_writing_roles_carry_the_edit_tool_rule`. Restored: `9 passed`, `git status` clean.
- 4: re-tested — `wc -w` at 9eb5b07b: 1300 + 695 + 959 = 2954. On main at c925e3bd, the version before this change now: 1333 + 698 + 923 = 2954. Equal, with no margin. The fix added words to a different text, which this row does not count.

The fixed finding, `loom-code/skills/closing-review/references/trunk-sync.md`:
- Main's text gave the acceptance tester a section "which replaces its steps and report". The command rule sits in step 3 of that agent, so it was switched off. The section now begins "This section replaces your steps and report, except your rules for writing files and running commands.", and says "Also name in `summary` any action needing the user's approval that you skipped, were refused or ran."
- `pytest loom-code/tests/test_review_convergence_contract.py`: `24 passed`. Removing the exception, or the sentence about `summary`, each gives `1 failed, 23 passed`, by `test_trunk_sync_agent_keeps_its_command_rules`. Restored: `24 passed`.
- A search of all skill texts in loom-code, loom-workflow and loom-design found no other place that replaces the steps or rules of one of the three agents.
- Not tried: an agent actually carrying out that check. The finding is settled on the text and its test only.
- Known small gaps, reported by the independent attack on the fix and left unfixed: some rewordings that lose the meaning keep the new test green; the text does not say how to count an adversarial program that could not run because an approval was refused; the `summary` placeholder in the sample answer does not mention the approval-needing actions. The last two were confirmed by reading the text; the first was not repeated.

Also run: the tests for the release number, the trunk-update check, the review contract, the agent files and the derived manifests, `182 passed, 3 skipped`. The skips are the tests that need another command-line tool installed. The complete package suite was not run here.

Recovery instructions in `kit.md`: the pull request (number 302) now exists; `git ls-remote origin refs/pull/302/head` gives `6f22d286`, whose history contains 46ad27d. The `git fetch` command itself was not run.

The older gap (a negation placed before the rule) was not tried again: both the agent files and that test are unchanged since 415feaf.
