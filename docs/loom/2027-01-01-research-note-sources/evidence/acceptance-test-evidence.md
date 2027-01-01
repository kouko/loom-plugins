# Two kinds of research notes state the conclusion first and list their sources — acceptance test evidence

Tried on 2027-01-01, in a clean copy of the project at 28b1b6b3ef0090e0c5903db3d3f5b53f6a58da3a.

This is the third round. Round one, at aa1cd0789791a4ec99567a1e92c384cb94215153, failed line 2 (user conditions not cited). Round two, at 6fc159719b25ede237eb09319762d80cfeaa5ce2, failed line 6 (an external path that does not exist at its commit) and met line 4 in part; two notes had entries without required fields. All results below are from new runs at the sha above; none is carried over.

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
