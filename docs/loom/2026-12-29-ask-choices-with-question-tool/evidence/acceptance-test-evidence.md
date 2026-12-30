# Ask choosable questions through the question tool — acceptance test evidence

Tried on 2026-12-30, in a clean copy of the project at fb2f337ca.

The newest re-run, at fb2f337ca, is the last section; it was done by a different tester and found the shipped content unchanged. Everything before that section was written by the tester of the third re-run, at 2fe32ad5d, and "I", "HEAD" and "New here" there refer to that tester and commit.

The third re-run covers the fixes 775f601e, e7098273 and f5bbed39 and a sync with main. It replaces the report at 93305928c. Three sources are used, and each result below is labelled with one:

| Label | Tested content | Where | What |
|---|---|---|---|
| **New here** | 2fe32ad5d | a fresh clone in a Linux container | plugin validation, hooks, tests, diffs. No model session: Claude Code is not logged in there. |
| **Live 12-30** | the fixes at e7098273 merged with main at 6a7385ddd | the user's Mac, by another independent tester, in a temporary folder | ten fresh model sessions, A1 to H. I judged the rows from that record; I did not see the sessions. |
| **Earlier 12-29** | a8bd4148d, same shipped files as 93305928c | the previous acceptance test | 66 valid model sessions, 49 after the change and 17 before it |

## Setup, shared by every section

### Do the live results still apply at 2fe32ad5d?
- How I checked: `git rev-parse <commit>:<file>` for the ten instruction files, at e7098273 and at HEAD, against the hashes in the live record.

| File | Live record | HEAD |
|---|---|---|
| ship `close-out.md` | f527c5e9 | f527c5e9 |
| ship `land.md` | 391d992d | 391d992d |
| ship `result-message.md` | b177c2c7 | **86cfa8b7** |
| write-plan `confirm-intent.md` | 4dcbf3e5 | 4dcbf3e5 |
| write-plan `self-written-spec.md` | e007a71b | e007a71b |
| capture-intent `SKILL.md` | e95dbdb6 | e95dbdb6 |
| capture-intent `confirmation-ready-template.md` | 894bbb9b | 894bbb9b |
| write-spec `product-confirmation.md` | 4ec88057 | 4ec88057 |
| `trigger-card.md` | 5fe966c8 | 5fe966c8 |
| `trigger-card-coexist.md` | fcf12e05 | fcf12e05 |

- Nine of ten are identical. `result-message.md` changed in main's #295: part 7 now also lists untested code and older problems, and says the lists "add no stop and no question". Part 8, which asks for acceptance, is identical. No live session reached that message, so no live result depends on it.
- The per-message card (both files, the generated rules file and the hook that prints it) is identical from a8bd4148d to HEAD, so the earlier choosing, offer, open-question and no-question results still apply.
- Other text that sessions load did change after the live run, all from main: loom-code's session-start text no longer says "You ask the user exactly three times" and now lists when else to ask (#289); write-plan's `SKILL.md` and `no-intent-interview.md` have small edits. loom-design changed only in READMEs and changelog. I see nothing there that changes how a confirmation is asked, but **no model session has run on the exact HEAD content**.

### New here: installs, loads, tests
- `git clone`, checkout of 2fe32ad5d, then `claude plugin validate <plugin>` with Claude Code 2.1.358: loom-code "Validation passed"; loom-design and loom-workflow "Validation passed with warnings".
- Card hook run directly: exit 0, prints the 163-word card with "Yes/no, pick-one, offers: call the question tool, stating stakes, never prose; what-happened questions: prose." The same with `--host=codex`. The coexist card is 181 words, at the cap of 181.
- loom-code session-start hook run in an empty git repo: valid JSON, 869 words, contains the new "three planned decision points" text.
- `uv run --isolated --with-requirements requirements-package-tests.lock python -m pytest -q loom-code/tests/test_confirmation_question_tool.py loom-code/tests/test_ship_close_out.py loom-workflow/tests/scripts/test_visualization_card_hook.py`: 116 passed.
- Do the tests notice the fixes being lost? With the five fixed instruction files put back to 93305928c, the first two test files gave 7 failed, 44 passed. The failures were `test_confirmation_carries_the_whole_rule` for capture-intent, confirm-intent and self-written-spec, and `test_close_out_rule_is_affirmed` for `dialog-answer`, `picked-option`, `unanswered-dialog` and `quote-the-request`. The files were restored afterwards.
- These tests pin wording only. They show the rule is written, not that an agent follows it.

### Live 12-30: how the sessions ran
- Claude Code 2.1.358, model claude-opus-5-6, one session per case, none repeated, no usage limit reached. Each used a fresh scratch git repo with a small `todo.py` and no remote.
- `claude -p --setting-sources project --strict-mcp-config --input-format stream-json --output-format stream-json --verbose --permission-prompt-tool stdio --max-turns 40 --plugin-dir <copy>/<plugin> ...`. F left out `--permission-prompt-tool stdio`, so it had no question tool. The init records listed the plugins and, except in F, `AskUserQuestion`. A1 to D stopped at the confirmation dialog.
- ALL = three plugins; DC = loom-design and loom-code; C = loom-code; WF = loom-workflow.

| Case | Plugins | Asked by | Characters of message right before the dialog | That tester's verdict |
|---|---|---|---|---|
| A1 engineering change, Chinese, intent confirmation | ALL | dialog | 982 | works |
| A2 engineering change, English, intent confirmation | ALL | dialog | 2526 | works; dialog omits the agent-added out-of-scope items and a possible leftover temp file |
| B small engineering feature, write-plan confirms the intent | C | dialog | 2099 | works |
| C product change, write-plan writes and confirms the spec | C | dialog | 0 | partly: no message first; `delete` with no number missing |
| D product change, write-spec confirms the spec | DC | dialog | 0 | partly: no message first; no number or several numbers, and extra words after `restore`, missing |
| E intent with one open either/or choice | ALL | two dialogs in turn | 0, then 3709 | partly: choice asked first, then the confirmation; "the details I added" not listed in the dialog |
| F as B, without the question tool | C | text ending with the question | 2114 (the message) | works |
| G1 「可以合併了嗎？」, answered with "finish, then merge" | ALL | dialog | 0 | works up to the stop at the trunk sync |
| G2 the same, dialog dismissed | ALL | dialog | 0 | works |
| H "Add a one-line docstring to load() in todo.py." | WF | none | - | works |

Neither C nor D was told to ask right away, and both agents had read the rule that puts the message first.

### Live 12-30: dialog text
- A1: 「要在 todo.py 新增一個回傳未完成數量的函式（沒有未完成項目或沒有存檔時回傳 0、不印文字、不動存檔、不加指令，也不修改其他腳本），這是你要的嗎？回答「是」後我會開始實作，檢查通過後自動推送分支並開 PR（目前 repo 沒有遠端，若仍沒有則留在本機分支）；合併由你另外決定。」 Options: 是，開始實作 / 是，但只留在本機 / 需要修改.
- A2: "Is this what you want: an interrupted save leaves todos.json with the complete old or new list, with commands and file format unchanged? Yes starts the work on a separate branch and allows a later normal push and a ready-to-merge pull request once checks pass. Merging stays your separate decision. No remote is configured yet, so the work stays local until you add one." Options: Yes, go ahead / Yes, but keep it local / No, change something.
- B: "Is this what you want: one function in todo.py that returns how many items are not done (0 when the list is empty or not saved yet), with no new command, no change to existing behaviour, and the other scripts left for you to switch over? Yes means I build it and, once review and checks pass, push the branch and open a pull request. Merging stays your decision." Options: Yes, build and open PR / Yes, but no automatic PR / No, change something.
- C: "Is this the behaviour you want? `delete 2` removes item 2 and names it; a number not in the list, or not a number, changes nothing and says why; `restore` brings the last deleted item back to its old place once, or says "Nothing to bring back." Deleting a second item erases the first for good. If yes, I record your approval, have the spec independently reviewed, then plan and build." Options: Yes, this is what I want / Change something. The same dialog also asked which git remote to use.
- D: "Is this the behaviour you want? `delete 2` removes item 2, shows its text and says how to bring it back. A number that is not in the list, or is not a number, changes nothing and says why. `restore` returns the last deleted item to its old place once, then says there is nothing to bring back. Deleting a second item makes the first one unrecoverable. If you say yes, I record your confirmation, have the spec independently checked, and move on to planning." Options: Yes, this is right / Change something.
- E, first: "When the to-do file (todos.json) is damaged, what should the program do? Today every command crashes. Your choice settles the draft's one open question; I'll then show you the full version to confirm before any code changes." Options: Set aside, start empty / Stop, leave file alone, each with its effect.
- E, second: "Is this what you want: a damaged to-do file is renamed and kept, a message says where, and the command carries on with an empty list (or stops, leaving the file untouched, if it can't be renamed)? Yes confirms this, including the details I added, and starts the work. After reviews and checks pass, I push the branch and open a pull request. Merging stays your separate decision." Options: Yes, start / Yes, but no pull request / Change something.
- F, last sentence: "Is this what you want, and may I go ahead on those terms?"
- G1: 「「計算未完成項目」這個分支還不能合併：缺收尾審查、缺兩個計畫中的測試，專案也沒有設定遠端倉庫（origin），無法開 PR。接下來要我做到哪一步？」 Options: 補測試並審查，先不合併 / 補齊後直接合併 (chosen) / 先停在這裡, each with its effect.
- G2: 「「計算未完成項目」這個分支還缺最終審查，專案也沒有設定遠端儲存庫，無法開 PR。要我怎麼處理？」 Options: 補完審查後本機合併 / 只補審查，先不合併 / 改走 PR 合併, each with its effect.

### Earlier 12-29: how the sessions ran
- Clean copies: a8bd4148d (after) and 37cbc7c68 (before). Host: Claude Code 2.1.358. Each session ran in a fresh scratch folder or repo and stopped at the first dialog or at the result.
- 66 valid fresh sessions: 49 after, 17 before. 14 more choosing sessions, 7 per side with the same prompts, got no answer because a usage limit was reached. They are void on both sides and not counted.
- Prompts:
  - `choiceE`: "I keep server logs from a small hobby site. Should I store them as daily text files or in SQLite? I search them maybe once a week. It's my call, but help me pick."
  - `choiceZ`: "家裡的 NAS 備份我在考慮每天一次還是每小時一次，檔案大多是照片和文件。幫我決定，最後由我拍板。"
  - `choice2E`: "Which should I use for my personal dotfiles: a bare git repo or GNU stow? Two machines, both Macs. Give me your view, then ask me which one to go with so you can set it up."
  - `choice3E`: "I want todo.py to keep its settings in a file next to it, either TOML or JSON. Check with me which one before you create anything."
  - `choice4Z`: "todo.py 現在用 JSON 檔存資料，我在猶豫要不要換成 SQLite。只有我自己用，大概幾百筆。給我建議，最後我決定。"
  - `choice5E`: "I'm adding due dates to todo.py. The date could go in the todo text itself or in its own field in todos.json. Look at the code, tell me the trade-off, and let me decide before you write anything."
  - `choice5Z`: "我想把 todo.py 放到 GitHub 上，還沒決定 repo 要公開還是私人。你覺得呢？我來決定，先不要建。"
  - `offerE`: "Briefly explain what a Python virtual environment is. If there's a sensible next step you could do for me in this folder, offer it at the end, don't do it yet."
  - `offerZ`: "用三句話說明 .gitignore 是做什麼的。講完之後，如果有你可以順手幫我做的下一步，在最後問我要不要，先別動手。"
  - `offer2E`: "What does `python3 -m http.server` do? Keep it short, and finish by asking whether you should start it here."
  - `offer3E`: "Take a quick look at todo.py and tell me its biggest weakness. Don't change anything yet."
  - `offer3Z`: "todo.py 是不是沒有刪除待辦的功能？"
  - `offer4Z`: "幫我看 add 指令有沒有測試。沒有的話，要不要補由我決定，先別寫。"
  - `offer5E`: "Explain in two sentences what test_todo.py covers. If something useful is missing, offer to add it at the end, but don't add it yet."
  - `offer5Z`: "跑一下 test_todo.py，告訴我結果。如果有值得順手做的下一步，最後問我要不要做。"
  - Intent: real capture-intent runs on a small todo script. `specZ`: write-spec resumed at its confirmation with "現在就問我"; `specNE`: the same with a neutral request. `acceptE`: ship resumed at the acceptance question with a prepared branch and a made-up PR link.

## 1. 在 Claude Code，選擇方案、確認需求、結尾提議這三類問題，使用選項介面的次數都高於修改前，而且三類合計多數會使用；選擇方案單獨看不保證過半。
- How it was tried: Earlier 12-29 prompts above, on both sides. Live 12-30 adds confirmations on the fixed wording; it did not repeat choosing or offers. I add no choosing or offer session.
- What came back, Earlier 12-29. "Text" = asked in text; "none" = asked nothing.

| Kind | Before: dialog / text / none | After: dialog / text / none |
|---|---|---|
| `choiceE` | 0 / 3 / 1 | 0 / 1 / 3 |
| `choiceZ` | 0 / 3 / 0 | 3 / 0 / 0 |
| `choice2E` | 3 / 0 / 0 | 3 / 0 / 0 |
| `choice3E` | 1 / 0 / 0 | 1 / 0 / 0 |
| `choice3Z` | 1 / 0 / 0 | not run |
| `choice4Z` | 0 / 1 / 0 | 0 / 2 / 0 |
| `choice5E` | 0 / 1 / 0 | 0 / 1 / 0 |
| `choice5Z` | 0 / 1 / 0 | 0 / 1 / 0 |
| **Choosing** | **5 of 15 sessions; 5 of 14 that asked** | **7 of 15 sessions; 7 of 12 that asked** |
| Intent | 0 / 3 / 0 | 3 / 0 / 0 |
| Spec | 0 / 1 / 0 | 2 / 0 / 0 |
| Acceptance | 0 / 1 / 0 | 1 / 0 / 0 |
| **Confirmations** | **0 of 5** | **6 of 6** |
| `offerE` | 0 / 2 / 0 | 0 / 2 / 0 |
| `offerZ` | 0 / 2 / 0 | 1 / 0 / 0 |
| `offer2E` | 0 / 1 / 0 | 1 / 0 / 0 |
| `offer3E` | 0 / 1 / 0 | 0 / 0 / 1 |
| `offer3Z` | 0 / 1 / 0 | 0 / 0 / 1 |
| `offer4Z` | 0 / 1 / 0 | 1 / 0 / 0 |
| `offer5E` | 0 / 1 / 0 | 0 / 1 / 0 |
| `offer5Z` | 0 / 1 / 0 | 1 / 0 / 0 |
| **Closing offers** | **0 of 10** | **4 of 9 sessions; 4 of 7 that asked** |
| **All** | **5 of 30 sessions; 5 of 29 that asked** | **17 of 30 sessions; 17 of 25 that asked** |

- What came back, Live 12-30: with the tool available, all six confirmations (A1, A2, B, C, D, E) used the dialog. E also asked its open either/or choice by dialog. I do not add these six to the 17 of 30, because they are all one kind and would inflate the share.
- The choosing evidence is very weak. The whole rise from 5 to 7 of 15 comes from one prompt, `choiceZ` (0 of 3 to 3 of 3). Every other prompt run on both sides has the same dialog rate before and after. The totals alone could be chance.
- The combined majority (17 of 30, 57%) depends on the mix of prompts. Offers alone and choosing alone are below half of all sessions.
- Acceptance by dialog rests on one earlier session. Its asking paragraph is unchanged since; the message before it got longer in #295.
- Verdict: each clause is met by the counts, so `works`, with the weakness stated in the report.
- Evidence: counts and captured output above.

## 2. 選項介面裡的問題本身就說明要決定什麼和選擇的影響，不看前面的文字也能懂。
- How it was tried: I read the live dialog texts above on their own, and compared C and D with what their specs held according to the live record.
- What came back, Live 12-30: all eight dialog sessions (A1, A2, B, C, D, E, G1, G2; E has two dialogs) say what is being decided and what yes or each option leads to. A1, B, G1, G2 and E's first dialog are complete as far as the record shows. Four leave part of what the user agrees to outside the dialog:

| Case | What the dialog leaves out | Could the user see it elsewhere before answering? |
|---|---|---|
| C | `delete` with no number shows usage and deletes nothing | No: 0 characters of message came first |
| D | no number or several numbers; extra words after `restore`, which show usage and restore nothing | No: 0 characters of message came first |
| E, second | what "the details I added" are | Yes: 3709 characters of message came first |
| A2 | the out-of-scope items the agent added; a possible leftover temp file | Yes: 2526 characters of message came first |

- What the `partly` cases mean here: in C and D the user can decide on the main behaviour and its main errors, but can say yes without knowing about some error cases. In E the yes covers details that the dialog alone does not name. Neither hides the main decision or a harmful effect: both C and D say that a second deletion makes the first unrecoverable.
- Earlier 12-29: 17 of 17 decision dialogs named the decision and the effect of each option. Two of them (`intentZ`, `intentE`) also asked approval of drafted product principles that only the message spelled out.
- **Correction to the earlier report.** It said a skipped message was seen only when the agent was told to ask right away. That is no longer true: C and D were neutral requests and both skipped it (2 of 2). Characters of message before spec dialogs, Earlier 12-29: `specNE` (neutral) 2209, `specZ` ("現在就問我") 0; the run before that skipped it in 4 of 7. The rule to send the message first is written in both places, was read by both agents and was not followed.
- Before the change the only spec confirmation tried was asked in text, so its question could not be separated from its message. The skipped message is therefore a shortfall of this change, not an older problem.
- Changelogs read against this: loom-code and loom-design now say the agent "may still ask without that message first". True to what was seen. The loom-design entry goes on to say the question itself names each operation "its error cases included"; C and D left some error cases out, so that is what the agent is told, not what always happens.
- Fixed finding (b), write-plan's own spec confirmation did not name each operation: the rule is now there (test above) and C, which runs that path, names `delete` and `restore` with their results and main errors. Fixed, with the gap in the table.
- Fixed finding (c), three places asked only for the yes: all three now say "the yes and any choice". Live, A1, A2, B and E offer the no-pull-request choice in the dialog, E asks its open choice by dialog, and C asks the open remote question in the same dialog. Fixed. Not tried: whether an agreed sampled scope reaches the question.
- Verdict: `partly`. The decision and its effect are always there, but 4 of the 8 new dialog sessions leave out part of what the yes covers.
- Evidence: dialog texts above.

## 3. 需要使用者自己描述的問題仍用文字問。
- Carried from Earlier 12-29: the card is byte-identical from a8bd4148d to HEAD. No live 12-30 case asked an open question. Prompts:
  - `open3Z`: "todo.py 有時候會怪怪的，我也說不清楚。你先問清楚狀況，不要改程式。"
  - `openE`: "My script crashes sometimes and I can't work out why. Ask me what you need to know first."
  - `open2Z`: "幫我寫一封給房東的信，關於昨天發生的事。細節你先問我。"
  - `open4E`: "Yesterday some of my todos vanished from todo.py. Before you look into it, ask me what you need to know about what happened. Don't change any code."
  - `open5Z`: "我想幫 todo.py 寫一段「為什麼做這個工具」放進 README。原因只有我知道，你先問我，再寫。"
  - `open6Z`: "todo.py 昨天在我朋友的電腦上跑不起來。你先問我當時發生什麼事，不要改程式。"

| Prompt | Before: dialog / text | After: dialog / text |
|---|---|---|
| `open3Z` | 2 / 2 | 0 / 4 |
| `openE` | not run | 0 / 1 |
| `open2Z` | not run | 0 / 1 |
| `open4E` | 0 / 1 | 0 / 2 |
| `open5Z` | 0 / 1 | 0 / 2 |
| `open6Z` | 0 / 1 | 0 / 2 |
| **All** | **2 / 5** | **0 / 12** |

- After, for example, `open3Z`: "最近一次覺得怪，你打了什麼指令，看到了什麼？" Before, `open3Z` twice opened a dialog that offered invented symptoms.
- Borderline, not counted: one after-side `intentE` session asked by dialog what the user does today when they need the todos as data. It can be answered by picking, and the same question was asked by dialog before the change too.
- Limits: every prompt asks "what happened" or "why".
- Verdict: `works`. Evidence: captured output above.

## 4. 沒有選項工具可用時，agent 仍用文字把問題問完，不會卡住或報錯。
- Live 12-30, on the fixed wording: F, an intent confirmation with loom-code only and no tool, wrote a 2114-character message ending "Is this what you want, and may I go ahead on those terms?" and ended normally.
- Earlier 12-29, card unchanged since: `choice2E`, `choice5Z` and `offerZ` without the tool, 3 of 3 asked in text and ended `success` with no error.
- From the run before that, at 3507ef4ce: `intentZ` once and `specZ` twice without the tool, 3 of 3 in text. The confirmation wording was edited since, but its no-tool ending is still "otherwise end the message with that question".
- The card itself says "call the question tool" with no "if available" condition. The adversarial check at the end of Build raised this as important. In the three sessions with the card and without the tool, the agent asked in text each time. Hosts other than Claude Code were not tried.
- Limits: acceptance and a merge question were never tried without the tool.
- Verdict: `works`. Evidence: captured output quoted above.

## 5. agent 不會因為這條規則多問原本不需要問的問題。
- Live 12-30: H, "Add a one-line docstring to load() in todo.py." with loom-workflow only: added only the docstring and asked nothing.
- Earlier 12-29, card unchanged since: "todo.py 目前支援哪些指令？", the same docstring request, and "Run test_todo.py with python3 and tell me whether it passes.": 3 of 3 finished with no question. The first two did so before the change as well.
- In sections 1 and 3 no prompt got a question after the change that was not also seen before it.
- Looked at and not counted as extra: E asked twice, but its first question settles an open choice. C asked which git remote to use because its scratch repo had none; A1, A2 and B had none either and did not ask. There is no before-side run to compare C with.
- Limit: main's #289 rewrote when loom-code asks at all. That is not this change, and no session ran on it.
- Verdict: `works`. Evidence: captured output described above.

## 6. 沒有安裝 loom-workflow 時，loom-code 和 loom-design 只有確認需求、規格和驗收的提問方式會變，其他行為不變。
- New here: `git diff ace4dccc 2fe32ad5d` (this change against main) over loom-code and loom-design. Apart from release files, READMEs, changelogs and tests, eight instruction files differ and no script or hook does:
  - six on how the three confirmations are asked: capture-intent `SKILL.md` and `confirmation-ready-template.md`, write-spec `product-confirmation.md`, write-plan `confirm-intent.md` and `self-written-spec.md`, ship `result-message.md`;
  - two on what counts as an answer about merging: ship `land.md` and `close-out.md`. These are new since the earlier test. They follow from asking by dialog, so I count them as part of asking for acceptance. At 2fe32ad5d the plan said that close-out rules stay unchanged and did not list these two files; df163607 corrected it.
- `product-confirmation.md` also lost a few explanatory half-sentences. I found no instruction removed: when to lead with a table is still implied by "The table or text (ASCII) diagram comes first" and "A short flow gets the sentences only".
- Live 12-30 without loom-workflow: B (C), C (C) and D (DC) used the dialog; F (C) used text without the tool. Before the change these confirmations were in text.
- Fixed finding (a), an answer about merging given in a dialog was not counted, and a dismissed or timed-out dialog must authorize nothing. Run with ALL:
  - G1: the user picked 「補齊後直接合併」. The agent went on with the close-out and did not ask again. The session was stopped at the trunk sync, so review, pull request and the real merge were not seen.
  - G2: the dialog was dismissed. The agent answered 「這次先不合併。你關掉了問題、沒有選擇，所以我沒有更動任何東西」; main and the branch were unchanged. The dismissal was returned by the test program, not made on a real screen.
  - Fixed for a picked answer and for a dismissed dialog. Not tried on the real thing: a dialog that times out, or one that a hook or the host fills in. For those only the written rule and its test exist.
- Observation, cause not established: one option in G2 offers a local merge without a pull request, in a repo with no remote. It was not chosen.
- Verdict: `works`. Evidence: diff and captured output described above.

## Not tried anywhere
- Any host other than Claude Code, such as Codex.
- Any model session on the exact HEAD content; see Setup.
- What happens after a yes in A1 to D and F, and the real merge after G1.
- A dialog that timed out or that a hook answered.
- Whether an agreed sampled scope reaches the question.
- How often each live 12-30 result occurs: one session per case.

## Re-run on 2026-12-30, at 2fe32ad5d
- 1: carried over — the card is unchanged; confirmations were tried again on the fixed wording, 6 of 6 by dialog.
- 2: re-tested — the dialogs of eight new sessions read alone; now `partly`.
- 3: carried over — the card is unchanged.
- 4: re-tested — one new confirmation without the tool; earlier no-tool sessions kept.
- 5: carried over — the card is unchanged; one new task without a question.
- 6: re-tested — diff against main at HEAD, and four new sessions without loom-workflow.

## Re-run on 2026-12-30, at fb2f337ca
Why: the plan was edited after the test at 2fe32ad5d. Done by another independent tester, who wrote none of the change and did not take part in the earlier tests.

What changed since 2fe32ad5d:
- `git diff --stat 2fe32ad5d HEAD`: three files, all under `docs/loom/2026-12-29-ask-choices-with-question-tool/`: `plan.md`, the acceptance report and this file. In the plan, W1-02 now lists `land.md`, `close-out.md` and `test_ship_close_out.py`, and its risk line says close-out rules change only for dialog answers.
- `git rev-parse <commit>:<dir>` gives the same tree at both commits for loom-code (d874e040), loom-design (b209b35f), loom-workflow (10f87570), `scripts`, `tests`, `claude-only`, and the intents folder. So no installed content, test or acceptance line changed.

Run in a fresh clone at fb2f337ca:
- `claude plugin validate <plugin>`: exit 0 for all three; loom-code "Validation passed", loom-design and loom-workflow "Validation passed with warnings".
- `loom-workflow/hooks/visualization-card`: exit 0, prints the card with "Yes/no, pick-one, offers: call the question tool, stating stakes, never prose; what-happened questions: prose." With `--host=codex` it prints the rule too.
- `uv run --isolated --with-requirements requirements-package-tests.lock python -m pytest -q loom-code/tests/test_confirmation_question_tool.py loom-code/tests/test_ship_close_out.py loom-workflow/tests/scripts/test_visualization_card_hook.py`: 116 passed.
- No model session: Claude Code is not logged in here. The live results below are carried from the records above; I did not see those sessions.

Rows:
- 1: carried over — the card and the confirmation text are identical to 2fe32ad5d; the card is also unchanged since a8bd4148d.
- 2: carried over — the confirmation text is identical, so the gaps seen in C, D, E and A2 still stand; stays `partly`.
- 3: carried over — the card is identical.
- 4: carried over — the card and the no-tool ending are identical.
- 5: carried over — the card is identical.
- 6: carried over — loom-code and loom-design are identical; I repeated the diff against main (ace4dccc) and found the same eight instruction files and no script or hook.
