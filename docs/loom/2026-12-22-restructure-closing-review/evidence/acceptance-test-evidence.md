# Restructure closing-review checks and guidance — acceptance test evidence

Tried on 2026-12-23, in a clean copy of the project at f808062ff6c5f0f86caa9e7eff520d569cff7202.

Sections 1 to 10 record the first run, at 3ecf39f668d581acba322d34aa8d223d056a6f9e. The five "Re-run"
sections, at 78ede52b1, 4136ff92d, 2ab078d6e, 093ccf34c and f808062ff, say for each line whether it was tried again; where they differ, the latest holds.

Base for every comparison up to 78ede52b1: `origin/main`, 8b9f4e31a. The later re-runs use b3d9398cd. The rule map was written at cd2e15cd6, whose
`loom-code/skills` tree is identical to the base (`git diff --stat` between them is empty).

## Setup
- Fresh `git clone` into a temporary directory, checked out at the test commit; `git status` was clean before and after every run.
- `loom-code/scripts/loom-python --ready --script checked_readonly.py contract --require 2.1` (README command) returned `"status": "passed"`, `"compatible": true`, exit 0.
- `loom-python --ready finalize-review --help` printed the new `--check` text, exit 0.
- Version 3.112.0 is in all four manifests and in the four READMEs that state it.
- Not tried: `claude plugin install` and its Codex, agy and OpenCode counterparts. Running those tools was forbidden.
- Throwaway repositories each had their own `.git`. Nothing was written into the tested repository or its `.git/loom`.
- For the throwaway-repository scripts and the 61-file test run, `codex`, `claude` and `agy` on PATH were replaced by a stand-in script that logs its launch and exits 3.
- CORRECTION, found during the re-run: the other three test groups of the first run did not have the stand-ins on PATH. One of them held `tests/test_sync_codex_manifests.py`, whose `test_agy_plugin_validate_accepts_committed_plugin` runs `agy plugin validate <plugin folder>`. `/opt/homebrew/bin/agy` is installed and all 134 tests passed with none skipped, so the real `agy` ran three times, against the instruction. It was given local folder paths only and no review was started. Whether it used the network was not checked. The re-run, with the stand-ins on PATH, logged no other launch from any of these test files.
- `UV_OFFLINE=1` was set for every test run.

## 1. 派出審查者之前可以先檢查審查資料：審查角度不一致、審查者人數不足、選了外部審查卻沒有列入，以及測試指令格式錯誤，都會被指出原因。這項檢查不執行測試，也不產生審查證明。
- How I tried it: a repository with a feature, a pytest program, a Java program and `second-vendor selection-confirmed: codex` in its plan. The suite and the pytest program each write a marker file when they run. Each input went through `loom-python --ready finalize-review <id> --input <json> --check`.
- What came back:

| Input | Exit | Reason printed |
|---|---|---|
| valid, reviewers without verdicts | 0 | `the review input is valid. Nothing was executed ... This is not review evidence.` and a NOTICE that the Java program needs a reviewer confirmation |
| lenses `code` and `docs` | 1 | `outside and incumbent verdicts must use the same review lens` |
| one reviewer, outside one not listed | 1 | `two distinct reviewers are required` and `selected outside vendor has no reviewer verdict` |
| two incumbents, outside one not listed | 1 | `selected outside vendor has no reviewer verdict` |
| the same reviewer id twice | 1 | `two distinct reviewers are required` |
| lens `coed` | 1 | `unknown review lens 'coed'; use one of code, design, docs, ...` |
| `python3 <pytest file>` | 1 | `defines pytest tests that a bare python run never calls; record python -m pytest ...` |
| command with a pipe | 1 | `contains shell metacharacters` |
| misspelt program path | 1 | `artifact must exist in the selected commit` and the program that is missing |
| `python3 -m pytest` with no path | 1 | `command must name its artifact argument` |
| `env A=1 python3 -m pytest ...` | 1 | `command must execute the artifact directly` |
| `go vet <file>` | 1 | `is a go command but not in its accepted form` |
| several mistakes together | 1 | four separate BLOCK lines in one run |
| a program left out | 1 | `every adversarial program ... must be supplied; missing: ...AttackTest.java` |
| input is not JSON | 2 | `cannot read review input` |
| uncommitted change | 1 | `commit functional content before finalizing review` |

- After all of them: no marker file, no `attestation.json`, no `.git/loom`, clean `git status`.
- With no outside reviewer selected, two reviewers with lenses `code` and `docs` pass the check (exit 0). The one-lens rule applies only to an outside selection, before and after this change.
- Evidence: captured output above; `test_finalize_check_mode.py` passed.

## 2. 外部審查的同意紀錄可以先檢查；填錯時會指出原因，而且不會啟動外部工具或送出任何內容。
- How I tried it: `loom-python --ready --script external_review.py ... --check-consent` with one complete record and 12 wrong ones. Each wrong one also went through the real run.
- What came back: the complete record gave exit 0, `consent-record-complete`, `Nothing was launched, and this check itself grants no authorization.` Every wrong one gave exit 1 with these details:

| Wrong record | Detail |
|---|---|
| quote does not name the tool | `authorization_source.quote must name the executor 'codex' in the user's own words, kept verbatim; if the user instead accepted a suggestion, authorization_source.kind is 'accepted-selection'` |
| unknown kind | `authorization_source.kind must be 'direct-user-request' or 'accepted-selection'` |
| another tool was accepted | `authorization_source.selection must be the executor 'codex' the user accepted` |
| no target | `authorization_source.target must name the active review target` |
| not approved | `approved must be true, ...` |
| record for another executor | `executor must equal the requested executor 'codex'` |
| record for another folder | `review_root must equal the requested scope ...` |
| one fact not shown | `disclosures.vendor_egress must be true, ...` |
| effort differs | `effort must equal the requested effort 'high', unless ...` |
| family differs | `family must equal the requested family 'openai'` |
| broken file, missing file | `the consent record must be a readable JSON object` (the same text for both) |

- Leaving out model and effort gave `--model, --effort and --family must all be given`.
- The launch log stayed empty for every check and every refused real run.
- Control: a complete record on the real run did start the stand-in (`codex app-server` appeared in the log), so the log does detect launches.
- Evidence: captured output; `test_external_review.py` and `test_abuse_check_consent_record.py` passed.

## 3. 這次變更自己的對抗測試沒有全部列入時，檢查程式拒絕產生審查證明；在同一份內容上跑過並失敗的測試被換掉或拿掉時，也會拒絕。原本就能通過的正常輸入仍然通過。
- How I tried it: real `finalize-review` runs in throwaway repositories.
- What came back:

| Case | Exit | Result |
|---|---|---|
| one of two stored programs supplied | 1 | `missing: .../test_bad.py` |
| no program supplied | 1 | `the adversarial step left no outcome` |
| `no_program` claimed although programs are stored | 1 | `a no-program outcome contradicts ...` |
| both supplied, one fails | 1 | program output shown; its path recorded in `.git/loom/failed-programs/<digest>.json` |
| failed one then dropped | 1 | `missing: .../test_bad.py` |
| content fixed, both supplied | 0 | attestation written |
| reused repository test fails, then swapped for a passing one | 1 | `tests/test_a.py ran and did not pass on this same content but is not supplied; supply it again or fix it through Build` |
| the same swap under `--check` | 1 | same reason |
| the same test dropped with a `no_program` claim | 1 | same reason |
| the same test supplied again and passing, another added | 0 | attestation written |
| command that selects no test (`-k nothing`), then corrected | 1, then 0 | the corrected command is accepted |
| real no-program outcome | 0 | attestation written |
| pytest with a `conftest.py`, plain Python and shell programs | 0 | attestation written; `conftest.py` not demanded |

- Base version on the same swap: exit 0, attestation written. The gap was real and is now closed.
- Accepted limit, confirmed: `/no/such/python3 -m pytest tests/test_a.py` never starts, nothing is recorded, and swapping in `test_b.py` then gives exit 0.
- Accepted limit, taken from the plan and the code comment and not tried: a check hidden in a support file's assignment is not demanded.
- Evidence: captured output; `test_finalize_program_swap.py`, `test_abuse_failed_program_swap.py`, `test_abuse_probe_support_file.py` passed.

## 4. 完整測試和驗收可以同時進行，驗收報告等測試結束後才提交；測試失敗並修正後，驗收會依修正內容更新。
- How I tried it: followed `build/references/integration.md` steps 4-5 and `closing-review/references/acceptance.md` in a throwaway repository whose suite takes 8 seconds and at first fails on a defect.
- What came back:
  - The suite started. A tester clone tried a line and wrote its report outside the repository. The suite was still running and `git status` was empty.
  - The suite ended with exit 1. Nothing had been committed and no suite record was written.
  - After the fix was committed, the suite and the re-test ran together. The suite passed and was recorded.
  - The report was then placed and committed. `--check` gave exit 0. `finalize-review` gave exit 0 and `reused the package suite run at 3317803...`, so committing the report did not force another suite run.
  - A report naming the commit before the fix was refused: `functional content differs between the tested commit ... and the reviewed commit ...`.
  - A commit made while the suite ran voided that run: `HEAD moved during the package suite; no record written`.
- This acceptance test itself ran while the complete suite was running in the change's worktree, with its files kept outside that worktree.
- Evidence: captured output; `test_simplified_station_text.py`, `test_review_convergence_contract.py`, `test_suite_run_reuse.py` passed.

## 5. 修正之後，只有受影響的驗收條件要重新操作，其餘可以沿用上次結果，並在報告中標明；無法判斷是否受影響時要重新操作。
- How I tried it: read the rule as a fresh reader, then applied it to the repository of line 4.
- What came back:
  - `agents/acceptance-tester.md` step 7: re-test only the rows the fix could affect, mark every other row `carried over — <one-line reason>`, and "any doubt means re-testing that criterion in full". This step has the same wording at the base.
  - `acceptance.md` hands the tester the earlier files and the fix's commit range on a re-dispatch, and names a failed suite and a later trunk sync as re-test cases. The suite and sync cases are new.
  - The demo report had one row `re-tested` and one `carried over — the fix did not touch the value`. `finalize-review` accepted it and recorded both lines as `works`.
- Limit: no script reads the carried-over mark (`carried over` does not occur under `loom-code/scripts`). I did not watch a separate agent perform a re-run.
- Evidence: the texts named above; captured output of line 4.

## 6. closing-review 和 build 最後檢查步驟的說明依執行順序排列；外部審查、Xcode 結果和恢復中斷工作的規則，只在遇到時才讀。
- How I tried it: read from `closing-review/SKILL.md` and `build/SKILL.md`, opening only what the text says to open, for an ordinary change and for each rare case.
- Order:
  - closing-review: content and skips, sync and Build check, acceptance testing, reviewers, finalize, handoff.
  - Build: sync, adversary, fix findings and run programs, suite, acceptance testing during the suite.
- Rare cases, each reached from a stated condition:

| Case | Where the reader is sent |
|---|---|
| outside reviewer selected | `external-dispatch.md`; "With no selection, do not load that procedure" |
| completed Xcode result | `native-confirmations.md` |
| program neither `.py` nor `.sh`, or `unittest` | `probe-evidence.md` |
| missing item | `absence-recovery.md`; in Build, `recovery.md` |
| finalization refuses | `refusal.md`, then the round rules in `convergence.md` |
| findings to fix | `fixes.md`; in Build, `fix.md` |
| suite still running or failed | `acceptance.md`, last paragraph |
| skipped step | list in `closing-review/SKILL.md` §1 and `build/SKILL.md` §1 |

- Why only partly. Some rare rules are still in files that are read every time:
  - `closing-review/references/convergence.md:45-48`: the retry rule for an outside reviewer, about 37 words. This file is read before every first review.
  - `build/references/adversarial.md`, first paragraph of "Native evidence and hand-off": the Xcode result rules, 65 words. The adversary reads this file in every run. The paragraph above it, on reused Swift files, is 63 more words.
  - Both were there before the change. The rule map marks them as rare (CV-45a, CV-46a, BA-202a) and leaves them in place. A pinned test holds the convergence sentences there.
- Evidence: file and line above; `test_build_*`, `test_closing_review_recovery_rules.py` passed.

## 7. 一般情況下，主 agent 在 closing-review 要讀的說明字數比修改前少，loom-code 的說明總字數也比修改前少。
- How I tried it: Python `str.split` over exported copies of both commits.
- What came back:

| Measure | Base | Test commit | Change |
|---|---|---|---|
| every `.md` under `loom-code/skills` (94 files both times) | 53,979 | 53,974 | -5 |
| ordinary closing-review path, files each version tells the main agent to read | 7,063 (10 files) | 3,856 (7 files) | -3,207 |
| the same 7 files in both versions | 4,124 | 3,856 | -268 |
| closing-review folder | 10,145 | 10,158 | +13 |
| build folder | 6,833 | 6,789 | -44 |
| external-review folder | 2,049 | 2,075 | +26 |
| `loom-code/agents` (not a skill) | 4,505 | 4,525 | +20 |

- Skills plus agents: 58,484 to 58,499, +15. The user's two earlier word-count intents measured "skills 和 references", which excludes agents, so the verdict uses that scope.
- Most of the 3,207 is three files the main agent is no longer told to read: the lens definitions (1,926), the report template (776) and the probe-evidence rules (237). The reviewer and the tester still read the first two.
- Evidence: counts above.

## 8. 兩個站原有的每一條規則，都能指出現在寫在哪裡，或由哪一支程式檢查；由程式檢查的，有實際執行的結果或測試證明。
- How I tried it, in three ways:
  - A script over all 531 rows: every source range exists, no "kept in" or "duplicate of" points to a missing row, and the source lines no row covers are titles, headings, frontmatter, closing gate marks, separators and README usage text. The Build copies of three host files are covered by their closing-review rows.
  - The script flagged 62 rows with little of the original wording left. I read each one against the new text and found the rule in every case.
  - A hand-picked sample of 82 clauses: 57 kept or moved across every reference file and trigger class, and all 25 marked `TEXT REMOVED`. I looked for the rule's own words at the place the map names.
- What came back: 81 found by exact phrase. The other one, BZ-8a, is present; my search phrase was wrong ("the same input one character different").
- Script-carried rules: the map names functions, not tests, so I ran the tests that cover them. 61 files gave 937 passed and 3 failed. The 3 failures were mine: `test_build_recovery_rules.py` opens files relative to the repository root and I had started pytest elsewhere. From the root it gave 3 passed.
- Map slips found, neither hides a rule: CS-104a names the "fixes row" although refusal has its own row; GR-4a has carrier `T` where the legend has `text`.
- Evidence: script results and test names above.

## 9. 使用者的三個決定點、外部審查的同意規則、審查者的人數與獨立性、審查輪數和重試上限，都和修改前相同。
- How I tried it: compared both versions' decisions on generated inputs, then compared the texts.
- What came back:
  - Consent rule: 200,000 random records, 200,000 the same, 0 different. 471 were accepted by both, the rest refused by both.
  - Outside reviewer composition: 2,324 combinations of one to three reviewers, all with the same reason.
  - Decision points: no difference in `loom-code/contract`, `write-plan`, `ship`, `hooks`, `agents/reviewer.md` or `dispatch_profile.py`.
  - Reviewer count: `required_reviewer_count` is not in the diff. The guidance still requires distinct fresh-context reviewers and no default floor.
  - Rounds and retries: the diff of `convergence.md` only adds the paragraph moved from `refusal.md`. Three digests, one retry and no Round 4 are unchanged.
- Evidence: differential results and diffs above; `test_second_vendor_policy.py`, `test_dispatch_profile_*`, `test_loom_attestation.py` passed.

## 10. 完整測試通過。
- How I tried it: only the tests that cover this change. The complete suite was left to `finalize-review`. Its command is `uv run --isolated --with-requirements requirements-package-tests.lock python scripts/run_package_tests.py --loom-family -q`.
- What came back (the groups overlap, so the numbers must not be added):
  - new and changed test files: 353 passed;
  - the 61 files of line 8: 937 passed, plus 3 after correcting my working directory;
  - capability boundary, role, manifest sync and README navigation tests: 134 passed;
  - version metadata, manifest sync, profile resolver and suite reuse tests: 181 passed.
- The 61-file run started no stand-in (log count 1 before and after). The 134-test group ran the real `agy` three times; see the correction under Setup.
- Evidence: results above. I did not see the result of the complete suite.

## Existing data
- An attestation the base version wrote with one of two programs left out: the new version's `validate_attestation` returned no objection, and the file was unchanged.
- The same incomplete input given to the new `finalize-review` was refused. The complete input passed and reused the suite record the base version had written.
- New file: `<git common dir>/loom/failed-programs/<content digest>.json`, a JSON list of program paths. It appeared only after a program started and did not pass, never showed in `git status`, and was still there after the program passed.
- No code under `loom-code`, `loom-workflow` or `loom-design` deletes that list. Tests cover sharing between worktrees and refusal of a damaged list.

## Constraint check
- Commits 39c7863dc and ceb2d8cc1 each change `external_review.py` together with a few lines of `skills/external-review/SKILL.md`. The other checker and guidance commits are separate, apart from `--help` text inside the checker.

## Re-run on 2026-12-22, at 78ede52b1
Fix checked: `git diff 3ecf39f66 78ede52b1`, 11 files: the rule map, the tester contract, six skill
files and three text tests. `git diff --quiet` between the two commits reports no difference in
`loom-code/scripts`, `contract`, `hooks`, `skills/external-review`, the intents, `closing-review/SKILL.md`,
`acceptance.md`, `reviewer-dispatch.md`, `refusal.md` and `integration.md`.
Setup check repeated in the clone at the new commit: `contract --require 2.1` passed; clean `git status`.
The stand-ins were on PATH for every test and script of this re-run that could start an outside tool.

- 1: carried over — the checker scripts and `reviewer-dispatch.md`, which says when to run the check, are identical.
- 2: carried over — `external_review.py` and `skills/external-review` are identical. The fix edits `external-dispatch.md` only in its retry paragraph; the `--check-consent` sentences are untouched.
- 3: carried over — the checker scripts are identical, and none of the three changed tests covers this line.
- 4: re-tested — the tester contract and Build's hand-off text changed. The whole demo of section 4 was run again in a new repository, with the same results: work during the suite, failure with nothing committed, fix and re-test, report committed after the pass, `reused the package suite run at cceac098...`, stale report refused, early commit voids the suite run.
- 5: re-tested — the tester contract changed. It lost only the introductory words saying step 7 checks each reason against the commit range; step 7 itself still says "check each reason against the fix diff; any doubt means re-testing that criterion in full", and `acceptance.md` still passes the earlier files and the range. This re-run followed the rule for real: three rows carried over after checking the diff, seven re-tested. The demo report with one `carried over` row was accepted again.
- 6: re-tested — read again from both entries, for the ordinary change and the rare cases in the table of section 6.
  - `convergence.md` now says only "For an outside reviewer, follow the external-dispatch procedure instead." The full retry rule is in `external-dispatch.md`, reached from the external gate in the entry.
  - `adversarial.md` now holds a pointer: "For a reused Swift file or a completed Xcode result, first read Swift and Xcode evidence". The rules are in the new `swift-evidence.md`.
  - Build's hand-off no longer repeats the station sequence; `recovery.md` says to name it in the handoff.
  - Still in files read every time: the pointers and triggers, the external gate's short summary in the entry, and one sentence in `finalization.md` about copying an optional `source_to_test` or `native_run` mapping.
  - Accepted limit: `agents/reviewer.md` keeps its Xcode section, about 60 words, in every review. It is an agent contract outside the two stations.
- 7: re-tested — Python `str.split`, same script:

| Measure | Base | 78ede52b1 | Change |
|---|---|---|---|
| every `.md` under `loom-code/skills` (94, then 95 files) | 53,979 | 53,963 | -16 |
| `loom-code/agents` | 4,505 | 4,517 | +12 |
| skills plus agents | 58,484 | 58,480 | -4 |
| ordinary closing-review path (10, then 7 files) | 7,063 | 3,828 | -3,235 |
| the same 7 files in both versions | 4,124 | 3,828 | -296 |
| closing-review folder | 10,145 | 10,146 | +1 |
| build folder | 6,833 | 6,790 | -43 |

- 8: re-tested — 531 rows, every source range valid, no row naming a missing row. The low-overlap list gained seven rows (BS-118a, CV-38a, CV-45a, CV-46a, CV-48a, ED-79a, NC-13b); each was read and its rule found.
  - Sample enlarged to 92 clauses and 110 phrases, all found. It includes all 29 clauses marked `TEXT REMOVED` and every clause the fix moved or changed.
  - Reachability of those: outside retry, user authorization, second failure and refill breaker from the external gate; reused Swift and Xcode from the pointer in `adversarial.md`; the unsupported-collector rule for other languages stays in `adversarial.md`; provenance inspection stays in `native-confirmations.md`.
  - The two wrong map cells, CS-104a and GR-4a, are corrected.
- 9: re-tested — the retry text moved. Outside retry is still once per digest and reviewer, still a newly authorized review with a fresh preflight, still not a review round, and a second failure still ends in `EXECUTION_FAILED`. The three-digest limit and "never dispatch Round 4" are unchanged. The differential was run again: 200,000 of 200,000 consent records and 2,324 of 2,324 reviewer combinations the same.
- 10: re-tested — 76 test files under `loom-code/tests`, including the three changed ones: 1,263 passed. Six files under `tests/`: 176 passed with the three `agy plugin validate` cases left out. On a first attempt those three failed; they had started the stand-in, which always exits 3. They were not verified in this re-run. The station reports that the complete suite passed at 78ede52b1; I did not see that result myself.
- Constraint "測試時不執行 agy": NOT KEPT. The real `agy` ran nine times as `agy plugin validate <plugin folder>`, three times per run of `test_agy_plugin_validate_accepts_committed_plugin`.
  - Three were mine, in the first run (see the correction under Setup).
  - Six are reported by the station: both complete suite runs of this change, at 3ecf39f66 and 78ede52b1, passed with `/opt/homebrew/bin/agy` on PATH, so the test did not skip.
  - The station reports that the test predates this change (#52, 2026-09-25) and that `~/.gemini/antigravity-cli/log` has no file newer than 2026-12-01.
  - No review through `agy` was started. Whether `agy` used the network was not checked.
  - The station says any remaining suite run of this change will hide `agy` so the test skips, and `finalize-review` reuses the recorded pass while the content is unchanged.
- Existing data: carried over — the code that reads and writes it is identical.
- Commits: no commit on the branch now changes `loom-code/scripts` together with a skill or agent `.md`. The two mixed commits were re-split: eeb82c7f2 and 41b626b86 hold the code, 4b0612a20 and 19379d9c7 the guidance.

## Re-run on 2026-12-22, at 4136ff92d
Main moved to b3d9398cd (#241, Chinese and Japanese principles) and was merged. Diff checked: `git diff 78ede52b1 4136ff92d`.
Besides this change's own report and evidence, it holds #241's change folder and intent, version lines, both changelogs,
`loom-code/scripts/loom_checker/rule_checks/standing.py`, the same rule in `loom-design/scripts`, and two `loom-design` test files.

Setup check repeated: fresh checkout at the commit, clean `git status`, `contract --require 2.1` passed (contract 2.3.1).
`agy`, `codex` and `claude` were all absent from PATH in every run of this re-run.

Merge check, nothing lost from either side:
- Main's side: b3d9398cd is an ancestor of the commit. Of the files main changed, only 10 differ from main at the merge: the root README, four manifests, three plugin READMEs, the changelog and `test_write_plan_station_text.py`. All 10 are files this change also edits.
- This change's side: the added and removed lines of `git diff 8b9f4e31a 78ede52b1` and `git diff b3d9398cd 4136ff92d` are the same, except that removed version lines now say 3.111.1 instead of 3.111.0.
- `loom-code` is 3.112.0 in all four manifests and `loom-design` 2.33.1 in all four. The `loom-code` changelog holds 3.112.0, 3.111.1 and 3.111.0 in that order. No conflict markers in the changelog or READMEs.

What the merge can reach: `git diff --quiet 78ede52b1 4136ff92d` reports no difference in `loom-code/skills`, `agents`, `contract` and `hooks`,
nor in `loom-code/tests` and `tests`. The one changed checker file, `rule_checks/standing.py`, is imported only by the handler of the
separate `standing` command (searched by module and function name), not by `finalize-review`, the consent check or the attestation code.

- 1: carried over — the review-input check does not use the changed file; `reviewer-dispatch.md` is identical.
- 2: carried over — `external_review.py` and `skills/external-review` are identical.
- 3: carried over — `finalize-review`, the attestation code and the failed-program list are identical.
- 4: carried over — both stations' guidance, the tester contract and the report and suite-reuse code are identical.
- 5: carried over — step 7, `acceptance.md` and the report check are identical. This re-run is a further real use: eight rows carried over, two re-tested.
- 6: carried over — no guidance file changed.
- 7: re-tested, because the base moved. `loom-code/skills` and `loom-code/agents` are identical in 8b9f4e31a and b3d9398cd. The script was run again on exports of b3d9398cd and 4136ff92d: skills 53,979 to 53,963; agents 4,505 to 4,517; both 58,484 to 58,480; ordinary path 7,063 to 3,828; the same 7 files 4,124 to 3,828; closing-review 10,145 to 10,146; build 6,833 to 6,790.
- 8: carried over — the two stations' guidance, the rule map and every checker file except `standing.py` are identical, and the rule map does not name `standing`.
- 9: carried over — the guidance and code for decision points, consent, reviewers and rounds are identical, in main as well as in this change.
- 10: re-tested, because merged code is new here. All runs started at the repository root:
  - 19 files under `loom-code/tests` for `finalize-review`, consent, attestation, suite reuse, `standing`, station text and version numbers: 551 passed.
  - six files under `tests/`: 176 passed, 3 skipped with "agy CLI not on PATH".
  - `loom-design/tests/principles`: 71 passed. `loom-design/tests/spec/test_capture_intent_contract.py`: 34 passed.
  - The complete suite was still running for this commit when this was written; its result was not seen.
- Constraint "測試時不執行 agy": the count stays at nine from the earlier runs. The station says the complete suite now running has `agy` hidden from PATH.
- Existing data: carried over — the code that reads and writes it is identical.

## Re-run on 2026-12-22, at 2ab078d6e
Fix checked: `git diff 18d74c0df 2ab078d6e`, 7 files: `command_handlers/finalize.py`, `probes.py`, one changelog sentence, a blank
line in `closing-review/README.md` and three test files. Between 4136ff92d and 18d74c0df only this report and evidence changed.
Setup check repeated: fresh checkout, clean `git status`, `contract --require 2.1` passed (contract 2.3.1).
`agy` was absent from PATH in every run. `codex` and `claude` were stand-ins or absent; none was launched.
"Before" is 18d74c0df and "base" is b3d9398cd.

- 1: re-tested — the whole of section 1 again, same results: the valid input exits 0, every wrong input is refused with its reason, no marks, attestation or `.git/loom`. After the deleted control-character checks: a NUL or a lone surrogate in the artifact path gives exit 2 and "loom_checker internal error: ValueError: embedded null byte" (or `UnicodeEncodeError`), under `--check` as in the real run. A NUL in the command is still refused with a reason ("command must execute the artifact directly").
- 2: carried over — `external_review.py` and `skills/external-review` are identical. Only one parameter case of `test_external_review.py` was removed; the file still passes.
- 3: re-tested — PARTLY. Everything in section 3 was run again with the same results. New cases, each in its own throwaway repository:

| Case | Base | Before | 2ab078d6e |
|---|---|---|---|
| Reviewer case 1: `test_inherited.py` holds only `class Defect(Cases, unittest.TestCase)`, fails under pytest, then is dropped | exit 0, attested | exit 0, attested | refused, names the file |
| Reviewer case 2: a real failing Xcode result (Xcode 27.3, 1 failed, 1 passed) of a Swift test on the trunk, then dropped with a no-program claim | exit 0, attested | exit 0, attested | refused, names the file; it is in the failed list |
| Xcode bundle that does not exist | refused | refused | refused, not recorded as failed |
| pytest with conftest, plain python and shell programs; real no-program outcome; corrected command | not run this time | not run | exit 0 |
| `helpers.py`, `conftest.py`, `__init__.py` with concern lines, not supplied | exit 0 | exit 0 | exit 0 |
| A: `shared_cases.py` (class with a `test_value` method) stored beside a passing inheriting test, not supplied | exit 0 | refused | REFUSED |
| B: same class in `test_shared.py`, not supplied | exit 0 | refused | REFUSED |
| C: `test_helpers.py` with one helper function and no test, not supplied | exit 0 | exit 0 | REFUSED |
| A, B or C supplied with `python3 -m pytest <file>` | not tried for A and B; C refused, exited 5 | refused, exited 5 | refused, exited 5, and added to the failed list |
| A, B or C supplied with `python3 <file>` | exit 0 | exit 0 | exit 0 (nothing in the file is run) |
| D: the file of case 1 fails under pytest, then is supplied again as `python3 <file>` | exit 0, attested | not run | exit 0, ATTESTED, although no test ran and the defect is still there |

  - A to C are inputs that finalized on the base version and are now refused. C is new with this fix; A and B were already refused before it. The refusal says to supply the file "with its command" and does not say that only a plain Python command can pass.
  - D existed on the base version. The refusal of a bare Python run looks for top-level `test*` functions and `Test*` classes only, so inherited tests escape it.
- 4: re-tested — the demo of section 4 again in a new repository, same results: work during the suite, failure with nothing committed, fix and re-test, suite run reused, stale report refused, early commit voids the suite run.
- 5: re-tested — the demo report with one `carried over` row was accepted again. This re-run: two rows carried over, eight re-tested.
- 6: carried over — the only guidance-folder change is a blank line in a README that no station entry tells the agent to read.
- 7: re-tested — recounted on exports of b3d9398cd and 2ab078d6e, same numbers as at 4136ff92d: skills 53,979 to 53,963; skills plus agents 58,484 to 58,480; ordinary path 7,063 to 3,828.
- 8: re-tested — 531 rows, no bad source range; 92 clauses and 110 phrases sampled, none missing. The checks behind the program-enforced rules pass (line 10).
- 9: re-tested — 200,000 of 200,000 consent records and 2,324 of 2,324 reviewer combinations judged the same as base. The guidance for decision points, rounds and retries is identical.
- 10: re-tested — 54 test files under `loom-code/tests` for finalize, check mode, probes, Xcode results, consent, suite reuse and station text: 884 passed. A first run had 7 failures (877 passed); one was seen to be `go` missing from the reduced PATH, and all passed once the tools were present. Six files under `tests/`: 176 passed, 3 skipped with "agy CLI not on PATH".
  - The complete suite was still running for this commit when this was written. The station reports that it passed at 4136ff92d.
- Changelog sentence on output that is not valid UTF-8: true. A program printing bytes ff fe and exiting 0 fails on base ("codec can't decode") and passes now.
- Existing data: re-tested — the attestation written by base is still valid and unchanged, base's suite record is reused, and an incomplete input is refused. The failed list now also receives a failed Xcode result.
- Constraint "測試時不執行 agy": the count stays at nine. The station relays that the user was told and answered on 2026-12-22 「可以合併，測試下一批改」, to the question whether the nine runs are acceptable for merging and whether the test should run `agy` only on explicit request.

## Re-run on 2026-12-22, at 093ccf34c
Fix checked: `git diff 2ab078d6e 093ccf34c`, 4 files: `loom_checker.py` (help text), `command_handlers/finalize.py`, `probes.py` and
`test_finalize_program_swap.py`. `declared_tests` replaces the name rules: it runs `pytest --collect-only` on a file that only imports,
defines and assigns, or is a `conftest.py`. No skill, agent, contract, hook or `external_review.py` change.
Setup check repeated: fresh checkout, clean `git status`, `contract --require 2.1` passed (contract 2.3.1).
`agy` was absent from PATH in every run. `codex` and `claude` were stand-ins or absent. The run went past midnight into 2026-12-23.
Base is b3d9398cd. Cases A to D have the letters of the table in the previous section.

- 1: re-tested — the whole of section 1 again, same results. Collecting a support file imports it: a helper with `MARK = open(..., "w")` at top level created that file during `--check`. The test in the same store did not run, no attestation or record was written, and `git status` stayed clean without a `.gitignore`.
- 2: carried over — `external_review.py`, its tests and `skills/external-review` are identical.
- 3: re-tested — PARTLY, because of case E. All of section 3 was run again with the same results, plus these, each in its own throwaway repository:

| Case | Base | 093ccf34c |
|---|---|---|
| Reviewer case 1: inherited test fails, then the file is dropped | exit 0, attested | refused, names the file |
| Reviewer case 2: real failing Xcode result, then dropped | exit 0, attested | refused, names the file |
| A `shared_cases.py`, B `test_shared.py`, C `test_helpers.py`, not supplied | exit 0 | exit 0, all three |
| Plain script `plain.py` not supplied / supplied | exit 0 / not measured | refused / exit 0 |
| `conftest.py` with `sys.path.insert` and the helper it makes importable, not supplied | exit 0 | exit 0, also under `--check` |
| `helpers.py`, `conftest.py`, `__init__.py`, not supplied | exit 0 | exit 0 |
| Passing `unittest.main()` script as `python3 <file>` | exit 0 | exit 0 |
| D, file only imports, defines and assigns: fails under pytest, supplied again as `python3 <file>` | refused, but only by an import error of the demo | refused: "holds tests that a bare python run never calls" |
| D, file also calls `sys.path.insert`: same steps | exit 0, attested | exit 0, ATTESTED (accepted limit) |
| E: `checks.py` with `def check_value(): assert 1 == 2`, run as `python3 -m pytest -o python_functions=check_ <file>`, fails and is recorded; then dropped | exit 0, attested | exit 0, ATTESTED, with the file still in `.git/loom/failed-programs` |
| E: `checks.py` never supplied | not measured | exit 0 under `--check` |
| No Python program supplied and `python3` without pytest: `helpers.py` not supplied | exit 0 | refused; exit 0 once pytest is present |
| NUL in an artifact path | exit 2, internal error | exit 2, internal error, nothing attested |

  - E at 2ab078d6e: also exit 0, attested. So the redesign did not cause it.
  - Why E passes: the list of failed programs goes through the same `demanded` filter as unsupplied files. That filter collects with pytest's defaults, not with the command that failed, gets 0 items and calls the file a support file.
  - The intent says a test that ran and failed on the same content is refused when dropped. E ran one test and it failed.
- 4: re-tested — the demo of section 4 again, same results.
- 5: re-tested — the demo report with one `carried over` row was accepted again. This re-run: two rows carried over, eight re-tested.
- 6: carried over — no guidance file changed.
- 7: re-tested — recounted, same numbers: skills 53,979 to 53,963; skills plus agents 58,484 to 58,480; ordinary path 7,063 to 3,828.
- 8: re-tested — 531 rows, no bad source range; 92 clauses and 110 phrases sampled, none missing.
- 9: re-tested — 200,000 of 200,000 consent records and 2,324 of 2,324 reviewer combinations judged the same as base.
- 10: re-tested — the same 54 test files under `loom-code/tests`: 886 passed. Six files under `tests/`: 176 passed, 3 skipped with "agy CLI not on PATH". The complete suite was still running for this commit when this was written. The station reports that it passed at 2ab078d6e.
- Existing data: re-tested, same results as in the previous re-run.
- Constraint "測試時不執行 agy": the count stays at nine; the user's answer above stands.

## Re-run on 2026-12-23, at f808062ff
Why: the station relays that the user answered the open question on 2026-12-23 with 「同意拿掉例外」.
Fix checked: `git diff 093ccf34c f808062ff`, 3 files: `command_handlers/finalize.py`, `probes.py`, `test_finalize_program_swap.py`.
Every program in the failed list must now be supplied. A pytest run that exits 5 with exactly "collected 0 items" is refused but not recorded.
Setup check repeated: fresh checkout, clean `git status`, `contract --require 2.1` passed.
`agy` was absent from PATH in every run; `codex` and `claude` were stand-ins or absent. Base is b3d9398cd.

- 1: re-tested — the whole of section 1 again, same results.
- 2: carried over — `external_review.py`, its tests and `skills/external-review` are identical.
- 3: re-tested — PARTLY. All of section 3 and every case of the previous table were run again. New or changed results:

| Case | Base | f808062ff |
|---|---|---|
| E: `check_value` fails with `-o python_functions=check_`, then dropped | exit 0, attested | refused: "ran and did not pass on this same content but is not supplied" |
| E, supplied again without the option | not measured | refused, pytest collected no test; still in the failed list |
| E, fixed content, same command | exit 0 | exit 0 |
| E, never supplied | not measured | exit 0, ATTESTED |
| E, supplied again as `python3 <file>` after failing | exit 0, attested | exit 0, ATTESTED; the file only imports, defines and assigns |
| Reviewer cases 1 and 2, dropped after failing | exit 0, attested | refused |
| A, B, C not supplied; conftest with `sys.path.insert`; `unittest.main()` script; pytest, plain Python, shell and no-program inputs | exit 0 | exit 0 |
| Plain script left out | exit 0 | refused |
| D, only imports, defines and assigns / with another statement, as `python3 <file>` | import error of the demo / exit 0 | refused / exit 0, ATTESTED |
| `test_two.py` with one failing and one passing test, then `-k`, `--deselect` or a node id that skips the failing one | refused | refused |
| Helper supplied with pytest by mistake, then dropped | exit 0 | exit 0, nothing recorded |
| Same with `-q`, then dropped | exit 0 | refused; exit 0 when kept as `python3 <file>` |
| Helper with an import error, then dropped | exit 0 | refused; also refused as `python3 <file>` |
| Reused suite test with `-o python_functions=zzz`, then swapped | not measured | refused and not recorded; the swap exits 0 |
| Reused suite test with `-k nothing`, then swapped | not measured | refused and recorded; the swap is refused |

  - Met: a program that ran and failed is refused when replaced or dropped, in every case tried. The valid inputs still pass.
  - Not met: "沒有全部列入時，檢查程式拒絕". A stored program whose tests pytest collects only with a command option counts as a support file, so leaving it out from the start is attested.
  - The bare-run limit is wider than the station states it. It also covers a file with no other top-level statement, when pytest's defaults do not collect its tests.
  - Decision: the station relays that the user was asked on 2026-12-23 whether these two remaining cases may be accepted as a known limit, with line 3 staying partly met, and answered 「可以接受，審查和 CI 都通過後就合併」. The result stays PARTLY; no further test was run after this answer.
- 4: re-tested — the demo of section 4 again, same results.
- 5: re-tested — the demo report with one `carried over` row was accepted again. This re-run: two rows carried over, eight re-tested.
- 6: carried over — no guidance file changed.
- 7: re-tested — same numbers: skills 53,979 to 53,963; skills plus agents 58,484 to 58,480; ordinary path 7,063 to 3,828.
- 8: re-tested — 531 rows, no bad source range; 92 clauses and 110 phrases sampled, none missing.
- 9: re-tested — 200,000 of 200,000 consent records and 2,324 of 2,324 reviewer combinations judged the same as base.
- 10: re-tested — the same 54 test files: 887 passed. Six files under `tests/`: 176 passed, 3 skipped with "agy CLI not on PATH". The station reports that the complete suite passed at f808062ff6c5f0f86caa9e7eff520d569cff7202 with `agy` hidden; I did not see that result myself.
- Existing data: re-tested, same results.
- Constraint "測試時不執行 agy": the count stays at nine; the user's answer above stands.
