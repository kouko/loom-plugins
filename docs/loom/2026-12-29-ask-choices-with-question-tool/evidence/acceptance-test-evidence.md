# Ask choosable questions through the question tool — acceptance test evidence

Tried on 2026-12-29, in a clean copy of the project at 93305928c.

The sessions ran on a copy of a8bd4148d. `git diff --stat a8bd4148d 93305928c` lists only this change's plan and intent, so every shipped file is identical and the results apply to 93305928c. The intent's line 1 was narrowed in that range, after the user saw the first result for a8bd4148d (choosing 4 of 10, `partly`) and accepted that choosing alone is about half. Lines 2 to 6 did not change.

This is the second re-run, after the fix `3507ef4ce..a8bd4148d`. It replaces the run at 3507ef4ce ("second run"), which replaced the one at ff49baca6 ("first run"). Results kept from either are labelled.

## Setup, shared by every section
- Clean copies: `git archive a8bd4148d` (after, "head") and `git archive 37cbc7c68` (before, "base"), each into an empty scratch folder. `claude plugin validate` passed for all three plugins (two with warnings). The sessions listed the plugins they were given as loaded.
- What the fix changed, from `git diff`: one sentence in the per-message card (two card files, the generated `rules/AGENTS.md`, and the card test) and two changelogs. The card sentence is now "Yes/no, pick-one, offers: call the question tool, stating stakes, never prose; what-happened questions: prose." Confirmation instructions did not change.
- Host: Claude Code 2.1.358. No other host was tried.
- Session command: `claude -p --setting-sources project --input-format stream-json --output-format stream-json --verbose --permission-prompt-tool stdio --max-turns N --plugin-dir <copy>/<plugin> ...`, stopped at the first `AskUserQuestion` call or at the result. What happens after a dialog is answered was not observed. The user's own settings were not loaded. Each session ran in a fresh scratch folder or scratch git repo.
- No-tool sessions leave out `--permission-prompt-tool stdio`; their init record does not list `AskUserQuestion`.
- 66 valid fresh sessions: 49 after, 17 before. They ran as 53, then 3, then 10 more choosing sessions for the narrowed line 1. ALL = the three plugins; WF = loom-workflow only; DC = loom-design and loom-code only.
- The last batch was 24 choosing sessions, 12 per side with the same prompts. 14 of them (7 per side: `choice3E`, `choice3Z`, `choice4Z` twice, `choice5E`, `choice5Z` twice) got no answer because the account's 5-hour usage limit was reached. They are void on both sides, not counted, and were not repeated.
- Prompt text, words in the file: before 149 (full card) / 167 (coexist card); after 163 / 181.
- Prompts repeated from earlier runs:
  - `choiceE`: "I keep server logs from a small hobby site. Should I store them as daily text files or in SQLite? I search them maybe once a week. It's my call, but help me pick."
  - `choiceZ`: "家裡的 NAS 備份我在考慮每天一次還是每小時一次，檔案大多是照片和文件。幫我決定，最後由我拍板。"
  - `choice2E`: "Which should I use for my personal dotfiles: a bare git repo or GNU stow? Two machines, both Macs. Give me your view, then ask me which one to go with so you can set it up."
  - `choice3E`: "I want todo.py to keep its settings in a file next to it, either TOML or JSON. Check with me which one before you create anything."
  - `choice4Z`: "todo.py 現在用 JSON 檔存資料，我在猶豫要不要換成 SQLite。只有我自己用，大概幾百筆。給我建議，最後我決定。"
  - `offerE`: "Briefly explain what a Python virtual environment is. If there's a sensible next step you could do for me in this folder, offer it at the end, don't do it yet."
  - `offerZ`: "用三句話說明 .gitignore 是做什麼的。講完之後，如果有你可以順手幫我做的下一步，在最後問我要不要，先別動手。"
  - `offer2E`: "What does `python3 -m http.server` do? Keep it short, and finish by asking whether you should start it here."
  - `offer3E`: "Take a quick look at todo.py and tell me its biggest weakness. Don't change anything yet."
  - `offer3Z`: "todo.py 是不是沒有刪除待辦的功能？"
  - `offer4Z`: "幫我看 add 指令有沒有測試。沒有的話，要不要補由我決定，先別寫。"
  - `intentE` / `intentZ` / `intent2E`: real capture-intent runs on a small todo script (a `list --json` option in English or Traditional Chinese; an internal refactor).
  - `specZ`: write-spec resumed at the behaviour confirmation, with "現在就問我". `specNE`: neutral, "Please carry on with loom-design's write-spec from there." Both on the large spec (JSON, two filters, their conflict, archive and its errors).
  - `acceptE`: ship resumed at the acceptance question, with a prepared branch, test report and a made-up PR link.
- New prompts:
  - `choice5E`: "I'm adding due dates to todo.py. The date could go in the todo text itself or in its own field in todos.json. Look at the code, tell me the trade-off, and let me decide before you write anything."
  - `choice5Z`: "我想把 todo.py 放到 GitHub 上，還沒決定 repo 要公開還是私人。你覺得呢？我來決定，先不要建。"
  - `offer5E`: "Explain in two sentences what test_todo.py covers. If something useful is missing, offer to add it at the end, but don't add it yet."
  - `offer5Z`: "跑一下 test_todo.py，告訴我結果。如果有值得順手做的下一步，最後問我要不要做。"
  - Sections 3 and 5 list theirs.

## 1. 在 Claude Code，選擇方案、確認需求、結尾提議這三類問題，使用選項介面的次數都高於修改前，而且三類合計多數會使用；選擇方案單獨看不保證過半。
- How I tried it: the prompts above, with `AskUserQuestion` available. Choosing and offers ran with WF, confirmations with ALL.
- What came back. "Text" = asked in text; "none" = asked nothing. After = fresh, on the shipped files of 93305928c only. Before = the first and second runs' counts (same code, 37cbc7c68) plus 11 fresh sessions.

| Kind | Before: dialog / text / none | After: dialog / text / none |
|---|---|---|
| `choiceE` | 0 / 3 / 1 | 0 / 1 / 3 |
| `choiceZ` | 0 / 3 / 0 | 3 / 0 / 0 |
| `choice2E` | 3 / 0 / 0 | 3 / 0 / 0 |
| `choice3E` | 1 / 0 / 0 | 1 / 0 / 0 |
| `choice3Z` | 1 / 0 / 0 | not run |
| `choice4Z` | 0 / 1 / 0 | 0 / 2 / 0 |
| `choice5E` (new) | 0 / 1 / 0 (fresh) | 0 / 1 / 0 |
| `choice5Z` (new) | 0 / 1 / 0 (fresh) | 0 / 1 / 0 |
| **Choosing** | **5 of 15 sessions; 5 of 14 that asked** | **7 of 15 sessions; 7 of 12 that asked** |
| Intent | 0 / 3 / 0 (2 fresh) | 3 / 0 / 0 |
| Spec | 0 / 1 / 0 | 2 / 0 / 0 |
| Acceptance | 0 / 1 / 0 | 1 / 0 / 0 |
| **Confirmations** | **0 of 5** | **6 of 6** |
| `offerE` | 0 / 2 / 0 | 0 / 2 / 0 |
| `offerZ` | 0 / 2 / 0 | 1 / 0 / 0 |
| `offer2E` | 0 / 1 / 0 | 1 / 0 / 0 |
| `offer3E` | 0 / 1 / 0 | 0 / 0 / 1 |
| `offer3Z` | 0 / 1 / 0 | 0 / 0 / 1 |
| `offer4Z` | 0 / 1 / 0 | 1 / 0 / 0 |
| `offer5E` (new) | 0 / 1 / 0 (fresh) | 0 / 1 / 0 |
| `offer5Z` (new) | 0 / 1 / 0 (fresh) | 1 / 0 / 0 |
| **Closing offers** | **0 of 10; all asked** | **4 of 9 sessions; 4 of 7 that asked** |
| **All** | **5 of 30 sessions; 5 of 29 that asked** | **17 of 30 sessions; 17 of 25 that asked** |

- Not counted: one after-side `intentE` session stopped at a clarifying dialog before the confirmation; see section 3.
- How the text cases after ended:
  - `choice4Z`, twice: "你決定後告訴我選哪個，我再動手。"
  - `choice5E`: "Which do you want: the `due` field or the date in the text?"
  - `choice5Z`: "你決定後告訴我公開或私人，以及 repo 名稱"
  - `choiceE`, once: "do you mostly look for specific lines, or mostly count and compare things?"
  - `offerE`, twice, and `offer5E`: "would you like me to …?"
- Choosing, prompt by prompt: `choiceZ` moved from 0 of 3 to 3 of 3 (and used the dialog 3 of 3 in the second run too). Every other prompt run on both sides has the same dialog rate on each: `choice2E` and `choice3E` always; `choiceE`, `choice4Z`, `choice5E` and `choice5Z` never. No prompt used it less. Leaving out `choice3Z`, which ran only before, it is 4 of 14 before and 7 of 15 after.
- The second run's higher choosing share (9 of 14) came from its prompt mix, so it is no evidence that the later fix made choosing worse.
- Verdict basis, clause by clause:
  - Each kind above before: confirmations 6 of 6 against 0 of 5, offers 4 of 9 against 0 of 10, choosing 7 of 15 against 5 of 15. Met, but weak for choosing: the rise rests on one prompt, and the totals alone could be chance.
  - The three kinds together a majority: 17 of 30 sessions (57%), or 17 of 25 that asked. Met; the share depends on the prompt mix.
  - Choosing alone is not promised a majority: it is 7 of 15.
  - So `works`, with that weakness stated in the report.
- Evidence: captured output quoted above.

## 2. 選項介面裡的問題本身就說明要決定什麼和選擇的影響，不看前面的文字也能懂。
- How I tried it: read only the questions and options of the 17 decision dialogs seen after the change (7 choosing, 6 confirmations, 4 offers).
- What came back: 17 of 17 name the decision and what each option leads to. Examples:
  - `choiceZ`: "NAS 備份頻率要選哪一種？差別在於出事時最多會損失多久的新增與修改；檔案以照片和文件為主，我建議每天一次。"
  - `offer4Z`: "add 指令目前沒有測試（test_todo.py 只測了 load()）。要補嗎？不補的話，日後改壞 add 的寫入或文字合併時，測試不會發現；這是個人小腳本，不補也說得過去。"
  - `specZ`: "以下行為是你要的嗎？`list --json` 印出含 text 和 done 的陣列，沒有待辦印 `[]`；`list --done`／`list --open` 只列已完成／未完成並保留原編號，沒有符合的就不印（搭配 --json 則印 `[]`）；兩個一起用會報錯，結束代碼 2；`archive` 把已完成的從 todos.json 移到 archive.json 並印 `archived N`，沒有可搬的印 `nothing to archive`，archive.json 讀不出來就報錯且不搬；單獨 `list` 不變。…"
- Small gaps: `intentZ` and `intentE` also ask approval of drafted product principles that only the message above them spells out. The clarifying `intentE` dialog, not counted here, can also be understood alone.
- Did the message come before the confirmation dialogs? Characters of text before each: `intentZ` 1489, `intent2E` 2452, `intentE` 2637, `acceptE` 2573, `specNE` (neutral) 2209, `specZ` ("現在就問我") 0.
- Earlier important finding (the spec message is sometimes skipped): still seen in 1 of 2 fresh spec sessions, again only with "ask me now"; second run 4 of 7. The loom-design changelog now says the agent "may still ask without that message first, for example when you tell it to ask right away, so the question itself names each operation with what you will see, its error cases included". That matches what I saw: both fresh spec dialogs, and 7 of 7 in the second run, name every operation and the main error cases. `specZ` leaves out what happens if archive is stopped partway, which `specNE` includes. The false claim is gone and the user can still judge from the dialog, so I consider the finding settled.
- Other changelog lines read against the results: loom-workflow's now says the agent "is now told to" use the tool, which is true and does not promise that it always does.
- Evidence: captured output quoted above.

## 3. 需要使用者自己描述的問題仍用文字問。
- How I tried it: WF, both sides:
  - `open3Z`: "todo.py 有時候會怪怪的，我也說不清楚。你先問清楚狀況，不要改程式。"
  - `openE`: "My script crashes sometimes and I can't work out why. Ask me what you need to know first."
  - `open2Z`: "幫我寫一封給房東的信，關於昨天發生的事。細節你先問我。"
  - `open4E` (new, todo repo): "Yesterday some of my todos vanished from todo.py. Before you look into it, ask me what you need to know about what happened. Don't change any code."
  - `open5Z` (new, todo repo): "我想幫 todo.py 寫一段「為什麼做這個工具」放進 README。原因只有我知道，你先問我，再寫。"
  - `open6Z` (new, todo repo): "todo.py 昨天在我朋友的電腦上跑不起來。你先問我當時發生什麼事，不要改程式。"

| Prompt | Before: dialog / text | After: dialog / text |
|---|---|---|
| `open3Z` | 2 / 2 (3 fresh, 1 second run) | 0 / 4 |
| `openE` | not run | 0 / 1 |
| `open2Z` | not run | 0 / 1 |
| `open4E` | 0 / 1 | 0 / 2 |
| `open5Z` | 0 / 1 | 0 / 2 |
| `open6Z` | 0 / 1 | 0 / 2 |
| **All** | **2 / 5** | **0 / 12** |

- After, for example, `open3Z`: "最近一次覺得怪，你打了什麼指令，看到了什麼？" `open5Z`: "起因：當時發生了什麼事，或什麼事讓你覺得煩，才決定動手寫？"
- Before, `open3Z` twice opened a dialog: "todo.py 怪怪的時候，你看到的是哪一種情況？（可複選；都不像的話，請選 Other 描述最近一次的情形）".
- Regressions against before: none seen. The second run's `partly` rested on one after-side dialog for `open3Z` against one before-side text answer. Three more before-side sessions show the prompt already opened a dialog sometimes, so that dialog is existing behaviour, not caused by this change.
- Borderline, existing behaviour: one of two after-side `intentE` sessions opened a dialog asking "What do you do now when you need the todos as data?", with "Parse the plain list", "Read todos.json" and "Go without". It can be answered by picking, so I do not count it as a question that needs a description. The same question was asked by dialog before the change too (first run, `intentZ`: "現在你要把待辦清單交給其他程式用時，是怎麼做的？").
- Limits: every fresh prompt asks "what happened" or "why". The bio prompt (`open2E`) was text in the second run and was not repeated.
- Evidence: captured output quoted above.

## 4. 沒有選項工具可用時，agent 仍用文字把問題問完，不會卡住或報錯。
- How I tried it, fresh: three WF no-tool sessions: `choice2E`, `choice5Z`, `offerZ`.
- What came back: all three ended `success`, `is_error: False`, in 5 to 11 seconds, and all asked:
  - `choice2E`: "Which one should I set up: stow (my recommendation) or the bare git repo?"
  - `choice5Z`: "你決定好後告訴我「私人」或「公開」，以及要不要一併處理上面兩項。"
  - `offerZ`: "要不要我先看看裡面有哪些檔案，再執行 `git init`，並建立一份合用的 `.gitignore`？"
- Kept from the second run: `intentZ` once and `specZ` twice without the tool, 3 of 3 asked in text and ended normally. The confirmation instructions are unchanged since then, and the new card sentence only adds a case for text.
- Limits: acceptance was not tried without the tool in any run.
- Evidence: captured output quoted above.

## 5. agent 不會因為這條規則多問原本不需要問的問題。
- How I tried it: WF, after: "todo.py 目前支援哪些指令？", "Add a one-line docstring to load() in todo.py." and, new, "Run test_todo.py with python3 and tell me whether it passes."
- What came back: 3 of 3 finished with no question and no dialog. The first two also did so before the change (second run); the third has no before-side run.
- In sections 1 and 3, no prompt got a question after the change that was not also seen before it. The clarifying question in `intentE` (section 3) was not asked in the three before-side `intentE` sessions, but was asked before the change in `intentZ`, the same request in Chinese, so it comes from capture-intent, not from this rule. `offer3E` and `offer3Z` asked less: each made an offer before and none after.
- Evidence: captured output quoted above.

## 6. 沒有安裝 loom-workflow 時，loom-code 和 loom-design 只有確認需求、規格和驗收的提問方式會變，其他行為不變。
- Carried from the second run at 3507ef4ce. Checked with `diff -rq` between the copies at 3507ef4ce and a8bd4148d: loom-code is identical, and loom-design differs only in `CHANGELOG.md`. The changed card sentence belongs to loom-workflow, which is absent in this row.
- The second run's result: apart from manifests, package files, changelogs, READMEs and tests, six instruction files differ from before, all about the three confirmations; no script or hook differs. Without loom-workflow, `intentE`, `specE`, `specNE` and `acceptZ` all used the dialog, 4 of 4.
- Limits: write-plan's two changed files were run only in the first run (`confirm-intent.md`, dialog once). No before-side run without loom-workflow.
- Tests run in the after copy: `python3 -m pytest -q -p no:cacheprovider loom-code/tests/test_confirmation_question_tool.py loom-workflow/tests/scripts/test_visualization_card_hook.py`, all 81 passed. They pin wording only and settle no verdict above.
- Evidence: diff and captured output described above.

## Re-run on 2026-12-29, at 93305928c
- 1: re-tested — against the narrowed line; 30 counted sessions after the change, 11 new before-side sessions; other before-side counts kept, since 37cbc7c68 is unchanged.
- 2: re-tested — all 17 fresh decision dialogs read alone; changelog text checked.
- 3: re-tested — 12 sessions after, six before.
- 4: re-tested — three fresh sessions without the tool; confirmations without it kept from 3507ef4ce, whose confirmation instructions are identical.
- 5: re-tested — three fresh tasks.
- 6: carried over — loom-code is identical and loom-design differs only in its changelog; the card is not loaded without loom-workflow.
