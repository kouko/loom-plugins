# Message trials (Acceptance 9)

Commit ids here are those before the branch was rebased onto `deb0888ec`, a
documents-only trunk update. After it: db84a9e67 is 90fc7a911, 7b404a6b1 is 0f006b631, e6e95f8ad is
1ac8e168d, 8b94d9542 is f5d95fc3c and 4bf8cd0b1 is a3fbab925.

Fresh agents that had not seen the discussion or taken part in the change wrote
confirmation and result messages from the rule texts alone. The last version of
each message is kept in full below.

| Message | Written from | Rules at | Subject |
|---|---|---|---|
| confirm-1 | capture-intent | `7b404a6b1` | request behind #275, repository at the commit before it |
| confirm-2 | capture-intent | `7b404a6b1` | request behind #274, repository at the commit before it |
| confirm-3 | write-plan, loom-design absent | `e6e95f8ad` | request behind #276, repository at the commit before it |
| result-1 | ship | `8b94d9542` | #274, `40ebd9a04^..40ebd9a04` |
| result-2 | ship | `e6e95f8ad` | #276, `5726230c3^..5726230c3` |
| result-3 | ship | `8b94d9542` | this change, `99067bb2f...8b94d9542`, assuming an open PR and no acceptance report |

Every message has several levels of decision; confirm-3 and result-3 also have a
loop. The confirmation writers were told to use only the commit before the change
and its ancestors. The open PRs and passed checks were assumptions given to the
result writers.

## Requests given to the confirmation writers

- confirm-1: 「修改既有部分時，agent 不一定會去看當時的決定；真的查到時又直接照抄，不管前提是否已經改變，甚至為了配合舊決定而繞路或加特例。我要 agent 先查相關檔案的舊決定，確認當時的理由現在是否還成立：成立就沿用並寫出確認了什麼；不成立就以目前需求為準，直接換掉舊做法，不要新舊並存。只影響內部做法的可以直接換、事後告訴我；會改變我要的結果、看得到的行為或已確認需求的，先問我；削弱防護、花錢、對外傳資料、不可復原或放寬授權，一定先問。不能只因偏好不同就推翻；找不到理由要說明原因不明。不要新增檢查程式或必填欄位。」
- confirm-2: 「loom-memory 改用 AGENTS.md 當共用的記憶索引，但有些 repo 已經有 CLAUDE.md 卻沒寫 @AGENTS.md，Claude Code 就讀不到索引。我要盤點腳本和它的 --hook 提醒一併檢查根目錄這兩個檔案的狀態：正常、CLAUDE.md 沒引入、沒有 AGENTS.md。沒引入時要提醒我，我確認後才補上；腳本本身保持唯讀。註解或程式碼區塊裡的 @AGENTS.md 範例不能算。只改 loom-workflow。」
- confirm-3: 「就算工作裡有很多彼此獨立的項目，agent 預設還是只派一個 subagent 依序做，我一直要催它多開。我要 loom-code 在 Build 實作、驗收測試、收尾審查這三個階段，開工前先判斷哪些工作彼此獨立，獨立的就在同一回合平行派出；會改到同一批檔案、共用符號或有先後依賴的才依序做。審查和驗收的獨立性規則不能變弱，驗收最後仍合成一份報告。只改 loom-code。」

## What each round found

1. Rules at `db84a9e67`, six messages. Gaps: one-way doors and carried details
   landed after the authorisation sentence; earlier decisions were looked up after
   the file list they can change; no source for unfixed review findings; nothing
   said what to write without an acceptance report or a recorded reason, or that
   the message ends with a question. Fixed in `7b404a6b1`.
2. Rules at `7b404a6b1`, six messages. Gaps: result-1 and result-2 did not mark the
   root `README.md` although each intent limits the change to one plugin, because
   Constraints were not compared; the write-plan text had no rule for marking what
   the agent added. Fixed by `e6e95f8ad`.
3. Rules at `e6e95f8ad`; confirm-3, result-1 and result-2 rewritten by new agents.
   Both result messages mark the `README.md`; confirm-3 marks what the agent added.
   One late rule (the pointer to the visualization skill) and one unclear one
   (marking behaviour the confirmation never mentioned) were fixed afterwards.
4. Rules at `8b94d9542`, the final skill texts; result-1 and result-3 rewritten by new
   agents, because the last rule asks for a mark they lacked: delivered behaviour the
   confirmation left out. Both now mark it.

The other four messages were written before the last fix. It changed only where one
drawing rule stands and added that mark; result-2 already marked such behaviour.

By script, the file tables of the three result messages name every path git reports
(16, 17 and 36), none missing. A path counts when its row names it in full or as a
folder plus a relative path.

## The messages

### confirm-1

~~~~markdown
你現在請 agent 修改既有部分時，它不一定會查當時為什麼這樣做；查到了又常直接照抄，前提變了也不管，甚至為了配合舊決定而繞路或加特例。結果是新需求被過時的理由牽著走，成品裡留下多餘的做法。這次要讓 agent 先查舊決定、確認理由現在是否還成立，再決定沿用或直接換掉。這是你提出的做法；它的前提是當時的理由大多有留在 commit 或文件裡、查得到。

## 修改前後

沒有標記的部分維持不變。「現在」的內容來自 repo 目前的規則文字。

| 步驟 | 現在 | 之後 |
|---|---|---|
| 動手前查舊決定 | 規劃時，只有 agent 自己做技術選擇才要求查；實作規則只要求先讀程式，沒提舊決定 | **變更**（原本：不一定會查）：修改既有部分前，先查相關檔案的舊決定 |
| 查到舊決定 | 查詢說明寫著「引用它，不要重新推導」 | **變更**（原本：直接引用）：先確認當時的理由現在是否還成立 |
| 理由還成立 | 沿用 | 沿用，**新增**：寫出確認了什麼 |
| 理由不成立 | 沒有規定怎麼處理；只說要違反舊決定時得明白告訴你 | **新增**：以目前需求為準，直接換掉，新舊不並存 |
| 只是偏好不同 | 沒有規定 | **新增**：不能當作推翻的理由 |
| 找不到紀錄或理由 | 說「沒有找到紀錄」，然後繼續 | **變更**（原本：只說沒找到紀錄）：查到決定但找不到理由時，也要說明原因不明 |
| 換掉前要不要問你 | 會改變你要的結果、花錢、刪改或外傳你的資料時先問；沒有列出削弱防護和放寬授權 | **變更**（原本：清單較短）：依下面圖 2 判斷 |

## 之後怎麼運作

標「agent 補充，請確認」的分支是你沒有提到、我補上的。

**圖 1：舊決定還能不能用**

```text
要修改既有部分
  │
  ▼
查相關檔案的舊決定，找得到當時的理由嗎？
  │
  ├─ 找不到 ─→ 說明原因不明
  │             │
  │             ▼
  │           目前需求需要改掉這個做法嗎？（agent 補充，請確認）
  │             ├─ 不需要 ─→ 保留現在的做法，結束
  │             └─ 需要 ───→ 準備換掉，接圖 2
  │
  └─ 找得到 ─→ 理由現在還成立嗎？（只是偏好不同，不算不成立）
                │
                ├─ 不成立 ─→ 以目前需求為準，準備換掉，接圖 2
                │
                └─ 成立 ───→ 沿用會妨礙你這次要的結果嗎？
                              │  （agent 補充，請確認）
                              ├─ 不會 ─→ 沿用，寫出確認了什麼，結束
                              └─ 會 ───→ 先問你，接圖 3
```

**圖 2：換掉前要不要先問你**

```text
準備換掉舊做法
  │
  ▼
會削弱防護、花錢、對外傳資料、不可復原或放寬授權嗎？
  │
  ├─ 會 ───→ 一定先問你，接圖 3
  │
  └─ 不會 ─→ 會改變你要的結果、看得到的行為或已確認的需求嗎？
              │
              ├─ 會 ───→ 先問你，接圖 3
              │
              └─ 不會（只影響內部做法）
                   │
                   ▼
                 直接換掉並移除舊做法，不留新舊並存
                   │
                   ▼
                 事後告訴你換了什麼、為什麼
```

**圖 3：問你之後**

```text
你同意換掉嗎？
  ├─ 同意 ───→ 換掉並移除舊做法，不留新舊並存
  └─ 不同意 ─→ 保留舊做法（agent 補充，請確認）
```

「確認了什麼」和「原因不明」會寫在原本就會寫的計畫、commit 或回報裡，不加欄位（agent 補充，請確認）。這次只改規則文字，沒有程式會擋下沒照做的情況。

## 預計檔案

這是依 repo 目前狀態的估計。

| 動作 | 檔案 | 用途 | 這次改什麼 |
|---|---|---|---|
| 修改 | `loom-code/skills/engineering-quality/references/engineering-baseline.md` | 實作前必讀、審查時對照的共同規則 | 在「動手前」加入上面的完整判斷 |
| 修改 | `loom-code/skills/write-plan/SKILL.md` | 規劃步驟的說明 | 「自己做的技術選擇」那段改為依同一套判斷處理舊決定 |
| 修改 | `loom-workflow/skills/git-memory/protocols/recall.md` | 查詢過去決定的說明 | 把「引用它，不要重新推導」改成先確認理由是否成立，並補上原因不明的說法 |
| 修改 | `loom-code/CHANGELOG.md`、`loom-workflow/CHANGELOG.md` | 版本更新紀錄 | 各加一段這次的變更 |
| 修改（只改版號） | 根目錄 `README.md`；`loom-code/` 與 `loom-workflow/` 各自的 `.claude-plugin/plugin.json`、`.codex-plugin/plugin.json`、`plugin.json`、`package.json`、`README.md`、`README.ja.md`、`README.zh-TW.md`；`loom-code/tests/test_write_plan_station_text.py`、`loom-workflow/tests/scripts/test_release_metadata.py` | 讓已安裝的副本收得到更新 | 兩個 plugin 升版號；其中部分檔案由同步程式產生 |
| 新增 | `docs/loom/intent/2026-12-26-recheck-old-decisions.md`；`docs/loom/2026-12-26-recheck-old-decisions/` 下的 `plan.md`、`attestation.json` | 這次變更自己的紀錄 | 需求、計畫與審查結果；需要獨立驗收時再多一份 `acceptance-test-report.md` |

沒有預計刪除的檔案。寫規格的步驟（`loom-design`）是否也要加一句指向同一套判斷，要到規劃時才能確定；若要加，會多出該 plugin 的說明檔與版號檔案。

## 完成條件

1. 修改既有部分前，agent 會先查相關檔案的舊決定。
2. 理由仍成立時，agent 沿用並寫出確認了什麼；只有偏好不同時不會推翻。
3. 理由不成立時，agent 以目前需求為準換掉舊做法，成品裡沒有新舊並存，也沒有為配合舊決定而加的特例。
4. 只影響內部做法時，agent 直接換並事後告訴你；會改變你要的結果、看得到的行為或已確認需求時，先問你。
5. 會削弱防護、花錢、對外傳資料、不可復原或放寬授權時，agent 一定先問你。
6. 找不到理由時，agent 說明原因不明，不自己編一個。
7. 沒有新增檢查程式或必填欄位。

## 規則會不會變太多

值得做，但規則文字會變多：大約多一段判斷，同時取代一句造成照抄的舊說明。更小的做法是只改查詢說明裡那一句；代價是 agent 沒去查的時候，這句完全不起作用，你說的第一個問題還在。我建議照上面的範圍做。

## 回答「對」之後

回答「對」就會開始進行，並同意我在最後審查與開 PR 前的檢查都通過後，把分支推上去（不強制覆寫），開一個等待合併的正式 PR。合併是另一個決定，到時再由你決定。如果不想自動開 PR，在開 PR 之前隨時告訴我即可。

以上是你要的嗎？包括標示「agent 補充，請確認」的幾處。
~~~~

### confirm-2

~~~~markdown
## 目的

`loom-memory` 已經改用 `AGENTS.md` 當共用的記憶索引，但有些 repo 的 `CLAUDE.md` 沒寫 `@AGENTS.md`，在那裡用 Claude Code 的人就讀不到索引，而且目前沒有任何提示。記憶寫了卻沒被讀到，同樣的問題會再踩一次。這次讓盤點腳本和它的 `--hook` 提醒一併檢查根目錄這兩個檔案，沒引入時提醒你，你確認後才補上。

這是你提出的做法；它的前提是：Claude Code 只要在根目錄 `CLAUDE.md` 讀到 `@AGENTS.md`，就會載入索引。

## 修改前後

沒有標記的列維持不變。標「我補的，請確認」的內容不是你說的，是我加的。

| 情境 | 現在 | 之後 |
|---|---|---|
| 手動執行盤點腳本 | 列出本機記憶筆記，以及哪些待盤點、哪些重複 | **變更**（原本只列筆記）：另外列出兩個檔案的狀態 |
| 開新 session，有待盤點筆記 | 提醒盤點 | 提醒盤點 |
| 開新 session，沒有待盤點筆記，但 `CLAUDE.md` 沒引入 | 不提醒 | **變更**（原本不提醒）：提醒沒引入 |
| 兩種情況同時發生 | 只提醒盤點 | **變更**（原本只提盤點）：合併成一則提醒（我補的，請確認） |
| 提醒頻率 | 同一個 repo 24 小時內最多一次 | 同一個 repo 24 小時內最多一次；兩種提醒共用這個間隔（我補的，請確認） |
| 補上 `@AGENTS.md` | 沒有這個步驟 | **新增**：你確認後，由 agent 補上 |
| 腳本會不會改 repo 或筆記 | 不會，只在 repo 外記錄提醒時間與盤點進度 | 不會，只在 repo 外記錄提醒時間與盤點進度 |

## 運作方式

**圖一：判斷狀態**（手動執行和 `--hook` 共用）

```text
看根目錄的兩個檔案
  │
  ▼
有 AGENTS.md？ ──否──▶ 狀態：沒有 AGENTS.md
  │是
  ▼
有 CLAUDE.md？ ──否──▶ 狀態：CLAUDE.md 沒引入
  │是                   （歸在這一類是我補的，請確認）
  ▼
略過註解與程式碼區塊
（行內程式碼也略過：我補的，請確認）
  │
  ▼
剩下的內容有 @AGENTS.md？ ──否──▶ 狀態：CLAUDE.md 沒引入
  │是
  ▼
狀態：正常
```

**圖二：什麼時候告訴你**

```text
怎麼啟動？ ──手動執行──▶ 每次都列出筆記與狀態，不受 24 小時限制
  │開新 session（--hook）
  ▼
讀取與檢查成功？ ──否──▶ 不提醒，也不影響 session（同現況）
  │是
  ▼
有待盤點筆記，或狀態是「CLAUDE.md 沒引入」？
  │是            └─否──▶ 不提醒
  │                      （沒有 AGENTS.md 時只在手動盤點列出，
  │                        不主動提醒：我補的，請確認）
  ▼
距離上次提醒滿 24 小時？ ──否──▶ 不提醒
  │是
  ▼
記下提醒時間，發出一則提醒，只寫有發生的項目
  ├─ 有待盤點筆記 ──▶ 照現在的方式，提出三分類清單讓你選
  └─ CLAUDE.md 沒引入 ──▶ 接圖三
```

**圖三：補上引入**

```text
agent 說明缺少引入，問你要不要補
  │
  ▼
你確認？ ──否──▶ 不改任何檔案
  │是              若仍沒引入，滿 24 小時後開新 session 會再提醒
  ▼
有 CLAUDE.md？ ──否──▶ 建立 CLAUDE.md，只寫一行 @AGENTS.md ───┐
  │是                   （我補的，請確認）                    │
  ▼                                                           │
加入一行 @AGENTS.md，其他內容不動                             │
  │                                                           │
  ▼                                                           │
再跑一次盤點，回報目前狀態（我補的，請確認）◀─────────────────┘
```

已知限制：只看 `CLAUDE.md` 有沒有直接引入；而且沿用現況，把開 session 的資料夾當成根目錄。

## 預計變更的檔案

這是依 repo 目前狀態做的估計。

| 動作 | 檔案 | 用途 | 這次改什麼 |
|---|---|---|---|
| 修改 | `loom-workflow/skills/loom-memory/scripts/triage_host_memory.py` | 盤點腳本，也是 `--hook` 提醒 | 加入狀態判斷、盤點輸出與提醒條件 |
| 修改 | `loom-workflow/skills/loom-memory/SKILL.md` | agent 執行 `loom-memory` 的指引 | 說明三種狀態，以及你確認後才補上 |
| 修改 | `loom-workflow/tests/loom-memory/test_triage_host_memory.py` | 盤點腳本的測試 | 測三種狀態、註解與程式碼區塊、提醒時機、唯讀 |
| 修改 | `loom-workflow/tests/loom-memory/test_skill_contract.py` | 指引的測試 | 檢查「確認後才補上」有寫進指引 |
| 修改 | `loom-workflow/CHANGELOG.md` | 版本紀錄 | 新增這一版的說明 |
| 修改（只改版號） | `loom-workflow/.claude-plugin/plugin.json`、`loom-workflow/README.md`、`loom-workflow/README.ja.md`、`loom-workflow/README.zh-TW.md`、`loom-workflow/tests/scripts/test_release_metadata.py`、根目錄 `README.md` | 版號來源、說明與版號測試 | 更新 `loom-workflow` 版號 |
| 修改（腳本產生） | `loom-workflow/.codex-plugin/plugin.json`、`loom-workflow/plugin.json`、`loom-workflow/package.json` | 其他工具用的 plugin 資訊 | 由同步腳本帶入新版號 |
| 新增 | `docs/loom/intent/2026-12-26-loom-memory-check-agents-import.md`，以及 `docs/loom/2026-12-26-loom-memory-check-agents-import/` 下的 `spec.md`、`plan.md`、`attestation.json` | 這次變更自己的紀錄 | 需求、行為規格、計畫與審查結果 |

- 沒有要刪除的檔案。
- 還不能確定：是否需要另外的驗收測試報告與證據檔，要到審查階段才知道。
- 功能只改 `loom-workflow`。例外是根目錄 `README.md` 的版號和 `docs/loom/` 的紀錄，這是本 repo 的發版與流程規定（我補的，請確認）。

## 完成條件

1. 手動盤點會列出「正常」「`CLAUDE.md` 沒引入」「沒有 `AGENTS.md`」其中一種，且與根目錄實際情況相符。
2. `@AGENTS.md` 只出現在註解或程式碼區塊時，判為沒引入。
3. 沒引入時，即使沒有待盤點筆記，開新 session 也會提醒；24 小時內不重複。
4. 狀態正常且沒有待盤點筆記時，不提醒。
5. 腳本在任何狀態下都不改 repo 檔案或本機記憶筆記；指引要求你確認後才補上 `@AGENTS.md`。
6. 原有的筆記盤點功能不變，`loom-workflow` 的新舊測試全部通過。

## 其他事項

**會動到你既有檔案的地方：** 補上引入會修改該 repo 的 `CLAUDE.md`。每次都先問你，只加一行，其他內容不動；之後 Claude Code 在那個 repo 會多載入整份 `AGENTS.md`。不想要時刪掉那一行即可。

**你已經說定的行為：**

| 項目 | 你的原話 |
|---|---|
| 檢查範圍與狀態 | 「一併檢查根目錄這兩個檔案的狀態：正常、CLAUDE.md 沒引入、沒有 AGENTS.md」 |
| 提醒與補上 | 「沒引入時要提醒我，我確認後才補上」 |
| 腳本權限 | 「腳本本身保持唯讀」 |
| 不算引入的情況 | 「註解或程式碼區塊裡的 @AGENTS.md 範例不能算」 |

**複雜度檢查：** 可以做，代價是多一個狀態判斷和一個提醒條件，不必新增腳本或 hook。更小的做法是只在本來就要提醒盤點時順便提到沒引入，可以少一個提醒條件；但沒有待盤點筆記的 repo 就不會提醒你，所以我建議照你的做法。

## 你回答「對」代表什麼

我會開始實作。審查完成、開 PR 前的檢查也通過後，我會自動推送分支（不強制覆寫），並開一個等待合併的正式 PR。合併不包含在內，到時會另外請你決定。如果不要自動開 PR，在 PR 開出之前告訴我就可以。

以上內容，包括標「我補的」的部分，是否符合你的意思，可以開始嗎？
~~~~

### confirm-3

~~~~markdown
我把你的需求整理如下，請確認。

## 目的

loom-code 會把實作、驗收測試和收尾審查交給 subagent 做。現在就算工作裡有很多彼此獨立的項目，agent 預設還是只派一個 subagent 依序做，你得一直催它多開。

這次修改後，agent 在這三個階段開工前，會自己先判斷哪些工作彼此獨立，並在同一回合平行派出獨立的工作。你不用再催。

## 修改前後

| 階段 | 修改前 | 預期修改後 |
|---|---|---|
| Build 實作 | 規則寫明同時派多個 subagent「可做可不做」 | 獨立的工作預設在同一回合平行派出 |
| 驗收測試 | 一個測試者依序試完所有驗收條件，寫一份報告 | 獨立的驗收條件分給多個測試者同時試，最後仍合成一份報告 |
| 收尾審查 | 規則要求每位審查者各自獨立，但沒有要求同時派出 | 同一輪的審查者在同一回合一起派出 |

## 運作方式

三個階段都照這個流程判斷：

```
┌──────────────────────────────────────────────────┐
│ 列出這個階段要做的工作                           │
└─────────────────────────┬────────────────────────┘
                          │
                          ▼
┌─────────────────────────┴────────────────────────┐
│ 會改到同一批檔案、共用符號，或有先後依賴嗎？     │◄──────┐
└─────────┬─────────────────────────────┬──────────┘       │
          │ 否                          │ 是               │
          ▼                             ▼                  │
┌─────────┴────────────┐    ┌───────────┴──────────┐       │
│ 獨立：同一回合一起派 │    │ 依序：輪到它時才派   │       │
└─────────┬────────────┘    └───────────┬──────────┘       │
          ▼                             ▼                  │
┌─────────┴─────────────────────────────┴──────────┐       │
│ 等這一回合派出的工作都完成                       │       │
└─────────────────────────┬────────────────────────┘       │
                          │                                │
                          ▼                                │
┌─────────────────────────┴────────────────────────┐       │
│ 還有工作沒派出嗎？                               ├─ 是 ──┘
└─────────────────────────┬────────────────────────┘
                          │ 否
                          ▼
┌─────────────────────────┴────────────────────────┐
│ 這個階段完成                                     │
└──────────────────────────────────────────────────┘
```

平行只發生在同一個階段內。需要驗收測試時，審查者仍然等驗收報告完成後才開始，和現在一樣（agent 補充，請確認）。以前試過讓驗收和審查同時開始，每輪約省一分鐘，費用卻多約 30%，所以沒有採用。

## 預計異動的檔案

這是依 repo 目前狀態做的估計。之後檔案若有出入，只要你得到的結果不變，就不會再請你確認一次。

| 異動 | 檔案 | 用途 | 這次改什麼 |
|---|---|---|---|
| 新增 | `docs/loom/` 下這次變更的需求、計畫、驗收報告與證據、審查紀錄 | 保存這次變更的過程 | 隨流程產生 |
| 修改 | `loom-code/skills/build/SKILL.md` | Build 的入口 | 加入開工前先判斷獨立性 |
| 修改 | `loom-code/skills/build/references/implementation.md` | 實作時怎麼派 subagent | 把「可做可不做」改成獨立的預設平行，並寫明何時依序 |
| 修改 | `loom-code/skills/closing-review/SKILL.md` | 驗收與審查的入口 | 加入開工前先判斷獨立性 |
| 修改 | `loom-code/skills/closing-review/references/acceptance.md` | 驗收測試怎麼派 | 獨立的驗收條件分開派，結果合成一份報告 |
| 修改 | `loom-code/skills/closing-review/references/reviewer-dispatch.md` | 審查者怎麼派 | 同一輪的審查者同一回合派出 |
| 修改 | `loom-code/agents/acceptance-tester.md` | 測試者的工作說明 | 從試完全部條件，改成也能只試分到的條件 |
| 修改 | `loom-code/skills/write-plan/SKILL.md` | 寫計畫時標示工作的先後 | 「可以同時做」改成和 Build 的新預設一致 |
| 修改 | `loom-code/contract/manifest.yaml` | 各項機制的摘要 | 更新平行派出與驗收測試的摘要 |
| 修改 | `loom-code/tests/test_simplified_station_text.py`、`loom-code/tests/test_acceptance_test_report_shape.py` | 檢查上述規則的測試 | 改成檢查新的規則 |
| 修改 | 版本相關：`loom-code/` 的 `CHANGELOG.md`、`README.md`、`README.ja.md`、`README.zh-TW.md`、`.claude-plugin/plugin.json`、`tests/test_write_plan_station_text.py`，以及根目錄 `README.md` | 記錄與檢查版本 | 更新版號；根目錄 `README.md` 另外修正 Build「一次做一項」的描述 |
| 修改 | 由腳本產生：`loom-code/` 的 `.codex-plugin/plugin.json`、`plugin.json`、`package.json` | 其他工具讀取的版本資料 | 同步版號 |

- 預計不刪除任何檔案。
- 目前還不能確定的有兩點：平行實作時要不要改 `loom-code/agents/implementer.md`，以避免彼此的 commit 混在一起；以及各工具的對照說明要不要跟著改。

## 範圍與驗收

**完成後要能看到：**

1. 三個階段開工前，agent 都會先判斷哪些工作彼此獨立。
2. 獨立的工作會在同一回合平行派出，不用你催。
3. 會改到同一批檔案、共用符號或有先後依賴的工作，仍然依序做。
4. 驗收測試分給多個測試者時，最後仍是一份報告，並涵蓋每一條驗收條件（後半句是 agent 補充，請確認）。
5. 審查和驗收的獨立性規則沒有變弱：做的人不審查也不驗收自己的成果，審查者彼此獨立，審查人數的算法也不變。

**範圍：** 只改 loom-code 的行為，不改 loom-design 和 loom-workflow。loom-code 資料夾外只會動到上表的變更紀錄和根目錄 `README.md`（agent 補充，請確認）。

## 對你的影響

目前沒有發現難以回復的選擇，也不會動到你既有的資料。之後想改回來，再發一版還原規則即可。

多個測試者會各自準備乾淨的測試環境，所以驗收測試的用量可能增加。增加多少還沒有量過。

## 你要確認的事

回答「對」，代表你同意以上內容，也授權我在收尾審查和開 PR 前的檢查都通過後，自動推送分支（不會強制推送），並開一個可供合併的 PR。合併是另外的決定，這次回答不包含合併。如果不想自動開 PR，在 PR 開啟前告訴我就好。

以上內容對嗎？
~~~~

### result-1

~~~~markdown
## 結論

「盤點時檢查 `CLAUDE.md` 有沒有引入 `@AGENTS.md`」已經做完，檢查全部通過，PR 開著等你驗收，尚未合併：https://github.com/kouko/loom-plugins/pull/274

有幾處和你確認的內容不同，下面都標了 ⚠️。最值得先看的是：**缺少 `AGENTS.md` 時只會回報狀態，不會主動提醒**。

## 目的

`loom-memory` 把記憶索引放在 `AGENTS.md`，但有些 repo 的 `CLAUDE.md` 沒有寫 `@AGENTS.md`，Claude Code 啟動時就讀不到這份索引，而且沒有任何提示。這次讓盤點腳本和開啟 session 時的自動檢查找出這個落差並提醒，你確認後才補上那一行。

## 前後對照

| 情境 | 之前 | 之後 | 和確認內容的差異 |
|---|---|---|---|
| 手動盤點的 JSON | 沒有入口檔狀態 | 多一個 `entry_file_status` 欄位，值為下列三種之一 | 無 |
| 有 `AGENTS.md`，且沒有 `CLAUDE.md` 或已引入 | 不檢查 | `ok`，不提醒 | 無 |
| 有 `AGENTS.md`，但 `CLAUDE.md` 沒引入 | 不檢查 | `claude_md_missing_import`；開 session 時提醒，沒有待整理的筆記也會提醒 | ⚠️ 見下一列的 24 小時限制 |
| 24 小時內再開 session | 筆記提醒不重複 | 引入提醒和筆記提醒共用同一個 24 小時間隔，期間兩種都不出現 | ⚠️ 確認內容沒提到。PR 說明記了這個做法，沒有記錄原因 |
| 沒有 `AGENTS.md` | 不檢查 | 只在 JSON 回報 `missing_agents_md`；自動檢查不提醒，skill 指引也沒說要提醒 | ⚠️ 預期結果寫「回報與提醒」，實際只有回報。沒有記錄原因 |
| 從子目錄執行或開 session | 以當時的目錄為準 | 仍以當時的目錄為準，不會往上找 repo 根目錄，所以可能誤報 `missing_agents_md`，也不提醒 | ⚠️ 確認內容寫的是檢查 repo 根目錄。沒有記錄原因 |
| `CLAUDE.md` 存在但讀取失敗 | 不檢查 | 當成 `claude_md_missing_import` | ⚠️ 確認內容沒提到。沒有記錄原因 |
| `CLAUDE.md` 開頭有 UTF-8 BOM（隱藏的編碼標記） | 不檢查 | 忽略 BOM，照常判斷 | ⚠️ 確認內容沒提到。原因：對抗測試發現 BOM 會造成誤判 |
| 只缺引入、沒有待整理的筆記時，自動檢查寫入的資料 | 不寫入 | 把提醒時間寫進 repo 外的狀態檔（預設 `~/.cache/loom-memory/triage-state.json`），不動 `CLAUDE.md` 和 `AGENTS.md` | ⚠️ 確認內容寫「嚴格唯讀」。這是沿用筆記提醒的 24 小時機制，沒有另外記錄原因 |
| 補上 `@AGENTS.md` | 沒有指引 | skill 指引要求先警告，你明確確認後才補 | 無 |

## 運作方式

**圖 1：判斷入口檔狀態**（手動盤點和自動檢查共用）

```text
在執行時的目錄找 AGENTS.md
  │
  ├─ 沒有 ──────────────→ missing_agents_md
  │
  └─ 有 → 找 CLAUDE.md
       │
       ├─ 沒有 ─────────→ ok
       ├─ 有，讀取失敗 ─→ claude_md_missing_import
       └─ 有，讀取成功 ─→ 去掉 BOM，進入圖 2
```

**圖 2：逐行找有效的 `@AGENTS.md`**

```text
┌→ 還有下一行嗎？
│    ├─ 沒有 → claude_md_missing_import（結束）
│    └─ 有 → 目前在程式碼區塊內？
│         ├─ 是 → 這行是結尾標記？
│         │    ├─ 是 → 離開區塊 ─────→ 回到開頭
│         │    └─ 否 → 略過這行 ─────→ 回到開頭
│         └─ 否 → 不在註解內，且這行開啟程式碼區塊？
│              ├─ 是 → 進入區塊 ─────→ 回到開頭
│              └─ 否 → 去掉 HTML 註解（可跨行；沒關閉就一直算註解）
│                   └─ 剩下的整行只有 @AGENTS.md？（行首最多 3 個空格）
│                        ├─ 是 → ok（結束）
│                        └─ 否 ─────→ 回到開頭
└─────── 回到開頭
```

**圖 3：開 session 時的自動檢查**（任何一步出錯都安靜結束，不擋 session）

```text
收到 session 資料
  │
  ├─ 空白、格式不對或沒有目錄 ─→ 安靜結束
  │
  └─ 有效 → 盤點筆記，並用圖 1 判斷入口檔
       │
       ├─ 沒有待整理的筆記，也不是缺引入 ─→ 安靜結束
       │   （missing_agents_md 本身不會觸發提醒）
       │
       └─ 至少符合一項 → 24 小時內提醒過？
            │
            ├─ 是 ─→ 安靜結束
            │
            └─ 否 → 記下提醒時間，再看符合哪一項
                 ├─ 只有待整理的筆記 ─→ 只提醒筆記
                 ├─ 只有缺引入 ───────→ 只提醒 CLAUDE.md
                 └─ 兩項都有 ─────────→ 兩個提醒一起出現
```

**看到 `claude_md_missing_import` 之後**

| 你的回覆 | 結果 |
|---|---|
| 明確同意 | agent 補上 `@AGENTS.md` |
| 不同意或還沒回覆 | `CLAUDE.md` 維持原樣 |

## 實際檔案

確認的內容裡沒有預期檔案清單，所以這裡只標出違反限制或進入排除範圍的變更。沒有檔案進入排除範圍。

| 動作 | 檔案 | 用途 | 實際改了什麼 |
|---|---|---|---|
| 修改 | `loom-workflow/skills/loom-memory/scripts/triage_host_memory.py` | 盤點腳本，也是自動檢查的程式 | 新增入口檔判斷、JSON 欄位和缺引入的提醒 |
| 修改 | `loom-workflow/skills/loom-memory/SKILL.md` | skill 指引 | 加一句：缺引入時先警告，確認後才補 `@AGENTS.md` |
| 修改 | `loom-workflow/tests/loom-memory/test_triage_host_memory.py` | 盤點腳本的測試 | 新增 8 個測試：三種狀態、程式碼區塊與註解、提醒與不提醒、不改檔，以及 3 個邊界案例 |
| 修改 | `loom-workflow/CHANGELOG.md` | 版本紀錄 | 新增 5.45.1 的說明 |
| 修改 | `README.md`（repo 根目錄） | repo 總覽 | 兩處版號 5.45.0 → 5.45.1。⚠️ 超出「僅修改 `loom-workflow` plugin」的限制；原因：repo 的發版規則要求同步這裡的版號 |
| 修改 | 只改版號：`loom-workflow/.claude-plugin/plugin.json`、`loom-workflow/README.md`、`loom-workflow/README.ja.md`、`loom-workflow/README.zh-TW.md`、`loom-workflow/tests/scripts/test_release_metadata.py`；由腳本產生：`loom-workflow/.codex-plugin/plugin.json`、`loom-workflow/package.json`、`loom-workflow/plugin.json` | 發佈資訊與版號測試 | 5.45.0 → 5.45.1 |
| 新增 | `docs/loom/intent/2026-12-25-loom-memory-entry-file-check.md`、`docs/loom/2026-12-25-loom-memory-entry-file-check/plan.md`、`docs/loom/2026-12-25-loom-memory-entry-file-check/attestation.json` | 這次變更的需求、計畫與審查紀錄 | 新建。⚠️ 位置也在 `loom-workflow` 之外；它們是 loom 流程自己的紀錄，沒有另外記錄原因 |

沒有刪除任何檔案。

## 完成條件

這次沒有獨立驗收測試，也沒有驗收報告。以下結果是依程式碼差異、自動化測試和審查紀錄判斷的。

| 條件 | 結果 | 依據 |
|---|---|---|
| 1. JSON 能分辨三種狀態 | ⚠️ 部分達成：在 repo 根目錄執行時正確，從子目錄執行可能誤報 | 三種狀態都有測試並通過；子目錄的情況是從程式碼看出，沒有測試 |
| 2. 缺引入時，自動檢查會提醒 | ⚠️ 部分達成：會提醒，但 24 小時內不重複，從子目錄開 session 也可能漏掉 | 提醒與 24 小時間隔有測試並通過；子目錄的情況同上 |
| 3. 不自動改檔，確認後才補 | 達成：不會修改 `CLAUDE.md` 或建立 `AGENTS.md`；只在 repo 外記錄提醒時間 | 不改檔有測試並通過；「確認後才補」是 `SKILL.md` 的文字指引，沒有實際演練 |
| 4. 測試通過並同步 patch 版號 | 達成 | 完整測試套件通過，版號都是 5.45.1 |

## 合併前要知道

- **可能誤報缺引入：** 只認得獨立一行的 `@AGENTS.md`。寫在句子裡（例如 `See @AGENTS.md`）或寫成 `@./AGENTS.md` 都會被當成沒引入；`CLAUDE.md` 若是指向 `AGENTS.md` 的連結檔，也會誤報。
- **對既有資料的影響：** 不會改動現有的記憶筆記、`CLAUDE.md` 或 `AGENTS.md`。更新後，缺引入的 repo 即使沒有待整理的筆記，也會開始收到提醒。
- **審查留下一個未修的小問題：** `SKILL.md` 只寫「補上 `@AGENTS.md`」，沒有寫明要補到 `CLAUDE.md`。審查者認為不影響合併。
- **指引有一處沒跟上：** `SKILL.md` 仍寫著「有未整理的筆記時」才會自動觸發，沒提到缺引入也會觸發。

## 回答「接受」代表什麼

我會合併 PR #274，並清掉這次變更的分支和 worktree。

你接受這個結果，包含上面標 ⚠️ 的差異，並同意合併嗎？
~~~~

### result-2

~~~~markdown
**「互不衝突的工作預設平行分派」已完成，所有檢查都通過，尚未合併，等你驗收。**
PR：https://github.com/kouko/loom-plugins/pull/276

## 目的

agent 遇到多項彼此獨立的工作時，仍習慣只派一個 subagent 依序做完；在 `ekotoba` 的長 session 裡，你催了 8 次才換來臨時拆分。原因是 loom-code 的指引本來就寫成「平行可有可無」或「派一個」。這次把實作、驗收測試、收尾審查三處指引改成：先找出互相獨立的工作，預設在同一回合一起派出；會互相影響的仍依序做。

## 修改前後

| 情境 | 修改前 | 修改後 | 與你確認的內容相比 |
|---|---|---|---|
| 實作：同一批有多個任務 | 平行派工可有可無 | 派工前先找出檔案不重疊、或只做唯讀查證的獨立任務，預設同回合平行派出；檔案重疊、共用符號或有先後依賴的依序做 | 相符 |
| 實作：多個 subagent 共用一個工作目錄 | 沒有規定 | 不可同時 commit；各用獨立工作目錄，或由主 agent 安排逐一 commit | **多出的規則**：對抗檢查後的修正，用來避免平行工作互相干擾 |
| 驗收測試：多條驗收條件互相獨立 | 派一位測試者，由它寫報告 | 預設同回合分給多位沒參與實作的測試者，最後彙整成一份報告和一份證據檔 | 相符 |
| 驗收測試：誰能寫正式檔案 | 沒有平行時的規定 | 各測試者只回傳結果或寫各自的暫存檔，只有一位彙整者能寫正式檔案；由主 agent 彙整時必須原樣抄錄，不可改判定 | **多出的規則**：對抗檢查發現平行測試者會互相覆寫檔案 |
| 收尾審查：派出審查者 | 沒寫要同時派 | 派審查者前的檢查通過後，同回合派出規定人數的所有審查者；執行環境不支援並行時除外 | 相符 |

## 運作方式

**圖一：實作派工**

```text
準備派出一批任務
        │
        ▼
和其他任務檔案重疊、共用符號，或有先後依賴？
        │
        ├─ 是 ─→ 依序執行
        │
        └─ 否（檔案獨立，或只做唯讀查證）
                │
                ▼
          同一回合平行派出
                │
                ▼
          多個實作者共用同一個工作目錄？
                │
                ├─ 是 ─→ 不可同時 commit，
                │        由主 agent 安排逐一 commit
                │
                └─ 否 ─→ 各自在獨立工作目錄 commit
```

**圖二：驗收測試**

```text
需要驗收測試？
（有條件無法機械判定，或要求一路做到合併）
        │
        ├─ 否 ─→ 不做驗收測試，也不產生報告
        │
        └─ 是
            │
            ▼
      有多條互相獨立的驗收條件？
            │
            ├─ 否 ─→ 派一位測試者，由它寫正式報告與證據檔
            │
            └─ 是 ─→ 同一回合派出多位測試者，
                     各自回傳結果或寫自己的暫存檔
                          │
                          ▼
                     由誰彙整？
                          │
                          ├─ 另一位沒參與實作的測試者
                          │     ─→ 寫入正式報告與證據檔
                          │
                          └─ 主 agent
                                ─→ 原樣抄錄，不改判定，
                                   寫入正式報告與證據檔
```

**圖三：收尾審查**

```text
查詢需要幾位審查者
        │
        ▼
查詢成功？
        │
        ├─ 否 ─→ 不派審查者，回報問題後停止
        │
        └─ 是
            │
            ▼
      派審查者前的檢查通過？ ◀──────────────┐
            │                               │
            ├─ 否 ─→ 修正輸入 ──────────────┘
            │        （若是已提交的內容有錯，退回實作）
            │
            └─ 是
                │
                ▼
          執行環境支援並行？
                │
                ├─ 是 ─→ 同一回合派出所有審查者
                │
                └─ 否 ─→ 不要求同時派，人數不變
```

## 實際檔案

你確認的需求沒有列出預期檔案清單，所以這裡只標出違反限制或超出範圍的檔案。

| 動作 | 檔案 | 用途 | 實際變更 |
|---|---|---|---|
| 修改 | `loom-code/skills/build/references/implementation.md` | 實作派工指引 | 平行派工從可有可無改為預設，寫明依序執行的例外與 commit 限制 |
| 修改 | `loom-code/skills/closing-review/references/acceptance.md` | 驗收測試指引 | 預設把獨立條件分給多位測試者，並限定單一彙整者寫正式檔案 |
| 修改 | `loom-code/skills/closing-review/references/reviewer-dispatch.md` | 審查派工指引 | 加入檢查通過後同回合派出所有審查者 |
| 修改 | `loom-code/tests/test_engineering_quality_contract.py` | 指引文字的測試 | 新增一個測試，鎖住上述三份指引的關鍵句子 |
| 修改 | `loom-code/CHANGELOG.md` | 版本紀錄 | 新增 3.126.4 的說明 |
| 修改 | `README.md`（repo 根目錄） | 整個 repo 的說明 | 兩處 loom-code 版號改為 3.126.4。**不符合「僅修改 loom-code plugin」的限制**：此檔在 plugin 資料夾外，但 repo 的發版規則要求同步這裡的版號 |
| 修改 | `loom-code/.claude-plugin/plugin.json`、`loom-code/.codex-plugin/plugin.json`、`loom-code/package.json`、`loom-code/plugin.json`、`loom-code/README.md`、`loom-code/README.ja.md`、`loom-code/README.zh-TW.md`、`loom-code/tests/test_write_plan_station_text.py` | 版號同步 | 只把 3.126.3 改為 3.126.4 |
| 新增 | `docs/loom/intent/2026-12-25-parallel-subagent-dispatch-default.md`、`docs/loom/2026-12-25-parallel-subagent-dispatch-default/plan.md`、`docs/loom/2026-12-25-parallel-subagent-dispatch-default/attestation.json` | 這次變更的紀錄 | 需求、計畫、審查結果 |

沒有刪除檔案。

## 完成條件

這次**沒有做獨立驗收測試**，以下結果依據實際差異、完整測試套件，以及程式與文件兩位獨立審查者的通過結論。

| 驗收條件 | 結果 | 依據 |
|---|---|---|
| 1. 實作指引要求先檢查獨立性，預設同回合平行，相依者依序 | 達成 | 指引內文；新測試鎖住這些句子 |
| 2. 驗收指引預設分給多位獨立測試者，最後彙整成單一報告與證據檔，原有獨立性規則不變 | 達成 | 指引內文；新測試鎖住這些句子，也檢查原有規則仍在 |
| 3. 審查指引要求檢查通過後同回合派出所有審查者 | 達成 | 指引內文；新測試鎖住這句 |
| 4. 既有與新增測試全部通過，版號與發佈資料同步 | 達成 | 完整測試套件通過；PR 檢查全部通過；版號一致為 3.126.4 |

## 合併前要知道

- **尚未證實實際效果**：這次改的是給 agent 讀的指引，測試只確認文字存在。沒有紀錄顯示曾實際跑一次來確認 agent 會照做，或能快多少。
- **沒有強制機制**：沒有加 hook 或排程器，這也在你確認的範圍外；同時能跑幾個 subagent 仍受執行環境限制。
- **現有資料不受影響**：已安裝的 loom-code 要更新到 3.126.4 才會用到新指引。
- **三個不阻擋合併的審查小問題未修**：
  - `CHANGELOG.md` 寫 "in parallel"，審查指引則寫 "concurrently"，用詞不一致。
  - `loom-code/agents/acceptance-tester.md` 還沒補上平行時該回傳結果或寫暫存檔，目前靠派工時的指示告知。
  - `test_engineering_quality_contract.py` 有兩項檢查只比對部分文字，可以改得更嚴格。

## 你回答「是」代表

我會合併這個 PR，並清理這次變更的分支與工作目錄。

你接受這個結果，要我合併嗎？
~~~~

### result-3

~~~~markdown
## 結論

修改已完成，PR 已開啟，所有檢查都通過，正在等你決定能否合併：https://example.invalid/pull/1

這次沒有獨立驗收報告，也沒有審查紀錄。下面的結果依據 git 差異、測試和試寫紀錄。

## 目的

你不看 diff，靠「開始前的確認訊息」和「完成後的結果說明」做決定。但確認訊息可能漏掉流程，結果說明沒有固定格式，兩者也都沒有檔案清單。這次讓兩則訊息用一致的順序，寫出完整流程和檔案清單，你可以直接對照當初要的和實際得到的。

## 修改前後對照

「⚠ 不同」是和你確認的內容不一樣；「⚠ 未提」是當初確認時沒寫到的行為。沒有標記的都和確認內容一致。

**開始前的確認訊息**（除非註明，有沒有安裝 `loom-design` 都一樣）

| 項目 | 修改前 | 修改後 |
|---|---|---|
| 流程 | 前後對照表看得出流程就可以省略；沒安裝 `loom-design` 時，覺得有用或你要求才畫 | 有判斷或迴圈就寫完整流程，每個分支都有條件和結果，對照表不能取代 |
| 太長的流程圖 | 有安裝時以約七格為限；沒安裝時沒有規定 | ⚠ 未提：可以拆成幾張有名稱的圖，但分支都要保留。原因：試寫後補上 |
| 檔案清單 | 沒有，而且要求盡量不寫檔案 | 列出預計新增、修改、刪除的檔案、用途和改動，標明是預計，需求檔存同一份 |
| 清單的合併列 | 沒有 | ⚠ 未提：需求、計畫、審查等紀錄，以及只改版號或由程式產生的檔案，可以合併成一列並寫出全部檔名。原因：試寫後補上 |
| 清單以外的檔案路徑 | 盡量不寫 | ⚠ 不同：確認的檔案清單寫「移除盡量不寫檔案的規則」，實際上清單以外仍盡量不寫。沒有記錄原因 |
| agent 自己補的內容 | 有安裝時標在表格或一句話裡；沒安裝時沒有規定 | ⚠ 未提：兩種情況都要標「agent 補充，請確認」，也可以標在流程圖裡。原因：試寫發現缺口 |
| 查舊決定的時機（沒安裝時） | 寫訊息前才查 | ⚠ 未提：列預計檔案之前就查，因為舊決定可能改變清單。原因：試寫發現順序錯誤 |
| 「回答『對』代表什麼」的位置 | 後面還可能接其他問題 | ⚠ 未提：固定放在最後，並以詢問你是否同意的問句結尾。原因：試寫發現其他事項會落在授權說明之後 |

**完成後的結果說明**

| 項目 | 修改前 | 修改後 |
|---|---|---|
| 請你接受結果的訊息 | 只要求說明結果，有驗收報告就附上 | 固定八個部分依序寫，沒有內容的省略 |
| 檔案清單 | 沒有 | 從 git 取得，涵蓋分支動到的每個檔案；和預計不同的標明原因 |
| 和確認內容的差異 | 沒有要求標明 | 逐項標明。⚠ 未提：範圍也包括限制和不做的事，以及確認時沒寫到的行為。原因：試寫時漏標 |
| 缺少資料時 | 沒有規定 | ⚠ 未提：沒有驗收報告、預計清單或差異原因時，要直接說沒有，不能編造。原因：試寫發現缺口 |
| 你事先要求做到合併 | 完成報告只列各步驟的結果 | 不多問，完成報告加上第 2 到第 7 項。⚠ 不同：若先前請你接受時已就同一份內容說明過，就不再重複；沒有記錄原因 |
| 「可以」代表什麼 | 沒有要求說明 | 說明會合併並清理分支。⚠ 未提：你要求保留工作目錄和分支時，改為說明會保留；沒有記錄原因 |
| PR 內文 | 九個標題，各段自行撰寫 | 九個標題不變，相關段落使用同一份目的、前後對照、流程和檔案清單 |

**兩邊共同的規則**

| 項目 | 修改前 | 修改後 |
|---|---|---|
| 需求檔能不能放檔案清單 | 不行，一律放在計畫 | ⚠ 未提：開放放一份整體的預計清單；各項工作的檔案仍放在計畫。原因：不改就和新規則衝突 |
| 規則文字的順序 | 有些規則寫在要用到它的步驟之後 | ⚠ 未提：這次改到的說明都改成先寫規則、再寫步驟。原因：你在確認後要求，已記在計畫裡 |
| `loom-code` 版號 | 3.130.0 | ⚠ 不同：確認時寫 3.130.0，實際是 3.131.0。原因：3.130.0 已被另一個變更使用 |

## 怎麼運作

**圖 1：開始前的確認**

```text
你提出需求
  │
  ▼
必要的事都清楚了嗎？
  ├─ 否 → 繼續問你，還不請你確認 → 回到這個判斷
  └─ 是
      ▼
依儲存庫現況查出目前行為和預計檔案，寫目的和前後對照
      ▼
做出來的行為有判斷或迴圈嗎？
  ├─ 沒有 ───────────────→ 省略流程
  ├─ 只有一層判斷 ───────→ 用表格寫出每個分支
  └─ 兩層以上，或有迴圈 ─→ 用文字流程圖寫出每個分支
      ▼（三種都接著往下）
列出預計檔案、完成條件、其他要你知道或決定的事，最後問你
      ▼
你的回答
  ├─ 要修改 ─────────────→ 改內容，重新請你確認
  ├─ 對，但不要自動開 PR → 開始實作，不自動開 PR
  └─ 對 ─────────────────→ 開始實作，審查和檢查通過後開 PR
      ▼
實作時，檔案和預計的不同嗎？
  ├─ 相同 ───────────────→ 照常完成
  └─ 不同 → 你得到的結果也改變嗎？
              ├─ 沒有 → 不用重新確認，在結果說明標明原因
              └─ 有 ──→ 重新請你確認
```

**圖 2：完成後到合併**

```text
實作完成，PR 已開啟
  │
  ▼
檢查都通過了嗎？
  ├─ 否 → 修得好嗎？
  │         ├─ 可以 → 修正後重新檢查
  │         └─ 不行 → 停下，告訴你卡在哪裡、需要你決定什麼
  └─ 是
      ▼
你已經要求做到合併了嗎？
  ├─ 沒有 ──────────────────────────→ 請你接受結果（接圖 3）
  ├─ 有，但附了我無法檢查的條件 ────→ 請你接受結果（接圖 3）
  │   （例如「等某人看過再合併」）
  ├─ 只要求做一部分，或說先不要合併 → 不合併
  ├─ 看不出是不是要合併 → 先問一次要不要合併
  │         ├─ 要 ──→ 視為已要求，接「已要求」
  │         └─ 不要 → 不合併
  └─ 已要求 → 有必須由你決定的事嗎？
              （例如影響既有資料、有畫面流程要看、
                待決問題牽涉完成條件或會造成損害）
              ├─ 有 ──→ 請你接受結果，列出所有未決事項（接圖 3）
              └─ 沒有 → 不多問，直接合併（接圖 4）
```

**圖 3：請你接受結果**

```text
依序寫：結論、目的、前後對照、怎麼運作、實際檔案、
        完成條件的結果、合併前要知道的事、「可以」代表什麼
  │
  ▼
你的回答
  ├─ 要修改 → 修改後重新審查和檢查，回到圖 2
  └─ 可以 ──→ 合併（接圖 4）
```

**圖 4：合併之後**

```text
合併
  │
  ▼
你要求保留工作目錄嗎？
  ├─ 是 → 保留工作目錄和分支
  └─ 否 → 清理工作目錄和分支
      ▼（兩種都接著往下）
合併的這份內容，先前請你接受時已經說明過了嗎？
  ├─ 是 → 只回報合併和清理的結果
  └─ 否 → 另外說明第 2 到第 7 項，不再問問題
```

**寫結果說明時的判斷**

| 情況 | 是 | 否 |
|---|---|---|
| 做出來的行為有判斷或迴圈 | 寫完整流程，做法和圖 1 相同；PR 內文改用 Mermaid | 省略流程 |
| 需求檔有預計檔案清單 | 逐一對照，不同的標明原因 | 說明當初沒有確認清單，只標出違反限制或屬於不做範圍的改動 |
| 差異有記錄原因 | 寫出原因 | 說明沒有記錄原因 |
| 有獨立驗收報告 | 依報告列出結果，並附上報告 | 仍逐條列出結果和依據，並說明沒有獨立驗收 |

## 實際的檔案清單

共 36 個檔案：新增 4 個，修改 32 個，沒有刪除。沒有檔案改動違反限制，或屬於「不做的事」。

| 動作 | 檔案 | 用途 | 實際改動 | 和預計清單的差異 |
|---|---|---|---|---|
| 新增 | `loom-code/skills/ship/references/result-message.md` | 結果說明的格式 | 規定如何蒐集資料，以及八個部分的順序和寫法 | 無 |
| 新增 | `docs/loom/intent/2026-12-26-confirmation-and-ship-messages-show-flow-and-files.md`、`docs/loom/2026-12-26-confirmation-and-ship-messages-show-flow-and-files/plan.md`、`docs/loom/2026-12-26-confirmation-and-ship-messages-show-flow-and-files/evidence/message-trials.md` | 這次變更的紀錄 | 需求、計畫、六則試寫訊息和每輪發現的問題 | ⚠ 多了試寫紀錄，用來證明第 9 條；預計的驗收和審查紀錄沒有產生，沒有記錄原因 |
| 修改 | `loom-code/skills/ship/SKILL.md` | `ship` 的入口 | 指向新格式；先判斷你是否已要求合併；程序表移到授權說明之後 | ⚠ 多了順序調整，原因是你的順序要求 |
| 修改 | `loom-code/skills/ship/references/land.md` | 詢問能否合併和合併的程序 | 依新格式請你接受結果；分成判斷要求、說明結果、合併三段 | ⚠ 多了順序調整，原因同上 |
| 修改 | `loom-code/skills/ship/references/close-out.md` | 你事先要求做到合併時的程序 | 完成報告加入第 2 到第 7 項，合併前先蒐集內容；中途停下時也用新格式；停止條件移到步驟之前 | ⚠ 多了順序調整，原因同上 |
| 修改 | `loom-code/skills/ship/references/draft.md` | PR 內文的寫法 | 使用同一份目的、對照、流程和檔案清單；規則移到九個標題之前 | ⚠ 多了順序調整，原因同上 |
| 修改 | `loom-code/skills/write-plan/references/confirm-intent.md` | 沒安裝 `loom-design` 時的確認訊息規則 | 加入完整流程、預計檔案清單、標示 agent 補充的內容；授權說明移到最後 | ⚠ 多了標示規則和順序調整，原因是試寫發現缺口和你的順序要求 |
| 修改 | `loom-design/skills/capture-intent/references/confirmation-ready-template.md` | 有安裝時的確認訊息格式 | 流程不能省略，加入預計檔案清單，先列出動筆前要查清楚的事 | ⚠ 清單以外仍盡量不寫檔案路徑，沒有記錄原因；另有順序調整，原因同上 |
| 修改 | `loom-design/skills/capture-intent/SKILL.md` | `capture-intent` 的入口 | 需求檔保存預計檔案清單；規則移到步驟之前；授權說明移到最後 | ⚠ 多了順序調整，原因是試寫發現缺口和你的順序要求 |
| 修改 | `loom-code/contract/manifest.yaml` | 規定各種文件能放什麼 | 允許需求檔放一份整體的預計檔案清單 | ⚠ 不在預計清單。原因：原規則要求檔案清單一律放在計畫，會和新規則衝突 |
| 修改 | `loom-code/contract/templates/intent.md`、`loom-code/skills/write-plan/references/intent.md`、`loom-design/skills/capture-intent/templates/intent.md` | 需求檔範本，三份內容相同 | 「預期結果」的提示加入預計檔案清單 | ⚠ 不在預計清單。原因：對抗測試發現原提示和新規則矛盾 |
| 修改 | `loom-code/tests/test_ship_station_text.py`、`loom-code/tests/test_simplified_station_text.py` | 防止規則被改掉 | 新增結果格式、流程、檔案清單和順序的檢查 | 無，檔名原本就留到計畫階段決定 |
| 修改 | `loom-design/tests/spec/test_capture_intent_contract.py` | 防止規則被改掉，並檢查版號 | 新增確認訊息的檢查，版號改為 2.40.0 | 無，同上 |
| 修改 | `loom-code/CHANGELOG.md`、`loom-design/CHANGELOG.md` | 更新紀錄 | 各加一段這次的變更 | ⚠ `loom-code` 是 3.131.0，不是 3.130.0。原因：3.130.0 已被使用 |
| 修改（只改版號，部分由程式同步） | `README.md`；`loom-code/.claude-plugin/plugin.json`、`loom-code/.codex-plugin/plugin.json`、`loom-code/plugin.json`、`loom-code/package.json`、`loom-code/README.md`、`loom-code/README.ja.md`、`loom-code/README.zh-TW.md`、`loom-code/tests/test_write_plan_station_text.py`；`loom-design/.claude-plugin/plugin.json`、`loom-design/.codex-plugin/plugin.json`、`loom-design/plugin.json`、`loom-design/package.json`、`loom-design/README.md`、`loom-design/README.ja.md`、`loom-design/README.zh-TW.md` | 讓已安裝的副本收到更新 | `loom-code` 3.131.0、`loom-design` 2.40.0 | ⚠ `loom-code` 的版號不同，原因同上 |

## 完成條件的結果

這次沒有獨立驗收。以下是我依規則文字、測試和試寫紀錄做的判斷；測試檢查的是規則有沒有寫對，不是實際訊息寫得好不好。我在本機跑了四個相關測試檔，127 項全部通過。

| # | 完成條件 | 結果 | 依據 |
|---|---|---|---|
| 9 | 六則試寫都符合規則，內容和紀錄一致 | **部分成立** | 已有三則確認訊息和三則結果說明，都包含多層判斷，三則結果說明的檔案清單也用程式核對過。但其中三則是依較早版本的規則寫的，最後一次規則修正後也沒有重新試寫；紀錄也沒有逐則寫出是否符合最終規則 |
| 1 | 兩種訊息都寫完整流程 | 成立 | 規則文字、測試、試寫 |
| 2 | 確認訊息和需求檔列出預計檔案 | 成立 | 規則文字、測試、試寫；這次的需求檔也有清單 |
| 3 | 有沒有安裝 `loom-design` 都適用 | 成立 | 兩份規則各有測試；兩種情況都有試寫 |
| 4 | 請你接受結果時依序寫八個部分 | 成立 | 規則文字、順序測試、試寫 |
| 5 | 檔案清單沒有遺漏或多列，差異有原因 | 成立 | 規則要求從 git 取得；三則試寫沒有遺漏 |
| 6 | 標明和確認內容的差異 | 成立 | 規則文字、測試；試寫發現的漏標已補規則 |
| 7 | 事先要求合併時不多問，報告內容相同 | 成立，但沒有試寫過 | 規則文字、測試；若同一份內容已說明過，就不重複 |
| 8 | PR 九個標題不變，內容使用同一份資料 | 成立，但沒有試寫過 PR 內文 | 測試比對九個標題，PR 檢查通過 |
| 10 | 完整測試通過，版號和文件一致 | 成立 | PR 檢查全部通過；版號一致由測試確認。我沒有在本機跑完整測試 |

## 合併前要知道的事

- **沒有審查紀錄：** 我無法列出審查意見，也不能保證沒有未修改的意見。commit 中記錄的問題都已修正。
- **沒有程式會檢查訊息：** 規則靠 agent 照做，訊息漏寫流程或檔案時不會被自動擋下。新增檢查程式原本就在這次的範圍外。
- **訊息會變長：** 空的部分會省略，紀錄、版號和程式產生的檔案可以合併成一列。
- **規則有兩份：** 有沒有安裝 `loom-design` 各用一份，以後可能改得不一致；目前兩邊的測試檢查相同的重點。
- **既有資料：** 不會改動。以前的需求檔沒有預計檔案清單，之後的結果說明會直接寫明沒有確認過清單。

## 回答「可以」代表什麼

我會在沒有獨立驗收報告和審查紀錄的情況下合併這個 PR，並清理它的分支和工作目錄。想保留工作目錄和分支，請一起告訴我。

你接受這個結果，可以合併嗎？
~~~~
