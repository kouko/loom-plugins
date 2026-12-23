# goal-create activation states — acceptance test evidence

Tried on 2026-12-23, in a clean copy of the project at 0f243bcb34798937d0462ff831f8303251352ccb.

Sections 1-7 below record the first run, at b8b5140b1707c513bb7a4b92e723790c7e2d2f34. Two re-run sections follow, at ddbafd3675f37f465a7b89cad582f01e010527f3 and at 0f243bcb34798937d0462ff831f8303251352ccb. The last one holds the final result for every item; R1 and R4 were reworded after the first run, so their quotes in the first-run section are the old wording.

## Setup and limits
- Fresh `git clone` in the session scratchpad, checked out at the full SHA; `git status --short` was empty.
- Test command (T): `env -u FORCE_COLOR -u CLAUDE_CODE_SESSION_ID uv run --isolated --with-requirements requirements-package-tests.lock python -m pytest loom-workflow/tests/goal-create -q`. Baseline: `26 passed`, exit 0.
- `claude plugin validate loom-workflow`: `Validation passed with warnings`.
- Not exercised: `ProposeGoal`, `/goal`, `claude -p`, `agy`, the approval dialog, any real Goal. The complete suite was not run here.
- Items 1-5 are a read-through of `SKILL.md` and `references/claude-activation.md` against supposed host results, by one agent. They show what the text requires, not observed agent behaviour.
- Published types for 2.1.356 (`sdk-tools.d.ts`, fetched): `ProposeGoalOutput` holds only `condition` and `askUser: boolean` ("Whether the user was asked for approval (true) or the goal was set directly (false)"). `ask_user`: "While a goal is active the dialog is shown whatever this says." No field reports a later approval or decline.

## Rows quoted below
Quoted from `references/claude-activation.md`:

| Id | Outcome | Report | Manual command |
|---|---|---|---|
| R1 | Result has `askUser: false`, or the host reports that the user approved | active | no |
| R2 | Result has `askUser: true`, and no approval, decline or host error has been seen, even if the user is silent or changes topic | waiting for approval | no |
| R3 | The host reports that the user declined | not active | no |
| R4 | No `ProposeGoal`, no faithful proposal within 500 characters, or the host rejected it or returned an error | not active | yes |

What each supposed host result yields:

| Supposed host result | Row | Report | Manual command |
|---|---|---|---|
| `askUser: false` | R1 | active | no |
| `askUser: true`, then host reports approval | R1 | active | no |
| `askUser: true`, then silence | R2 | waiting for approval | no |
| `askUser: true`, then the user changes topic | R2 | waiting for approval | no |
| Host reports decline | R3 | not active | no |
| Host reports decline, then the user asks for the command | R3 | not active | no |
| `ProposeGoal` not exposed | R4 | not active | yes |
| No faithful 500-character proposal | R4 | not active | yes |
| Host rejection | R4 | not active | yes |
| Host error, including after `askUser: true` | R4 | not active | yes |
| `ask_user: false` requested, `askUser: true` returned | R2 | waiting for approval | no |

No case matched two rows or none. R2 excludes approval, decline and host error explicitly, so it does not overlap R1, R3 or R4.

## 1. 主機已設定 Goal，或使用者已核准時，規則要求回報已啟用，且不給手動指令。
- How I tried it: applied `askUser: false` and a host-reported approval.
- What came back: active, no command, both times.
- Evidence: R1; `test_claude_activation_table_gives_each_outcome_one_report_and_action` passed.

## 2. 已請使用者核准但還沒看到結果時，包括使用者沒有回覆或改談別的事，規則要求回報等待核准，且不給手動指令。
- How I tried it: applied `askUser: true` followed by silence, and by a changed subject.
- What came back: waiting for approval, no command, both times.
- Evidence: R2; same table test passed.

## 3. 使用者拒絕時，規則要求回報未啟用，且不給手動指令。
- How I tried it: applied a host-reported decline, then a user request for the command.
- What came back: not active, no command. The later request changes no row, and the fallback is limited to a "yes" row. No text says how to answer that request; the complete condition was already shown in a copyable block, which matches the user-decided constraint.
- Evidence: R3; same table test passed.

## 4. 主機沒有提供提案工具、條件無法忠實縮短到 500 字元以內，或主機明確拒絕時，規則要求回報未啟用，並給一條以 `/goal ` 開頭、包含完整條件的可複製指令，同時說明送出後會取代現有的 Goal。
- How I tried it: applied each of the three cases, plus a host error.
- What came back: not active, with a command, each time. The fallback text requires "one copyable code block that starts with the literal `/goal ` prefix and holds the complete condition, not the compact proposal", and saying "that submitting it replaces any active Goal".
- Evidence: R4 and the "Manual fallback" paragraph; same table test passed.

## 5. 是否在等待核准，以主機回傳的結果判斷，而不是以 agent 當初要求的方式判斷。
- How I tried it: applied `ask_user: false` requested with `askUser: true` returned.
- What came back: R2, waiting for approval, no command.
- Evidence: "The host's result, not the requested `ask_user` value, decides the row below"; same table test passed.

## 6. 測試會在表中任一狀態被刪除、處理方式被改成相反，或等待核准的狀態改為給手動指令時失敗。
- How I tried it: in the clone, a script applied one change at a time to the original text and ran T, then restored the file.
- What came back:

| Change | Result of T |
|---|---|
| Delete R1 / R2 / R3 / R4 (four runs) | each: 1 failed, 25 passed, exit 1 |
| Flip the action of R1 / R2 / R3 / R4 (four runs; R2 flipped gives pending a command) | each: 1 failed, 25 passed, exit 1 |
| R2 action becomes "yes, `/goal <condition>`" | 1 failed, 25 passed, exit 1 |
| R2 report becomes "not active" | 1 failed, 25 passed, exit 1 |
| Outside the table: fallback only for a "no" row | 26 passed, exit 0 (not caught) |
| Outside the table: requested value decides, not the host's result | 26 passed, exit 0 (not caught) |
| Restored original | 26 passed, exit 0; `git status --short` empty |

- Evidence: the failing test was `test_claude_activation_table_gives_each_outcome_one_report_and_action` every time. The two uncaught changes are outside what this Acceptance line asks for.

## 7. goal-create 的三份 README 與規則一致。
- How I tried it: read the three goal-create READMEs in full and compared them with R1-R4.
- What came back: the Claude Code sentence in EN, JA and zh-TW lists the same fallback conditions as R4 (no `ProposeGoal`, no faithful shortening, rejection or error), a complete `/goal` command, and replacement of any active Goal. None states the 500-character number, waiting for approval, or decline.
- The general sentence before it was not changed by this work and covers every host. EN: "It then activates the native Goal when accepted or labels the recovery as not yet active." zh-TW: "否則明確標示尚未啟用並提供復原操作". JA: "それ以外はまだ有効でないことを明示して復旧操作を示す". Read against R2 and R3, it gives a different report for waiting and promises a recovery action where the table gives no command.
- Evidence: `loom-workflow/skills/goal-create/README.md:25-33`, `README.zh-TW.md:23-27`, `README.ja.md:24-31`; `test_tri_language_discovery_names_host_goal_tools` passed, but it checks only that the tool names appear together.

## Re-run on 2026-12-23, at ddbafd3675f37f465a7b89cad582f01e010527f3
- Range `b8b5140b1..ddbafd367`: one commit, touching only `loom-workflow/skills/goal-create/README.md`, `README.ja.md` and `README.zh-TW.md` (10 insertions, 3 deletions).
- T at the new commit: `26 passed`, exit 0. `claude plugin validate loom-workflow`: `Validation passed with warnings`. `git status --short` empty.
- 1-6: carried over — the files they rest on are byte-identical. Git blob ids are equal at both commits: `SKILL.md` e63187a7b, `references/claude-activation.md` 494d99a27, `test_skill_md.py` b1bd3ba48. The deletions and flips for item 6 were not repeated.
- 7: re-tested — each README compared with every table row:

| Row | EN (`README.md:25-36`) | zh-TW (`README.zh-TW.md:23-29`) | JA (`README.ja.md:24-33`) |
|---|---|---|---|
| R1 active, no command | "activates the native Goal when accepted"; approval ends the waiting state | "host 接受時啟用原生 Goal"; same | "受理された場合は native Goal を有効化し"; same |
| R2 waiting, no command | "waiting for approval until the host reports an approval, decline or error"; "neither case gets a manual command" | "在 host 回報核准、拒絕或錯誤之前，會說明 Goal 正在等待核准"; "這兩種情況都不提供手動指令" | "承認・拒否・エラーのいずれかをホストが報告するまでは承認待ちと伝え"; "どちらの場合も手動コマンドは示さない" |
| R3 not active, no command | "not active when the host reports that the user declined"; same no-command clause | "host 回報使用者拒絕時，則說明 Goal 尚未啟用"; same | "ユーザーが拒否したとホストが報告した場合は未有効と伝える"; same |
| R4 not active, command | tool unavailable, cannot be shortened faithfully, rejection or error: complete `/goal` command, replaces any active Goal | same conditions, command and notice | same conditions, command and notice |

- 7, remaining differences: the READMEs do not state the 500-character number or name silence and a changed subject; "until the host reports" covers both. The general "not yet active" sentence for all hosts is unchanged, and the specific Claude Code sentences now settle waiting and decline. No contradiction with the table remains.

## Re-run on 2026-12-23, at 0f243bcb34798937d0462ff831f8303251352ccb
- Range `ddbafd367..0f243bcb3`: the functional commit changes only `references/claude-activation.md` (rows R1 and R4) and `test_skill_md.py` (the same two expected cells). The other two commits only record this report and evidence. `SKILL.md` and the READMEs are unchanged.
- T: `26 passed`, exit 0. `claude plugin validate loom-workflow`: `Validation passed with warnings`. `git status --short` empty. Same limits as the first run.

Reworded rows:
- R1 Outcome: "Result has `askUser: false`, or the host reports that the user approved, with no host error" (active, no command).
- R4 Outcome: "No `ProposeGoal`, no faithful proposal within 500 characters, or the host rejected it or returned an error without reporting that the user declined" (not active, command).

| Supposed host result | Row | Report | Manual command |
|---|---|---|---|
| `askUser: false`, no error | R1 | active | no |
| `askUser: true`, then host reports approval, no error | R1 | active | no |
| `askUser: true`, then silence | R2 | waiting for approval | no |
| `askUser: true`, then the user changes topic | R2 | waiting for approval | no |
| `ask_user: false` requested, `askUser: true` returned | R2 | waiting for approval | no |
| Host reports decline | R3 | not active | no |
| Host reports decline, then the user asks for the command | R3 | not active | no |
| Decline delivered as a host error (new) | R3 | not active | no |
| Decline delivered as a host rejection (new) | R3 | not active | no |
| Approval, then a host error (new) | R4 | not active | yes |
| Host error, no decline reported (new) | R4 | not active | yes |
| Host rejection, no decline reported | R4 | not active | yes |
| `ProposeGoal` not exposed | R4 | not active | yes |
| No faithful 500-character proposal | R4 | not active | yes |

Row pairs, looking for a case matching both:

| Pair | Result |
|---|---|
| R1 / R2 | none: `askUser` differs, and R2 requires no approval |
| R1 / R3 | none for one proposal: it cannot be both approved (or set directly) and declined |
| R1 / R4 | none, reading "with no host error" as applying to both halves of R1; if applied only to approval, `askUser: false` plus an error would match both |
| R2 / R3 | none: R2 requires no decline |
| R2 / R4 | none when a rejection counts as a host error; R2 names "host error" only, while R4 names rejection and error separately, so a strictly literal reading lets `askUser: true` plus a rejection match both. The same wording point applies to approval followed by a rejection in R1 / R4 |
| R3 / R4 | none: R4 excludes a reported decline |

- Case matching no row: a call that returns no result, error, approval or decline at all, for example one interrupted before it returns. `SKILL.md` still forbids reporting it active ("an attempted call ... is not activation evidence"), but no row gives its action. The published result type always carries `askUser`, so a returned result always has a row.
- 1: re-tested — R1 rows above; the table test passed.
- 2: re-tested — silence and changed subject both give R2; the table test passed.
- 3: re-tested — R3, including a decline delivered as an error or rejection; the table test passed.
- 4: re-tested — all three named cases and a host error give R4; the fallback paragraph is unchanged and still requires the `/goal ` prefix, the complete condition and the replacement notice.
- 5: re-tested — requested `false`, returned `true` gives R2; the sentence "The host's result, not the requested `ask_user` value, decides the row below" is unchanged.
- 6: re-tested — repeated on the new wording. Each of the four row deletions and four action flips (R2 flipped gives pending a command): 1 failed, 25 passed, exit 1. R2 action "yes, `/goal <condition>`" and R2 report "not active": same failure. The failing test was `test_claude_activation_table_gives_each_outcome_one_report_and_action` every time. The two changes outside the table still pass (26 passed). Restored: 26 passed.
- 7: re-tested — all three READMEs read against the new rows. R1: activated when accepted. R2: waiting until the host reports an approval, decline or error, no command. R3: not active, no command. R4: same conditions, complete command, replacement notice. None repeats the new exclusions: a decline delivered as an error fits both the "returns an error" sentence and the decline sentence, but the later, more specific sentence says a reported decline gets no manual command, which is what R3 says. Approval followed by an error fits only the error sentence, as in R4.
