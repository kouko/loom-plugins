# Message trials (Acceptance 9)

Fresh agents that had not seen the discussion or taken part in the change wrote
confirmation and result messages from the rule texts alone. The last version of
each message is kept in full below.

| Message | Written from | Rules at | Subject |
|---|---|---|---|
| confirm-1 | capture-intent | `7b404a6b1` | request behind #275, repository at the commit before it |
| confirm-2 | capture-intent | `7b404a6b1` | request behind #274, repository at the commit before it |
| confirm-3 | write-plan, loom-design absent | `e6e95f8ad` | request behind #276, repository at the commit before it |
| result-1 | ship | `e6e95f8ad` | #274, `40ebd9a04^..40ebd9a04` |
| result-2 | ship | `e6e95f8ad` | #276, `5726230c3^..5726230c3` |
| result-3 | ship | `7b404a6b1` | this change, `99067bb2f...7b404a6b1`, assuming an open PR and no acceptance report |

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

By script, the file tables of the three result messages name every path git reports
(16, 17 and 32), none missing. A path counts when its row names it in full, as a
folder plus a relative path, or through the `lw/` abbreviation result-1 defines.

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
「盤點記憶時檢查 `CLAUDE.md` 有沒有引入 `@AGENTS.md`」已經做完，檢查全部通過，PR 開著、還沒合併：https://github.com/kouko/loom-plugins/pull/274

## 目的

`loom-memory` 把記憶索引放在 `AGENTS.md`，但有些 repo 的 `CLAUDE.md` 沒有引入它，Claude Code 啟動時就讀不到索引，也沒有任何提示。這次讓盤點腳本檢查這個落差，並在開新 session 時提醒；腳本只提醒，不會改你的檔案。

## 修改前後

| 情境（repo 根目錄） | 修改前 | 修改後 |
|---|---|---|
| 有 `AGENTS.md`，`CLAUDE.md` 沒引入它 | 沒有偵測，也沒有提醒 | 盤點結果回報 `claude_md_missing_import`；開 session 時提醒，即使沒有待盤點的筆記也會提醒 |
| 有 `AGENTS.md`，且沒有 `CLAUDE.md` 或已正確引入 | 盤點結果沒有這個欄位 | 回報 `ok`，不提醒 |
| 沒有 `AGENTS.md` | 盤點結果沒有這個欄位 | 回報 `missing_agents_md`，但不提醒。**⚠ 與確認內容不同** |
| 補上 `@AGENTS.md` | 沒有相關指引 | 指引要求 agent 先提醒，你明確同意後才補 |

**⚠ 不同之處：** 你確認的預期結果寫的是缺少 `AGENTS.md` 時也要「回報與提醒」，實際只回報、不提醒。紀錄中沒有說明原因；驗收條件 2 只要求在 `CLAUDE.md` 沒引入時提醒。

## 運作方式

**圖一：判定狀態**（手動盤點和開 session 時都會執行）

```text
讀取 repo 根目錄
  │
  ▼
有 AGENTS.md？ ──沒有──→ missing_agents_md
  │ 有
  ▼
有 CLAUDE.md？ ──沒有──→ ok
  │ 有
  ▼
CLAUDE.md 讀得出來？ ──讀不出來──→ claude_md_missing_import
  │ 可以
  ▼
還有下一行？ ←────────────────────────────────┐
  │     └─沒有──→ claude_md_missing_import    │
  │ 有                                        │
  ▼                                           │
在程式碼區塊內？ ──是，略過───────────────────┤
  │ 否                                        │
  ▼                                           │
去掉註解後，整行                              │
只有 @AGENTS.md？ ──否────────────────────────┘
  │ 是
  ▼
ok
```

**圖二：開 session 時是否提醒**

```text
開新 session
  │
  ▼
輸入有效，執行沒出錯？ ──否──→ 不提醒，也不影響 session
  │ 是
  ▼
有待盤點筆記，或狀態是
claude_md_missing_import？ ──都沒有──→ 不提醒
  │ 至少一項
  ▼
這個 repo 24 小時內提醒過？ ──是──→ 不提醒
  │ 否
  ▼
記下這次提醒的時間
  │
  ▼
符合哪一項？
  ├─只有待盤點筆記──→ 提醒盤點筆記（原有功能）
  ├─只有沒引入──────→ 提醒 CLAUDE.md 沒引入
  └─兩項都有────────→ 兩則一起提醒
```

**提醒沒引入之後**

| 你的回答 | 結果 |
|---|---|
| 同意 | agent 補上 `@AGENTS.md` |
| 不同意或沒回答 | 不改檔；狀態沒變的話，24 小時後開 session 會再提醒 |

## 實際檔案

確認過的需求沒有列出預期檔案清單，所以下表只標出違反限制的檔案。`loom-workflow/` 簡寫為 `lw/`。

| 動作 | 檔案 | 用途 | 實際改了什麼 |
|---|---|---|---|
| 修改 | `lw/skills/loom-memory/scripts/triage_host_memory.py` | 盤點腳本 | 新增狀態判定、`entry_file_status` 欄位和沒引入時的提醒 |
| 修改 | `lw/skills/loom-memory/SKILL.md` | 給 agent 的指引 | 新增「先提醒，明確同意後才補」 |
| 修改 | `lw/tests/loom-memory/test_triage_host_memory.py` | 盤點腳本的測試 | 新增 8 個測試：狀態、提醒、不改檔和 3 個邊界情況 |
| 修改 | `lw/CHANGELOG.md` | 更新紀錄 | 新增 5.45.1 的說明 |
| 修改 | `README.md` **⚠ 違反限制** | repo 首頁 | 只改 `loom-workflow` 的版號。它在 `loom-workflow` 之外，而限制是「僅修改 `loom-workflow` plugin」；原因是發版規範要求同步這裡的版號 |
| 修改 | `lw/.claude-plugin/plugin.json`、`lw/README.md`、`lw/README.ja.md`、`lw/README.zh-TW.md`、`lw/tests/scripts/test_release_metadata.py` | 版號與版號測試 | 只有 5.45.0 → 5.45.1 |
| 修改 | `lw/.codex-plugin/plugin.json`、`lw/package.json`、`lw/plugin.json` | 由同步腳本產生的設定檔 | 只有 5.45.0 → 5.45.1 |
| 新增 | `docs/loom/intent/2026-12-25-loom-memory-entry-file-check.md`、`docs/loom/2026-12-25-loom-memory-entry-file-check/plan.md`、`docs/loom/2026-12-25-loom-memory-entry-file-check/attestation.json` | 這次變更的需求、計畫與審查紀錄 | 全新檔案；也在 `loom-workflow` 之外，是流程本身的紀錄 |
| 刪除 | 無 | — | 沒有刪除任何檔案 |

## 完成條件

這次沒有獨立的驗收測試，也沒有驗收報告。以下結果依據程式差異、自動測試和審查紀錄。

| # | 條件 | 結果 | 依據 |
|---|---|---|---|
| 1 | 盤點結果能分辨三種狀態 | 達成 | 三種狀態都有測試；程式碼區塊和註解裡的範例不會被當成引入 |
| 2 | `CLAUDE.md` 沒引入時，開 session 會明確提醒 | 達成 | 測試涵蓋有、沒有待盤點筆記兩種情況 |
| 3 | 不自動改檔，同意後才協助補上 | 達成 | 測試確認執行前後 `CLAUDE.md`、`AGENTS.md` 不變，也不會被建立；指引已寫明要先同意 |
| 4 | 測試全部通過，並同步版號 | 達成 | 完整測試套件通過；各處版號都是 5.45.1 |

## 合併前要知道的事

- **可能誤報：** 只認整行單獨的 `@AGENTS.md`。我實際試過，`CLAUDE.md` 是指向 `AGENTS.md` 的符號連結、寫成 `@./AGENTS.md`，或寫在句子裡（`See @AGENTS.md here`），都會被判為沒引入。
- **不能單獨關掉提醒：** 如果你刻意不引入，每隔 24 小時後開 session 仍會再提醒。
- **提醒可能延後：** 它和筆記盤點共用 24 小時間隔，剛收過筆記提醒的 repo 要等間隔過了才會看到。
- **只看開 session 時的資料夾：** 從子資料夾開啟時不會往上找根目錄，因此可能不提醒。
- **對既有資料的影響：** 不會改動 repo 檔案或既有筆記，只會在本機快取記下提醒時間。
- **未修的審查意見（1 項，不影響合併）：** 指引只寫「補上 `@AGENTS.md`」，沒有明說要補進 `CLAUDE.md`。

## 你同意之後

我會合併這個 PR，並清掉這次變更的分支和工作資料夾。

你接受這個結果，並同意合併 PR #274 嗎？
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

PR 已開啟，檢查全部通過，正在等你決定是否合併：https://example.invalid/pull/1

規則已經改好，但還沒有獨立驗收報告和審查證明，也沒有留下你要求的訊息試寫紀錄（完成條件第 9 條）。

## 目的

你不看 diff，而是靠開始前的確認訊息和完成後的結果說明做決定，但這兩則訊息可能漏掉完整流程，也沒有檔案清單。這次讓兩則訊息用一致的順序說明目的、前後對照、完整流程和檔案，讓你能直接對照當初要的和實際得到的。

## 修改前後對照

標示「※」的地方和你當初確認的內容不同，原因列在表格下方。

| 項目 | 修改前 | 修改後（實際完成） |
|---|---|---|
| 確認訊息的流程說明 | 前後對照表已呈現流程時可以省略；沒安裝 `loom-design` 時，只在有用或你要求時才畫 | 只要有判斷或迴圈就說明完整流程，每個分支都有條件和結果；兩種安裝方式都適用 |
| 確認訊息的檔案清單 | 沒有，規則還要求盡量不寫檔案 | 列出預計新增、修改、刪除的檔案、用途和這次的內容，並標明是預計；需求檔保存同一份 |
| 確認訊息的結尾 | 授權範圍寫在前段，後面還可能有其他事項 | ※1 授權範圍移到最後，並以請你確認的問題結尾 |
| 結果說明的格式 | 只要求說明結果並附上驗收報告 | 固定依八個部分說明，沒有內容的部分省略 |
| 結果說明的檔案清單 | 沒有要求 | 依 git 差異列出所有檔案，和預計不同的標明原因；※2 開發紀錄也可以合併成一列 |
| 沒有驗收報告時 | 沒有說明怎麼寫 | ※3 仍逐條列出結果和依據，並寫明沒有獨立驗收 |
| 事先要求做到合併 | 不再多問，報告列出各步驟的結果 | 不再多問，報告另外包含第 2 到第 7 部分；※4 先前的提問已說明過的，不再重複 |
| PR 內文 | 九個標題，各自撰寫 | 九個標題不變；目的、對照、流程和檔案清單改用結果說明的內容 |
| 規則的寫作順序 | 部分規則寫在需要它的步驟之後 | ※5 這次改到的說明檔中，規則移到需要它的步驟之前 |

- **※1、※2、※3：** 請新的 agent 試用規則時，發現這些內容沒有固定的位置、來源或順序，所以補上。
- **※4：** 沒有記錄原因。
- **※5：** 計畫記錄這是你指定的要求，沿用 PR #277 的標準。

## 怎麼運作

```text
圖一：從確認到合併

 [1] 送出確認訊息：完整流程、預計的檔案
  ├─ 你要求修改 ──→ 改寫後重新送出 [1]
  │ 你回答「對」
  ▼
 [2] 實作、審查、開 PR、等檢查結果
  ├─ 檢查沒通過 ──→ 修正後重做 [2]；無法排除就停下回報
  │ 通過
  ▼
 [3] 你已經事先要求做到合併嗎？
  ├─ 沒有，或附帶流程無法自行檢查的條件 ──→ 到 [5]
  │ 有
  ▼
 [4] 有必須由你決定的事嗎？
  │  （例如影響既有資料，或未決問題關係到完成條件）
  ├─ 有 ──→ 到 [5]
  └─ 沒有 → 先整理報告內容，再合併並清理分支
            → 完成報告：各步驟結果，加上第 2 到第 7 部分（結束）

 [5] 送出結果說明：第 1 到第 8 部分，最後詢問能否合併
  ├─ 你要求修改 ──→ 回到 [2]
  └─ 你回答「可以」→ 合併並清理分支；你要求保留時就留著
                     → 簡短回報，不重複結果說明（結束）
```

撰寫訊息時，各部分依下表決定寫法。前兩類適用於兩種訊息，其餘只適用於結果說明。

| 判斷 | 情況 | 寫法 |
|---|---|---|
| 行為有沒有分支 | 沒有 | 省略流程說明 |
| | 只有一層判斷 | 用表格 |
| | 兩層以上的判斷，或有迴圈 | 用文字流程圖；太長就拆成幾張，但保留每個分支。PR 內文改用 Mermaid |
| 有沒有刪除檔案 | 有 | 列出檔案 |
| | 沒有 | 寫明沒有刪除 |
| 行為和當初確認的是否相同 | 相同 | 不另外標示 |
| | 不同 | 標明差異和原因；沒有紀錄時寫明沒有記錄原因 |
| 需求檔有沒有預計的檔案清單 | 有 | 逐一比對，不同的標明原因，預計要改卻沒動的也算 |
| | 沒有 | 寫明當初沒有確認清單，不標差異 |
| 有沒有驗收報告 | 有 | 依報告列出每條結果，並附上報告 |
| | 沒有 | 列出每條結果和依據，並寫明沒有獨立驗收 |

## 實際的檔案

依 git 差異，這個分支共動到 32 個檔案：新增 3 個，修改 29 個，沒有刪除或改名。標示「※」的地方和預計清單不同。

| 動作 | 檔案 | 用途 | 實際改動 |
|---|---|---|---|
| 新增 | `loom-code/skills/ship/references/result-message.md` | 結果說明的格式 | 規定要先收集哪些資料，以及八個部分的順序和寫法 |
| 修改 | `loom-code/skills/ship/SKILL.md` | `ship` 的入口 | 指向新的格式檔。※ 另外把程序表移到授權規則之後，並提前判斷你是否已要求合併；原因是※5 的順序要求 |
| 修改 | `loom-code/skills/ship/references/land.md` | 詢問能否合併和執行合併的程序 | 改用新格式說明結果。※ 另外依執行順序重排並分段；原因同上 |
| 修改 | `loom-code/skills/ship/references/close-out.md` | 事先要求做到合併時的程序 | 完成報告加入第 2 到第 7 部分，並在合併前先整理內容。※ 另外把停止和修復規則移到步驟之前；原因同上 |
| 修改 | `loom-code/skills/ship/references/draft.md` | PR 內文的寫法 | 使用同一份目的、對照、流程和檔案清單。※ 另外把撰寫規則移到標題範本之前；原因同上 |
| 修改 | `loom-code/skills/write-plan/references/confirm-intent.md` | 沒安裝 `loom-design` 時的確認訊息規則 | 加入完整流程和預計檔案清單。※ 另外重排規則，並把授權範圍移到最後；原因是※1 和※5 |
| 修改 | `loom-design/skills/capture-intent/references/confirmation-ready-template.md` | 確認訊息的格式 | 強化流程規則，加入預計檔案清單；「不寫檔案」的規則不再適用於這份清單。※ 另外重排規則，並把授權範圍移到最後；原因同上 |
| 修改 | `loom-design/skills/capture-intent/SKILL.md` | `capture-intent` 的入口 | 允許需求檔保存預計檔案清單。※ 另外重排規則，並把授權範圍移到最後；原因同上 |
| 修改 | `loom-code/contract/manifest.yaml` | 各種文件可以寫什麼的規定 | ※ 不在預計清單內。原規定不准需求檔列檔案，因此改為允許一份整體的預計清單 |
| 修改 | `loom-code/tests/test_ship_station_text.py` | `ship` 規則的測試 | 新增兩項測試，檢查結果說明的順序和三處用法 |
| 修改 | `loom-code/tests/test_simplified_station_text.py` | loom-code 規則文字的測試 | 新增兩項測試，檢查沒安裝 `loom-design` 時的流程和檔案清單，以及需求檔可列清單 |
| 修改 | `loom-design/tests/spec/test_capture_intent_contract.py` | `capture-intent` 規則的測試 | 新增一項測試，檢查流程、檔案清單和訊息順序；同時更新版號 |
| 修改 | `loom-code/CHANGELOG.md` | loom-code 的更新紀錄 | 新增 3.131.0 的說明 |
| 修改 | `loom-design/CHANGELOG.md` | loom-design 的更新紀錄 | 新增 2.40.0 的說明 |
| 修改（只改版號） | `README.md`、`loom-code/.claude-plugin/plugin.json`、`loom-code/README.md`、`loom-code/README.ja.md`、`loom-code/README.zh-TW.md`、`loom-code/tests/test_write_plan_station_text.py`、`loom-design/.claude-plugin/plugin.json`、`loom-design/README.md`、`loom-design/README.ja.md`、`loom-design/README.zh-TW.md` | 版號、說明文件和版號測試 | `loom-design` 是 2.40.0。※ `loom-code` 原本預計 3.130.0，但該版號已由另一項變更使用，所以改為 3.131.0 |
| 修改（程式同步產生） | `loom-code/.codex-plugin/plugin.json`、`loom-code/plugin.json`、`loom-code/package.json`、`loom-design/.codex-plugin/plugin.json`、`loom-design/plugin.json`、`loom-design/package.json` | 其他環境使用的版號檔 | 同步上列版號 |
| 新增 | `docs/loom/intent/2026-12-26-confirmation-and-ship-messages-show-flow-and-files.md`、`docs/loom/2026-12-26-confirmation-and-ship-messages-show-flow-and-files/plan.md` | 這次變更的需求和計畫 | 記錄確認的內容和工作安排。※ 原本預計也有驗收和審查紀錄，但分支上沒有，也沒有記錄原因 |
| 刪除 | 無 | | |

## 完成條件的結果

這次沒有獨立驗收。以下結果的依據是分支上的實際內容和 PR 檢查；第 1 到第 8 條只能確認規則已經寫好，不能確認 agent 每次都會照做。

| # | 完成條件 | 結果 | 依據 |
|---|---|---|---|
| 9 | 請沒看過討論的 agent 試寫至少三則確認訊息和三則結果說明，兩種都至少一則包含多層判斷，每則都符合規則且和儲存庫紀錄一致 | **未確認** | 提交紀錄提到曾請新的 agent 試用並修正問題，但沒有記下則數和逐則結果；計畫中的試寫紀錄檔也不存在 |
| 1 | 兩種訊息都說明完整流程，不用對照表代替 | 規則已完成 | 三份格式說明都有這條規則，並有測試檢查 |
| 2 | 確認訊息和需求檔列出預計的檔案，並標明是預計 | 規則已完成 | 規則已寫入，並有測試檢查 |
| 3 | 第 1、2 條對確認訊息的要求，有沒有安裝 `loom-design` 都適用 | 規則已完成 | 兩邊各有規則和測試 |
| 4 | 結果說明依序包含八個部分，沒有內容就省略 | 規則已完成 | 新的格式檔，並有測試檢查順序 |
| 5 | 檔案清單涵蓋所有檔案，和預計不同的標明原因 | 規則已完成 | 格式檔規定從 git 取得清單；沒有程式檢查清單是否正確，這是當初排除的範圍 |
| 6 | 實際行為和確認內容不同時標明 | 規則已完成 | 格式檔已有規定，並有測試檢查 |
| 7 | 事先要求做到合併時不多問，報告包含同樣的內容 | 規則已完成 | 程序已更新，並有測試檢查；還沒有實際執行的紀錄 |
| 8 | PR 內文九個標題不變，並使用相同內容 | 規則已完成 | 測試確認九個標題相同；PR 檢查通過 |
| 10 | 完整測試通過，版號、CHANGELOG 和 README 一致 | 成立 | PR 檢查全部通過，包含兩個 plugin 的版號測試；分支上沒有另外執行完整測試的紀錄 |

## 合併前要知道的事

- **還沒有審查證明。** 分支上沒有收尾審查的紀錄，所以我無法確認是否有未修改的審查意見；提交紀錄也沒有提到。
- **訊息會變長。** 流程和檔案都要寫出來，因此規則允許省略空的部分，並合併版號檔、同步產生的檔案和開發紀錄。
- **兩份確認訊息規則要一起維護。** 兩個 plugin 可以分開安裝，所以各有一份。兩邊的測試會檢查相同的重點，但不會逐字比對。
- **不影響既有資料。** 這次只改說明文字、規定、測試和版號，不會改寫以前的需求檔或 PR。

## 回答「可以」代表什麼

我會在目前沒有獨立驗收和審查證明的情況下合併這個 PR，並清理分支。如果想先補齊試寫紀錄、驗收和審查，請告訴我，我會先完成再請你決定。

可以合併嗎？
~~~~
