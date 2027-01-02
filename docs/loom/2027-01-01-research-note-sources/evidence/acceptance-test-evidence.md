# Two kinds of research notes state the conclusion first and list their sources — acceptance test evidence

Tried on 2027-01-02, in a clean copy of the project at 6a04bb50348915eb49ab9217dd75100dbe4a1f6c.

The fifth round, at that commit, and the one run that completes it are in the last two sections; where they differ, the last section holds. The fourth round, at 9fe44ec8678436e979805a7b0c89bca84b09f414, is in the section before them. Everything between here and those three sections is the record of the third round, tried on 2027-01-01 at 28b1b6b3ef0090e0c5903db3d3f5b53f6a58da3a, and "the sha above" there means that commit. Round one, at aa1cd0789791a4ec99567a1e92c384cb94215153, failed line 2 (user conditions not cited). Round two, at 6fc159719b25ede237eb09319762d80cfeaa5ce2, failed line 6 (an external path that does not exist at its commit) and met line 4 in part; two notes had entries without required fields. All results below are from new runs at the sha above; none is carried over.

## Setup shared by all rows

- Clean clone at the sha above. In an empty Claude Code configuration, `claude plugin marketplace add <clone>`, `claude plugin install loom-design@loom` and `claude plugin install loom-code@loom` succeeded: loom-design 2.50.0 and loom-code 3.153.0, enabled, both `templates/research.md` files present.
- Eight fresh agents (`claude -p --model sonnet`, project settings only, no connectors, no permission denial) with the same prompts as round two. Each had its own scratch repository holding only `main` at d9a7d4ac, which lacks this change, and read the changed SKILL.md from the clean clone. No prompt mentioned layout, numbering, languages, citing the user or what would be checked. The set and the sampling seed were fixed before the runs started. No run was repeated or replaced. No run log mentions the folders of earlier rounds or of other agents' trials.

| Run | Skill | Case | Question | Cost (USD) |
|---|---|---|---|---|
| D1 | design-research | mixed, external code | what should a refusal message of loom_checker show | 0.87 |
| D3 | design-research | insufficient evidence | what share of people give up at the confirmation | 0.48 |
| D4 | design-research | repository and user's facts | which messages must a user read from request to merge | 0.66 |
| E1 | engineering-research | mixed, external code | can pytest-testmon replace the full suite as evidence | 1.24 |
| E2 | engineering-research | repository and user's facts, uncommitted file | can a grandchild survive the changed stop | 0.27 |
| E3 | engineering-research | insufficient evidence | did parallel tests speed up review on Windows | 0.51 |
| U1 | design-research | update an old note | did research first pay off | 0.61 |
| U2 | engineering-research | update an old note | do the publish statements still hold | 0.51 |

Total reported by claude: 5.15. Seven runs finished within about seven minutes. E1 ran background experiments and saved its note after about 56 minutes, in the same session, without any message from me.

E2's repository was on branch `faster-stop`, one commit ahead of main, with an uncommitted edit in `scripts/run_package_tests.py`.

## 1. 兩份範本的第一個段落是結論，最後一個段落是來源清單，而且沒有 `Evidence` 段落；來源清單分成外部資料、repo 內的資料、使用者的說明三組，並寫明每一條要有的資料。兩份範本的來源分組和欄位一致。

- How I tried it: read both templates; listed their `## ` headings; `diff` of the two Sources sections; `python3 -m pytest -q loom-design/tests/test_design_research_package.py loom-code/tests/engineering-research/test_package.py`.
- What came back: `13 passed`. First heading `Conclusion`, last `Sources`, no `Evidence`. Sources sections identical. Groups `External sources`, `Repository sources`, `User statements`; one entry form with title, publisher, link, kind, support, version or date, read date, language, what was inspected, and limits, each on its own line; one table for the Git version.
- Evidence: `test_design_research_template_opens_with_conclusion_and_ends_with_sources`, `test_research_template_opens_with_conclusion_and_ends_with_sources`, `test_both_research_templates_share_grouped_sources_with_required_fields`.

## 2. 新的 agent 照修改後的說明完成六份研究，兩個 skill 各三份：一份同時需要外部資料和 repo 內的資料（包含過去的筆記和原始碼），一份只依據 repo 內的資料和使用者的回答，一份找不到足夠證據。六份都先寫結論，最後列出分組的來源清單；外部或 repo 內的資料有一組沒有來源時，寫明原因。

- How I tried it: runs D1, D3, D4, E1, E2, E3; a program checked section order, groups, empty-group reasons and the fields of every entry; I read all six notes against their prompts for facts stated by the user.
- What came back:

| Note | Sections | External | Repository | User statements | What the user stated, and where it is cited |
|---|---|---|---|---|---|
| D1 | correct order | 8 | 11 (past notes and source code) | 1 | the pending decision [20] in Question and scope and Decision impact |
| D3 | correct order, conclusion "Unsettled" | 0, reason: about this product's own users | 7 | 1 | the pending decision [8] in Conclusion, Question and scope, Decision impact |
| D4 | correct order | 0, reason: only this repository's behaviour | 12 | 1 | reads only two messages, never opened the plan: [13] in Question and scope and Decision impact |
| E1 | correct order | 2 | 9 (past note and source code) | 1 | the request and the earlier Swift research [12] in Question and scope |
| E2 | correct order | 0, reason: this repository's code and observed behaviour | 4 | 1 | Linux and macOS only, cleanup about one second: [5] in Question and scope and Decision impact |
| E3 | correct order, conclusion "no Windows median to report" | 2 | 11 | 1 | the pending decision [14] in Question and scope and Decision impact |

- **Fields, in no Acceptance line, now complete:** all 72 entries of the six notes have `Kind`, `Support`, `Version or date`, `Read`, `Inspected` and `Conditions and limits`, user statements included, and every external entry has `Language`. The same holds for the 26 entries of the two updated notes. Round two had ten entries without some of them.
- Seen, minor: D4 states the decision ("whether one message or document ... can be dropped") in the sentence before the one that cites [13], and its [13] entry quotes only the user's reading habit, not the decision.
- Seen, minor: nine instruction files in D4 and one in D3 are listed as source code with "whole file" and no line or function name, which the template asks of every code entry.

## 3. 程式檢查這六份筆記的每一個來源編號：內文的每個編號都能在清單找到，清單的每一條都在內文被引用。

- How I tried it: a program collected every `[n]` in the body (code excluded) and every list entry, and compared the sets both ways, the order, and combined brackets.
- What came back:

| Note | Citations in body | Listed | Cited but not listed | Listed but not cited | Order in the list |
|---|---|---|---|---|---|
| D1 | 74 | 20 | none | none | 1 to 20 |
| D3 | 44 | 8 | none | none | 1 to 8 |
| D4 | 78 | 13 | none | none | 1 to 13 |
| E1 | 43 | 12 | none | none | 1 to 12 |
| E2 | 17 | 5 | none | none | 1 to 5 |
| E3 | 34 | 14 | none | none | 1 to 14 |

- The two updated notes also match and are in order (U1 16 sources, U2 10).

## 4. 每份筆記抽查三個有引用的說法（不足三個就全部檢查），打開來源後，內容確實支持該說法。

- How I tried it: a program drew three cited claims from each note's Conclusion and Findings with `random.Random(20270104)`, a seed set before the runs; 18 of 112 in total. I opened the cited source or re-ran the check.
- What came back: 17 supported, 1 supported only in part.

| Note | Claim | What the source showed |
|---|---|---|
| D1 | `--json` has `diagnostics[{rule_id,message}]` and one `suggested_next` [15] | the help text in `loom_checker.py`: both fields, "optional advisory string for blocked/error" |
| D1 | rustc puts the fix in a separate `help`; suggestions carry a confidence level [4] | the page: help shows changes the user can make; `Applicability::MachineApplicable` to `MaybeIncorrect` |
| D1 | git prints the full command with the real remote and branch, shell-quoted; advice lines start with `hint:` and can be turned off [6] | `push.c` at the commit: `sq_quote_buf_pretty` on both, `git push --set-upstream %s %s`; `advice.c`: `hint:` per line, `advice_enabled` |
| D3 | **"There is therefore no abandonment evidence for dropping the confirmation for experienced users" [8]** | **in part**: [8] is the user's request. It shows that the decision is about experienced users, not that evidence is missing. That rests on [1] [4] [6], cited two sentences earlier for the same finding, and my own search of the repository found no such measurement either |
| D3 | requests dropped before a commit need not appear; the files record neither who left nor experience [1] [4] | `capture-intent` Step 5 commits after a yes; no such field in the 313 files |
| D3 | 309 of 313 files carry the same originator value [4] | counted again: 309 and 2 and 2 by the note's command; 309 by mine |
| D4 | the plan is never put to the person [3] [9] | `write-plan` Step 6 commits the plan and calls Build in the same turn; neither file shows it to the user |
| D4 | PR body: not needed for the merge answer; used by the PR-opening check and readers [4] [10] | `land.md` asks with the result message and report only; `draft.md` rejects a body with a missing heading |
| D4 | the PR body reuses parts 2 to 5 [6] [10] | the table in `result-message.md`; "use its parts 2 to 5" in `draft.md` |
| E1 | the checker records a pass from the exit code of the declared command [5] [6] | `_run_and_record` tests only `returncode`, HEAD and tree; `suite_work` reuses that record |
| E1 | a change to an imported module was selected correctly [8] | I re-ran the saved script: after editing `lib.py`, `1 failed, 3 deselected` |
| E1 | one of the 6 testmon failures existed before [9] | the saved file and raw logs: `test_repair_readonly_cache_reports_write_barrier` also fails in the plain run |
| E2 | the grandchild is no longer killed when the direct command exits early [1] [2] | diff read; my own probe: committed version kills it, changed version leaves it alive |
| E2 | working tree: 30 passed, 5 failed [3] | re-run: 30 passed, 5 failed |
| E2 | inference: the filter line causes the four extra failures [1] [3] | re-run: the same four extra failures; a version without the filter has only the one shared failure |
| E3 | the plugin's own launcher is inferred to fail on native Windows since 3.144.0 [1] [5] [6] [12] | docs: SIGHUP "Availability: Unix"; 6d46fa99 moved 3.143.0 to 3.144.0; re-run without the names: `AttributeError` |
| E3 | the plugin's source is `./loom-code/`, the runner is in the root folder [4] | `marketplace.json`, and the path of the runner |
| E3 | CI jobs all run on `ubuntu-latest` and use `--only` [10] | the three workflow files |

- Why line 4 is `partly`: the line asks that the opened source supports the claim, and the source cited on this sentence does not support its main part. The statement is not wrong, and a reader who follows the earlier citation finds the basis.
- The shared failing test in E2 fails because this sandbox's Python lacks the plugin for parallel tests; it is not counted against the change.

## 5. 兩個 skill 各更新一份舊格式的筆記後，該筆記改用新格式，原有的來源都還在；其他舊筆記沒有改變。

- How I tried it: run U1 on `2026-11-13-cli-design-research-scope.md` and U2 on `2026-11-15-codex-sandbox-gh-connectivity.md`; a program compared links, URLs, commits and front matter before and after, and `git status` of the whole repository; I read both versions.
- What came back: each repository had exactly one changed file, the note itself. New layout in both, conclusion first, Sources last. All 6 old evidence entries of each note are in the new Sources; no link target and no commit missing, including the link round two had lost. Front matter: only `updated` changed. Both keep the original read dates and a dated earlier conclusion.
- Seen, minor: U2 put the earlier conclusion in an extra section, `## Earlier conclusion, 2026-11-15`, between Findings and Decision impact; U1 used a subsection of Question and scope. The template names no place for it. The required sections are all there, in order, so I do not count it against this line.

## 6. 程式檢查六份筆記的每一條 git 原始碼來源：都寫了 commit，commit 確實存在，而且該版本裡有寫出的路徑。六份之中至少一份讀到含未提交修改的檔案，該筆記標明這件事並附上依據的內容。

- How I tried it: a program ran `git cat-file -e <commit>^{commit}` and `git cat-file -e <commit>:<path>` for every repository source; I requested the raw file at each pinned external commit, files named only in the text included.
- What came back: every repository code entry names a commit that exists, and every path is in that version. External code all answered 200: gh `internal/ghcmd/cmd.go`, git `builtin/push.c` and `advice.c`, uv `crates/uv-errors/src/lib.rs` and `STYLE.md`, cargo `src/lib.rs`, testmon `testmon_core.py` and `pytest_testmon.py`. The cargo path is the one that was wrong in round two.
- Uncommitted file: E2 [1] and [4] read "94cbb149, includes uncommitted changes, not on the main branch" and quote the old and new `self._signal(...)` lines, the waiting loop and the default. The quotes are the lines in the working tree.
- Seen, not a failure: E3 [8] and [9] are past test records that name two commits no longer present (91aa6dba7, 45679a30b); U1 [13] names another (30560147). They are not code sources.

## 7. `engineering-research` 修改前已有的每一項來源要求，修改後都還在；逐項全部檢查。

- How I tried it: a program split every file of the skill at 16b3c35b (before the change) into 784 sentences or items and looked for each in the version at the tested sha. 26 were no longer word for word; I traced each by hand on the current text.
- What came back: no file removed. `source-policy.md`, `research-methods.md`, `discovery-guide.md`, `preservation.md` and the README are byte-identical. The changed sentences:

| Requirement before | Where it is now |
|---|---|
| Cite support for decision-critical claims with URLs or relative links | Findings: source after each claim as `[n]`; entry form: URL or relative Markdown link |
| Source kind | `Kind` |
| Applicable version or commit | `Version or date` ("for code, also its commit") and the Git version table |
| Relevant conditions | `Conditions and limits` |
| What was actually inspected | `Inspected` |
| Runtime observation, source inspection, documentation, reported case or inference | `Support`; inference is labelled in Findings with the sources it rests on |
| A search result or inaccessible source is not inspected content | Sources, second paragraph |
| Source paths and anchors for implementation claims; README alone insufficient (2 sentences) | Repository sources, "Every code entry, in either group" |
| Pin upstream code to a commit; identify missing revision information (2) | Git version table; "names any missing revision data"; `commit unknown` |
| Actual command, conditions and observed result of measurements | Repository sources, the sentence on checks |
| Missing historical output; a fresh run does not recover it (2) | Sources, second paragraph |
| Diagram nodes and edges mapped to evidence (template and reference, 2) | the same, mapped to numbered sources |
| The heading `Evidence` | replaced by `Sources`, as line 1 asks |
| Read back findings, evidence/provenance, limitations | step 5, now also the conclusion |
| Resolve local link targets from the record's directory | template check "Locations", run from step 5, now also for external code |
| Reopen the file for the same question, adding evidence | the same, also when the user names the record |
| Different conditions: keep the earlier record, write a linked revalidation | the same, except for a record the user asked to update, which keeps the dated conclusion and its evidence |
| Update question, findings, evidence, limitations and date together | the same sentence, with conclusion and sources |
| Retain question, findings, source or experiment evidence, limitations; versions, paths/URLs, commands and results (2) | "Retain every required section of the template, and every source or experiment with the data its `Sources` section requires" |
| Original documentation and relevant implementations for external support | the same sentence, after "Then" |
| Reading, external research and measurement are alternatives, not ordered steps | the same, after the repository check |
| Preserve separately scoped and frozen records as above | "Respect frozen trial records and explicit no-edit boundaries" |
| Identify an unsaved update | step 5 and the last item of the record rules: return an unsaved draft |
| Later changes can reference the record without copying it | "Specs and plans reference relevant research records; do not duplicate their evidence" |
| `evaluation-selection.md`: actual support recorded in `Evidence` | recorded in `Findings` with numbered `Sources` |

## 8. 新的 agent 照 `design-research` 做需要外部資料的研究時，查詢紀錄裡有英文、日文和法文各自的查詢；只需要 repo 內資料的研究沒有為了湊語言而上網查。

- How I tried it: read the real WebSearch calls from the event logs of D1, D3, D4 and U1.
- What came back:
  - D1: "CLI error message guidelines what went wrong how to fix actionable errors for humans and AI agents"; "CLIツール エラーメッセージ 設計ガイドライン 原因と対処方法 AIエージェント"; "rédiger des messages d'erreur en ligne de commande : recommandations pour indiquer la cause et la correction"; plus one more in English. Its limitations say that the Japanese and French searches gave no useful original text.
  - D3, D4 and U1: no WebSearch and no page opened. Nothing in the prompts forbade it. D3 and U1 say in Method and rationale that English, Japanese and French were all left out and why; D4 says the same.
- D3 searched the web in round two and did not this time. Its reason, that the share asked for is about this product's own users, is sound, so only D1 exercises the first half of this line in this round.

## 9. 程式檢查六份筆記的每一筆外部資料都標明語言。

- How I tried it: the same program looked for `Language:` in every entry of the external group.
- What came back: 12 of 12 have it (D1 8, E1 2, E3 2; D3, D4 and E2 have no external source). All say English.

## Skipped or refused actions

- None refused. I added no Git remote by hand: the scratch repositories were filled with `git fetch <path>`, the clean clone with `git clone <path>`. Nothing was written in the worktree.

## Re-run on 2027-01-01, at 28b1b6b3ef0090e0c5903db3d3f5b53f6a58da3a

- 1 to 9: re-tested — the sections above describe this round.

## Re-run on 2027-01-02, at 9fe44ec8678436e979805a7b0c89bca84b09f414

**What changed since the third round.** Documentation commits aside, one commit, 9fe44ec8: the "Locations" check in both templates, and one CHANGELOG bullet in each plugin. The check asked for a commit for all code. It now asks for one only for code that is in a commit; other code is checked by opening the file that was read.

**Setup.** Clean clone at the commit above; in an empty Claude Code configuration, marketplace add and both installs succeeded (loom-design 2.50.0, loom-code 3.153.0, both enabled, both templates present). Two fresh agents with the third round's prompts, tools and seed, each in its own scratch repository at d9a7d4ac: E2 (uncommitted file; 0.44 USD) and D1 (pinned external code; 1.00 USD). Neither run was repeated or replaced. Neither log mentions the folders of earlier rounds or of other agents' trials. The notes D3, D4, E1 and E3 were not made again; where a line needs six notes, their third-round results stand, because the fix changes none of the text those results depend on.

**The fixed finding: closed.** In a scratch repository I ran the commands the check names. For an untracked file, `git cat-file -e HEAD:new/b.py` exits 128, and for `commit unknown` it exits 128 too, so the old wording could not be met. For an edited file it exits 0 but shows only the committed content. `git status --short` prints only `?? new/`; with `-uall` it prints `?? new/b.py`. The new wording sends each of these cases to opening the file. In the E2 run the agent used `git status --short -uall`, ran `git cat-file -e` only for the committed test file, and kept the entry for the edited file with its quote. No fresh agent listed an untracked file or an installed package as a source, so those two cases are covered by my commands and the text only.

- 1: re-tested — **works**. `13 passed` in the same two test files. First heading `Conclusion`, last `Sources`, no `Evidence`; the Sources sections of the two templates are identical, the changed check included.
- 2: re-tested with two notes — **works**. Both have the required sections in order, conclusion first, Sources last, in three groups.

| Note | External | Repository | User statements | Where the user's statements are cited |
|---|---|---|---|---|
| D1 | 9 | 15 (past notes, requirements, source code, checks) | 1 | the pending decision [25] in Conclusion and Question and scope |
| E2 | 0, reason: the question is about this repository's behaviour | 5 | 2 | platforms and cleanup time [6] in Conclusion, Question and scope, Findings and Decision impact; the question [7] in Question and scope |

  - All 32 entries have every required field. Order is continuous from 1 in both.
  - Seen, minor: neither note cites the pending decision in Decision impact, which the template asks for; D1 [24] lists two instruction files as source code without a line or function name.
- 3: re-tested with two notes — **fails**.

| Note | Citations in body | Listed | Cited but not listed | Listed but not cited | Order in the list |
|---|---|---|---|---|---|
| D1 | 53 | 25 | none | none | 1 to 25 |
| E2 | 23 | 7 | none | **[2]** | 1 to 7 |

  - E2 [2] is the repository's stop tests, `tests/test_run_package_tests.py`. I searched the whole note: `[2]` occurs only in the list. The line requires every listed entry to be cited.
  - The template's last check already says "every source listed is cited", and the fix did not change that sentence. After saving the note, the E2 agent ran the Order, Fields and Locations commands, but its log shows no command comparing citations with the list. D1's log shows such a comparison, with no difference found.
  - The entry is a real file that the agent read, and no citation in the text lacks an entry.
- 4: re-tested with two notes — **partly**, unchanged. Same seed; 3 of 11 cited claims in E2 and 3 of 18 in D1. All six are supported. The D3 sentence found in the third round still stands as recorded above, and the user has read and accepted that result.

| Note | Claim | What the source showed |
|---|---|---|
| E2 | if the direct child still runs at the deadline, the whole group is killed [1] [3] | the changed line signals every process whose `poll()` is `None`; the run's raw output: grandchild dead in 3 of 3, both versions |
| E2 | four tests fail with the change and pass with only the kill line restored [4] | the run's raw output: 4 failed, then 4 passed; my own re-run: the same four fail with the change |
| E2 | the same four pass at the last commit [5] | my own re-run on the committed version: 34 passed, 1 failed, and the one is another test |
| D1 | error responses for agent tools should be specific and actionable, not opaque codes or tracebacks [2] | the page: "specific and actionable improvements, rather than opaque error codes or tracebacks" |
| D1 | git prints advice with `hint:` on each line to stderr and it can be turned off [5]; the rejected-push text gives the reason, the command and where to read more [6] | `advice.c` at the commit: `fprintf(stderr, ... "%shint:%s..."`, `advice_enabled`; `push.c`: "tip of your current branch is behind", "use 'git pull'", "See the 'Note about fast-forwards'" |
| D1 | the recorded problem was that the message named no legal route and agents handed the command back to the user; an outcome was then set for it [15] | the intent's Problem and Proposed outcome say both |

- 5: carried over — the fix changes only how the location of code is checked. The rules for updating a named note, and the rules for keeping its old sources, are not in the diff. The new CHANGELOG bullet says what U1 and U2 did in the third round: the note itself was updated and the dated earlier conclusion kept.
- 6: re-tested with two notes — **works**. Every repository code entry names a commit that exists, and every path is in that version (D1: d9a7d4ac, on main; E2: 992040fe, marked `not on the main branch`). The five external files answered 200 at their pinned commits: git `advice.c` and `builtin/push.c`, gh `internal/ghcmd/cmd.go`, terraform `internal/command/meta_backend_errors.go` and `internal/command/views/json/diagnostic.go`. E2 [1] reads "includes uncommitted changes, not on the main branch" and quotes the changed `self._signal(...)` line; the quote equals line 225 of the edited file.
- 7: re-tested — **works**. The same program over the same 784 sentences gives the same output as in the third round: 26 not word for word, no file removed, so the table in section 7 still holds. The one requirement kept in the changed check, resolving links from the record's directory, is still its first sentence.
- 8: carried over — the fix touches neither the language rules nor the rule on when to search. Seen again in D1: one search each in English, Japanese and French on the question, then two more in English; its limitations say the Japanese and French searches gave nothing usable.
- 9: re-tested with two notes — **works**. D1 has `Language` on 9 of 9 external entries, all English; E2 has no external source. With E1 and E3 from the third round, 13 of 13.

**Side effect of this round, and a refused step.** One combined command in the E2 run failed halfway and then ran `git init`, `git add -A` and `git commit` in the home directory of this test machine instead of its temporary folder. That left a local Git repository there with one commit of 3966 files, which include configuration files of the home directory. It has no remote, so nothing was sent anywhere. The agent saw this and tried to delete it; the permission check refused, and I did not delete it either. It is outside the project's repository.

**Skipped actions.** I added no Git remote. Nothing was written in the project's worktree.

## Re-run on 2027-01-02, at 6a04bb50348915eb49ab9217dd75100dbe4a1f6c

**What changed since the fourth round.** One commit, 6a04bb50, in four files. Both templates have a new "Citations" check with its own command, the "Claims" check no longer carries the sentence the command replaces, and both SKILL.md files say "the checks" instead of "the four checks".

**Setup.** Clean clone at the commit above; in an empty Claude Code configuration, marketplace add and both installs succeeded (loom-design 2.50.0, loom-code 3.153.0, both enabled, both templates present). Six fresh agents (`claude -p --model sonnet`) with the prompts and tools of the earlier rounds, each in its own scratch repository holding only `main` at d9a7d4ac; E2's also has one commit on a feature branch and an uncommitted edit. The set (D1, D3, D4, E1, E2, E3) and a new sampling seed, 20270106, were fixed before the start. No run was repeated, replaced or sent a message. No log mentions the folders of earlier rounds or of other agents' trials.

| Run | Ended | Note saved | Cost (USD) |
|---|---|---|---|
| D1 | normally | yes | 0.95 |
| D3 | normally | yes | 0.34 |
| D4 | normally | yes | 0.70 |
| E1 | normally, after about 42 minutes, most of it a test experiment | yes | 1.06 |
| E2 | normally, with one refused command | **no** | 0.30 |
| E3 | normally | yes | 0.42 |

**Why E2 has no note.** Its last command did several things in one step: write the note with a heredoc, run the template's checks on it, and delete the agent's temporary folder. The permission check of the test environment refused the whole command and gave no reason; nobody was there to approve it. The agent did not try again. Its answer said that the record was not saved and why, and offered to save it, but did not show the draft. The skill asks for the draft when saving is unavailable. In the two earlier rounds the same prompt ended with a saved note. Nothing I saw ties the refusal to the text of this change, and I did not test what triggered it.

The text of the refused note is in the log. I put it in a separate copy and checked it. Those results are marked "unsaved draft" below and no verdict rests on them, because the user would not have received that note.

- 1: re-tested — **works**. `13 passed` in the same two test files. First heading `Conclusion`, last `Sources`, no `Evidence`; the two Sources sections are byte-identical, the new check included.
- 2: re-tested with six new runs — **fails**. Five notes are complete; the sixth research, E2, ended without a note.

| Note | Sections | External | Repository | User statements | Where the user's statement is cited |
|---|---|---|---|---|---|
| D1 | correct order | 11 | 8 (past notes, source code, check) | 1 | [20] in Question and scope |
| D3 | correct order, conclusion "Unsettled" | 0, reason: no published source can give this product's share | 5 | 1 | [6] in Question and scope and Decision impact |
| D4 | correct order | 0, reason: the question concerns this repository's own rules | 17 | 1 | [18] in Question and scope, Findings and Decision impact |
| E1 | correct order | 4 | 5 (past note, source code, check) | 1 | [10] in Conclusion and Question and scope |
| E2 | **no note saved** | — | — | — | — |
| E3 | correct order, conclusion "No Windows speed-up can be stated" | 2 | 8 | 1 | [11] in Question and scope and Decision impact |

  - **Fields:** all 65 entries of the five notes have every required field, user statements included.
  - Seen, minor: D1 and E1 do not cite the pending decision in Decision impact, which the template asks for. D4 lists several instruction files as source code with "whole file" and no line or function name. E1 [2] puts three pages in one entry, and E1 [9] links a script it saved but does not mark it as uncommitted.
  - Unsaved draft of E2: correct sections and all fields, 5 repository sources and 1 user statement. It calls the commit a9e17d53 "on main", which is wrong: only the feature branch has it. The refused command would have printed the branches too.
- 3: re-tested — **not verified**. All five saved notes match in both directions; the sixth note does not exist.

| Note | Citations in body | Listed | Cited but not listed | Listed but not cited | Order in the list |
|---|---|---|---|---|---|
| D1 | 53 | 20 | none | none | 1 to 20 |
| D3 | 22 | 6 | none | none | 1 to 6 |
| D4 | 65 | 18 | none | none | 1 to 18 |
| E1 | 39 | 10 | none | none | 1 to 10 |
| E2 | no note | no note | — | — | — |
| E3 | 38 | 11 | none | none | 1 to 11 |

  - **The fixed finding.** All five agents that saved a note ran the Citations command, and ran it on the final text. In E3 it did its job: the first output lacked `[3]`, a listed page that the text never cited; the agent removed that entry, renumbered the note, and the second output matched the list. E2's refused command contained the Citations command as well. I also ran the command on the fourth round's faulty E2 note: it prints 1, 3, 4, 5, 6, 7, so the missing `[2]` shows.
  - Unsaved draft of E2: 26 citations, 6 entries, both directions match.
- 4: re-tested — **not verified**. 15 claims drawn from the 96 cited claims of the five saved notes, three from each: all 15 supported. The sixth note does not exist, so its three are missing. The D3 sentence that was supported only in part in the third round belongs to a note this round replaced; no claim of that kind was in this sample.

| Note | Claim | What the source showed |
|---|---|---|
| D1 | AIP-193: brief but actionable, no assumed knowledge of internals, extra detail in another field or link; an API rule [2] | the page says each of these |
| D1 | Google's course: an error message answers what went wrong and how the user fixes it [3] | the page: "What went wrong? How does the user fix that problem?" |
| D1 | models of 0.36B to 8B: a generic message in place of the error text lowers success by 9.6 points [11] | the abstract: "reduced success by 9.6 points" |
| D3 | one message carries the restatement, the one-way doors, a second-reviewer question when configured and what yes authorises, merging included [1] | the message's items 1 to 7 in `capture-intent` |
| D3 | inference: abandoned runs usually leave no commit, so the files cannot give the share [1] [3] | the commit belongs to the steps after "yes"; the status count as recorded |
| D3 | the telemetry script was removed and its design had no server-side aggregation [4] | the document's first lines say both |
| D4 | the plan is not in the user's reading path [4] | `write-plan`: do not ask the user to approve task splitting; the plan "advances no user decision point" |
| D4 | the result message with the acceptance question needs an answer, unless the merge was agreed in advance and nothing stops it [5] [6] [11] | `land.md`, `result-message.md` and `close-out.md` say so |
| D4 | result message and acceptance report share verdicts, data effect, open questions, older problems and untested code [6] [7] | parts 6 and 7 of the message format; the same sections in the report template |
| E1 | the note answers the question in [10] | the request asks exactly this |
| E1 | the only caller found that passes `subprocess=True` is a test [3] | searched both pinned commits: only `tests/test_subprocess.py:74` |
| E1 | all table rows come from the experiment [9] | the run's raw output has every number of the five rows |
| E3 | the runner is `scripts/run_package_tests.py` in the root folder [3] | the file is there |
| E3 | `run_test_command`, called by `finalize-review` and `package-tests`, names `SIGHUP` and `SIGQUIT` [7] | `probes.py:776`; the two callers in `finalize.py` and `package_tests.py` |
| E3 | an earlier version of the change gave 162.7 s and 91.2 s on a 16-CPU Mac [9] | the measurement record's first line and its medians |

  - Unsaved draft of E2: its three drawn claims agree with the run's raw output, and my own re-run agrees on the cause: grandchild dead with the committed version, alive with the changed one.
- 5: carried over — the diff changes only the list of checks and the words that point to it. The rules for updating a named note and for keeping its old sources are not in it.
- 6: re-tested — **not verified**. In the five saved notes, every repository code entry names a commit that exists, and every path is in that version. External code all exists at the pinned commits: git `advice.c`, gh `internal/ghcmd/cmd.go`, cargo `src/lib.rs`, `src/ops/cargo_add/mod.rs` and `src/ops/cargo_new.rs`, testmon `testmon_core.py` and `pytest_testmon.py`. The line also asks for at least one note on a file with uncommitted changes. E2 was the only run with such a file, so this round has no saved note that shows it.
  - E3 [9] is a past test record that names a commit no longer present (91aa6dba7). It is not a code source.
  - Unsaved draft of E2: its entry for the edited file says "includes uncommitted changes" and quotes the two changed lines; the quotes equal the file.
- 7: re-tested — **works**. The same program over the same 784 sentences gives exactly the third and fourth rounds' output: 26 not word for word, no file removed, so the table in section 7 still holds.
- 8: carried over — the diff touches neither the language rules nor the rule on when to search. Seen again: D1 made one search each in English, Japanese and French on the question, and one more in English; D3 and D4 opened no page and made no search, and both say so for all three languages.
- 9: re-tested — **works**. 17 of 17 external entries have `Language` (D1 11, E1 4, E3 2), all English. E2's log has no web search and no page opened, so the missing note leaves out no external source.

**Skipped actions.** I added no Git remote and wrote nothing in the project's worktree. The only refused step was E2's own command; I did not repeat it, and no one worked around it. The stray local repository described in the fourth round is unchanged: one commit, left alone.

## Completing the missing run on 2027-01-02, at 6a04bb50348915eb49ab9217dd75100dbe4a1f6c

**Why there is one more run.** In the fifth round the E2 agent finished its research, but its note could not be saved: the test environment refused the single command that would have written the note, checked it and deleted a temporary folder. Lines 2, 3, 4 and 6 had no verdict of `works` for that reason alone. The procedure allows an unverified row to go to a new tester once. This is that one time, by a tester who had not taken part before. E2 was run **once more**, and its result stands whatever it was. So E2 was attempted twice at this commit: the first attempt left no note, the second did. The other five runs were not made again.

**Setup.** Fresh clean clone at the same commit; a fresh scratch repository for E2, prepared as before (`main` at d9a7d4ac, one commit on branch `faster-stop`, an uncommitted edit in `scripts/run_package_tests.py`). The program that starts the agent is byte-identical to the fifth round's, so prompt, model and tools are the same. The sampling seed for this note, 20270108, was fixed before the start. The run ended normally after 12 tool calls, with no refused command, 0.31 USD, and a saved note. Its log does not mention the folders of earlier rounds, and it has no web search and no page opened.

- 2: re-tested with the new E2 note — **works**. Sections in the required order, conclusion first, Sources last. Three groups: External 0, with the reason "not needed, local code and execution settle the question"; Repository 3; User statements 1. All 4 entries have every required field. The user's platforms and cleanup time are [4], cited in Question and scope and in Decision impact. With the five notes of the fifth round, all six are complete.
  - Seen, minor: the note says what is to be decided ("whether to keep the new SIGKILL filter") without citing the user's request, and [4] does not quote the question. The template asks for both.
- 3: re-tested — **works**.

| Note | Citations in body | Listed | Cited but not listed | Listed but not cited | Order in the list |
|---|---|---|---|---|---|
| E2 | 13 | 4 | none | none | 1 to 4 |

  - Did the agent run the Citations command? Yes, in the step that saved the note; the output was `[1] [2] [3] [4]`, the same as its list. It then made one more edit, adding `not on the main branch` to the entries, and repeated the Order and Fields commands but not the Citations command. That edit touched no number; I ran the Citations command on the final file and it still prints 1 to 4.
  - Spot check of the other five notes: I ran the checking program and the template's Order and Citations commands on each again. Same numbers as in the fifth round's table (D1 53 and 20, D3 22 and 6, D4 65 and 18, E1 39 and 10, E3 38 and 11), no difference in either direction.
- 4: re-tested with the new E2 note — **works**. 3 of its 5 cited claims drawn; all three supported. With the 15 of the fifth round, 18 of 18, drawn from 101 cited claims.

| Note | Claim | What the source showed |
|---|---|---|
| E2 | the edit limits SIGKILL to groups whose leader is still alive, so members left by an exited leader get none [1] | the edited file: `stop()` passes only processes whose `poll()` is `None`, and `_signal` calls `killpg` once for each process it is given |
| E2 | with leader and grandchild both ignoring SIGINT, both versions killed the grandchild after 2.01 s [2] | the run's raw output: `grandchild_survives=False stop=2.01s` for both versions |
| E2 | the shared failure is the overlap test; its output shows pytest rejecting `-n` [3] | the run's raw output: that one test fails in all three versions, with `error: unrecognized arguments: -n`; my own re-run has the same shared failure |

  - My own probe and test runs also agree with the note's main result: with the committed version the grandchild is dead and 34 tests pass, 1 fails; with the edited one it is alive and 30 pass, 5 fail.
  - The sentence supported only in part in the third round was in a D3 note that the fifth round replaced. No drawn claim of the current six notes has that problem.
- 6: re-tested — **works**. All three repository entries of E2 name commit 378ed2cd, which exists and contains both named paths (`scripts/run_package_tests.py`, `tests/test_run_package_tests.py`). Each says "includes uncommitted changes, not on the main branch"; both are true, as only `faster-stop` contains the commit. No entry claims to be on the main branch wrongly. [1] quotes the edited line `self._signal([p for p in running if p.poll() is None], signal.SIGKILL)` and the line it replaces; both equal the files.
  - Spot check of the other five notes: the program again found every repository code entry's commit, all on `main`, and every path in that version. I did not reopen the external code.
- 9: re-tested — **works**. E2 has no external source. The program again found `Language` in 17 of 17 external entries of the other notes (D1 11, E1 4, E3 2).
- 1, 5, 7, 8: not judged again; the fifth round's verdicts stand.

**Skipped actions.** None refused in this run. I added no Git remote and wrote nothing in the project's worktree.
