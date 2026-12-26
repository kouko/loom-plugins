# Message trials (Acceptance 9)

Three fresh agents, none of which had seen the discussion or taken part in the
change, each wrote one confirmation message and one result message from the rule
texts alone. Two rounds were run; the second used the rules as fixed after the
first, at `7b404a6b1`, and its six messages are kept in full below.

| Message | Written from | Subject | Decision levels |
|---|---|---|---|
| confirm-1 | capture-intent | request behind #275, repository at the commit before it | several, with a question to the user |
| confirm-2 | capture-intent | request behind #274, repository at the commit before it | several |
| confirm-3 | write-plan, loom-design absent | request behind #276, repository at the commit before it | several, with loops |
| result-1 | ship | #274, `40ebd9a04^..40ebd9a04` | several |
| result-2 | ship | #276, `5726230c3^..5726230c3` | several |
| result-3 | ship | this change, `99067bb2f...7b404a6b1`, assuming an open PR and no acceptance report | several, with loops |

The confirmation writers were told to use only the commit before the change and
its ancestors. result-3 states facts as they were at `7b404a6b1`; its PR link and
passed checks were assumptions given to the writer.

## Round 1, rules at `db84a9e67`

All six messages carried a full flow and a file table. The writers reported gaps in
the rules, fixed in `7b404a6b1`: one-way doors and carried details landed after the
authorisation sentence; the lookup of earlier decisions came after the file list
it can change; no source was named for unfixed review findings; nothing said what
to write without an acceptance report, without a recorded reason for a
difference, or that the message ends with a question.

## Round 2, rules at `7b404a6b1`

| Check | Result |
|---|---|
| Full flow with every branch, beside the before/after table | 6 of 6 |
| Parts in the prescribed order, ending with the question | 6 of 6 |
| Expected file list marked as an estimate, unknown parts stated, "nothing deleted" stated | 3 of 3 |
| Actual file list equals git, by script | 3 of 3: 16, 17 and 32 paths, none missing |
| Differences from the confirmed content marked with a reason, or "no reason recorded" | 3 of 3 |
| Absence of an independent acceptance test stated | 3 of 3 |

The orchestrator judged the first two and the last two rows by reading; the file
comparison counts a path when its table row names it in full or as a folder plus
a relative path.

Two gaps remained after this round and were fixed afterwards: result-1 listed the
root `README.md` without saying that the intent's Constraints allowed changes to one
plugin only, because Constraints were not part of the comparison; and the
write-plan text had no rule for marking what the agent added.

## The six round 2 messages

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
請確認我對需求的理解。

## 目的

loom-code 負責把確認過的需求做成 PR，會依序經過 Build 實作、驗收測試、收尾審查，每個階段都會把工作派給 subagent。

目前就算工作裡有很多彼此獨立的項目，agent 預設仍只派一個 subagent 依序做，你得一直催它多開。現行規則也沒有要求它平行：Build 把同時派出多個 subagent 寫成「可選」，驗收測試固定交給一個 agent 逐條做，收尾審查沒有說明多位審查者要不要同時派出。

這次改完後，agent 會在三個階段開工前先判斷哪些工作彼此獨立，並主動在同一回合平行派出，不用你提醒。

## 修改前後對照

| 項目 | 修改前（目前的規則） | 修改後（預期） |
|---|---|---|
| 開工前的判斷 | 三個階段都沒有要求先判斷哪些工作彼此獨立 | 三個階段都要先判斷 |
| Build 實作 | 每項任務都要派給 subagent；同時派出多個是「可選」 | 每項任務仍要派給 subagent；獨立的任務預設在同一回合派出 |
| 驗收測試 | 一個 agent 逐條試完所有完成條件 | 彼此獨立的條件分給多個 agent，在同一回合派出 |
| 驗收報告 | 一份 | 仍是一份，由各 agent 的結果合成 |
| 收尾審查 | 審查人數由規則計算；沒有說明是否同時派出 | 人數的算法不變；獨立的審查工作在同一回合派出 |
| 有衝突或先後依賴的工作 | Build 只對真正獨立的任務允許平行 | 三個階段都一樣：會改到同一批檔案、共用符號或有先後依賴的，依序做 |

## 怎麼運作

三個階段的順序和現在相同，改變的是每個階段內怎麼派工。

```text
圖一：三個階段的順序

 [A] Build 實作：依圖二派工，做完後執行現有的結尾檢查
  ├─ 沒通過 ──→ 修正後重做檢查；無法排除就停下回報
  │ 通過
  ▼
 [B] 需要獨立驗收嗎？
  ├─ 不需要，或你要求略過 ──→ 直接到 [D]
  │ 需要
  ▼
 [C] 驗收測試：依圖二派工，全部完成後合成一份報告
  ▼
 [D] 收尾審查：依圖二派工，審查者會讀到驗收報告
  ├─ 要修改 ──→ 連同驗收發現的問題回到 [A]
  │             最多審查三個版本，仍沒通過就停下回報
  │ 通過
  ▼
 三個階段完成，進入開 PR 的步驟
```

```text
圖二：每個階段怎麼決定平行或依序

 [1] 列出這個階段的工作
  ▼
 [2] 還有沒完成的工作嗎？
  ├─ 沒有 ──→ 這個階段的派工結束，回到圖一
  │ 有
  ▼
 [3] 逐項判斷：要先等另一項工作完成嗎？
  ├─ 要 ────→ 這一輪不派，等下次回到 [2] 再判斷
  │ 不用
  ▼
 [4] 會和這一輪的其他工作改到同一批檔案或共用符號嗎？
  ├─ 會 ────→ 有衝突的只派其中一項，其餘等下次回到 [2]
  │ 不會
  ▼
 [5] 在同一回合派出這一輪的所有工作（只有一項就派一個）
  ▼
 [6] 收到結果：有工作失敗或被擋住嗎？
  ├─ 有，能處理 ──→ 依現有規則重試或修正，再回到 [2]
  ├─ 有，不能處理 → 停下回報
  └─ 沒有 ────────→ 回到 [2]
```

## 預計的檔案

以下依儲存庫目前的內容（loom-code 3.126.3）推估。之後檔案有出入，只要你得到的結果不變，就不會再請你確認一次。

| 動作 | 檔案 | 用途 | 這次的內容 |
|---|---|---|---|
| 修改 | `loom-code/skills/build/SKILL.md` | Build 的入口 | 派工前先判斷哪些任務獨立 |
| 修改 | `loom-code/skills/build/references/implementation.md` | Build 派出實作任務的規則 | 把平行從「可選」改為獨立任務的預設做法，寫明何時依序 |
| 修改 | `loom-code/skills/closing-review/SKILL.md` | 驗收測試和收尾審查的入口 | 兩個階段開工前都先判斷，獨立的同一回合派出 |
| 修改 | `loom-code/skills/closing-review/references/acceptance.md` | 派出驗收測試的規則 | 分配完成條件、平行派出，並合成一份報告 |
| 修改 | `loom-code/skills/closing-review/references/reviewer-dispatch.md` | 派出審查者的規則 | 同一輪的審查者在同一回合派出 |
| 修改 | `loom-code/agents/acceptance-tester.md` | 驗收 agent 的工作說明 | 可以只負責分到的條件，並交回可合併的結果 |
| 修改 | `loom-code/contract/manifest.yaml` | loom-code 各項機制的摘要 | 更新平行派工和驗收的說明 |
| 修改 | `loom-code/tests/test_simplified_station_text.py`、`loom-code/tests/test_acceptance_test_report_shape.py` | 檢查規則文字的測試 | 檢查新的派工規則，以及報告仍是一份 |
| 修改 | `loom-code/CHANGELOG.md` | 更新紀錄 | 說明這次的改變 |
| 修改（只改版號） | `loom-code/.claude-plugin/plugin.json`、`loom-code/README.md`、`loom-code/README.ja.md`、`loom-code/README.zh-TW.md`、`README.md`、`loom-code/tests/test_write_plan_station_text.py` | 版號和版號測試 | 升到下一個 minor 版，目前推估是 3.127.0 |
| 修改（程式同步產生） | `loom-code/.codex-plugin/plugin.json`、`loom-code/plugin.json`、`loom-code/package.json` | 其他環境使用的版號檔 | 同步新版號 |
| 新增 | `docs/loom/` 下這次變更的需求、計畫、驗收和審查紀錄 | 開發紀錄 | 由流程產生 |
| 刪除 | 無 | | |

還無法確定的部分：

- 驗收報告的格式檔、寫計畫時的平行說明，以及 Antigravity CLI 和 OpenCode 的工具對照是否也要改，要到計畫階段才能判斷。
- 除了上面列出的測試，是否還有其他測試要跟著調整。

根目錄的 `README.md` 和 `docs/loom/` 不在 `loom-code` 資料夾內，但只會更新 loom-code 的版號和這次的紀錄。

## 範圍和完成條件

只改 loom-code，不改 loom-design 和 loom-workflow。

1. Build 實作、驗收測試、收尾審查在開工前，都會先判斷哪些工作彼此獨立。
2. 彼此獨立的工作會在同一回合平行派出，不需要你提醒。
3. 會改到同一批檔案、共用符號或有先後依賴的工作，會依序做。
4. 驗收分給多個 agent 時，最後仍只有一份報告，每條完成條件都有結果。
5. 審查和驗收的獨立性規則沒有變弱：做過這次修改的 agent 不能驗收或審查它，每位審查者仍各自做判斷，審查人數的算法不變。

## 這個做法的影響

目前沒有發現難以復原的決定，也不會動到你既有的資料。有四件事先讓你知道：

- **會取代先前的一個決定。** 先前的規則把「任務必須派給 subagent」和「是否同時派出」分開，並把後者定為可選。這次只改後者，前者保留。
- **驗收和審查之間仍有先後。** 平行只發生在各階段內，因為審查者要先讀到驗收報告。2026-09-24 試過讓兩者同時開始，每輪約省一分鐘，成本約增加 30%，所以當時沒有採用。
- **同時改檔案有已知風險。** 過去的紀錄顯示，多個 agent 在同一份工作目錄平行提交時，曾把別人的檔案一起提交。防止方式會在計畫階段決定。
- **實際能否同時執行，取決於使用的工具。** Antigravity CLI 能不能同時執行多個 subagent，目前還沒有驗證。

## 回答「對」代表什麼

我會開始進行這次修改。收尾審查和開 PR 前的檢查都通過後，我會以非強制方式推送分支，並開一個等待合併的 PR。合併仍由你另外決定。如果不想自動開 PR，可以在 PR 開啟前告訴我。

這是你要的嗎？
~~~~

### result-1

~~~~markdown
「盤點記憶時檢查 `CLAUDE.md` 有沒有引入 `AGENTS.md`」已經做完，PR 檢查全部通過，還沒合併，等你驗收：https://github.com/kouko/loom-plugins/pull/274

## 目的

記憶索引現在放在 `AGENTS.md`，但有些 repo 的 `CLAUDE.md` 沒有寫 `@AGENTS.md`，Claude Code 啟動時就讀不到索引，也沒有任何提醒。這次讓盤點程式一併檢查這件事：發現漏掉就提醒，你同意後才補上。

## 修改前後

| 情況 | 之前 | 之後 |
|---|---|---|
| 有 `AGENTS.md`，`CLAUDE.md` 沒有引入它 | 不檢查，也不提醒 | 盤點結果標為 `claude_md_missing_import`；開新對話時也會提醒，即使沒有待整理的記憶 |
| 有 `AGENTS.md`，沒有 `CLAUDE.md` 或已正確引入 | 不檢查 | 盤點結果標為 `ok`，不提醒 |
| 沒有 `AGENTS.md` | 不檢查 | 盤點結果標為 `missing_agents_md`。**與確認內容不同**：預期結果寫著缺少 `AGENTS.md` 時也要「回報與提醒」，實際只在盤點結果回報，開新對話時不提醒；紀錄裡沒有寫原因 |
| 補上 `@AGENTS.md` | 沒有相關說明 | agent 先提醒你，你明確同意後才加 |

## 怎麼運作

**圖 1：判斷狀態（手動盤點和開新對話時都會做）**

```text
有 AGENTS.md 嗎？
  ├─ 沒有 ─→ missing_agents_md
  └─ 有 ───→ 有 CLAUDE.md 嗎？
               ├─ 沒有 ─→ ok
               └─ 有 ───→ 讀得到內容嗎？
                            ├─ 讀不到 ─→ claude_md_missing_import
                            └─ 讀得到 ─→ 逐行檢查，略過程式碼區塊和註解，
                                         有單獨一行 @AGENTS.md 嗎？
                                           ├─ 有 ───→ ok
                                           └─ 沒有 ─→ claude_md_missing_import
```

手動盤點會把這個狀態列在結果裡。開新對話時則接圖 2。

**圖 2：開新對話時要不要提醒**

```text
有待整理的記憶，或狀態是 claude_md_missing_import？
  ├─ 都沒有 ───→ 不提醒
  └─ 至少一項 ─→ 這個 repo 在 24 小時內提醒過嗎？
                   ├─ 提醒過 ─→ 不提醒
                   └─ 沒有 ───→ 記下提醒時間，把符合的項目交給 agent
                                  ├─ 只有待整理的記憶 ─→ 只提醒整理記憶
                                  ├─ 只有漏掉引入 ─────→ 只提醒漏掉引入
                                  └─ 兩項都有 ─────────→ 兩項一起提醒

過程中發生任何錯誤 ─→ 不提醒，也不影響對話
```

**圖 3：發現漏掉引入之後**

```text
agent 告訴你 Claude Code 可能讀不到 AGENTS.md，問要不要補
  ├─ 你同意 ───→ 在 CLAUDE.md 加上 @AGENTS.md
  └─ 你沒同意 ─→ 不改檔；滿 24 小時後開新對話會再提醒
```

## 實際檔案

需求裡沒有確認過預計檔案清單，所以這裡不標示檔案差異。

| 動作 | 檔案 | 用途 | 實際改了什麼 |
|---|---|---|---|
| 修改 | `loom-workflow/skills/loom-memory/scripts/triage_host_memory.py` | 盤點記憶、開新對話時提醒 | 新增入口檔檢查、盤點結果的 `entry_file_status` 欄位，以及漏掉引入時的提醒 |
| 修改 | `loom-workflow/skills/loom-memory/SKILL.md` | agent 整理記憶的說明 | 新增一句：漏掉引入時先提醒，你明確同意後才加 |
| 修改 | `loom-workflow/tests/loom-memory/test_triage_host_memory.py` | 盤點程式的測試 | 新增 8 個測試，涵蓋狀態判斷、提醒、不改檔和 3 個特殊寫法 |
| 修改 | `loom-workflow/CHANGELOG.md` | 版本更新紀錄 | 新增 5.45.1 的說明 |
| 修改（只改版號） | 根目錄 `README.md`；`loom-workflow/` 下的 `.claude-plugin/plugin.json`、`.codex-plugin/plugin.json`、`plugin.json`、`package.json`、`README.md`、`README.ja.md`、`README.zh-TW.md`、`tests/scripts/test_release_metadata.py` | 讓已安裝的副本收得到更新 | 5.45.0 改為 5.45.1 |
| 新增 | `docs/loom/intent/2026-12-25-loom-memory-entry-file-check.md`；`docs/loom/2026-12-25-loom-memory-entry-file-check/` 下的 `plan.md`、`attestation.json` | 這次變更自己的紀錄 | 需求、計畫、測試與審查結果 |

沒有刪除檔案。

## 完成條件

這次沒有獨立驗收測試。以下結果依據自動測試、變更內容，以及兩位獨立審查者的通過結果。

| # | 條件 | 結果 | 依據 |
|---|---|---|---|
| 1 | 盤點結果能分辨三種狀態 | 達成 | 三種狀態都有測試；開發時另外抓到 3 種特殊寫法會誤判，已修正並通過測試 |
| 2 | 開新對話時提醒漏掉引入 | 達成 | 測試涵蓋沒有待整理記憶、兩項都有、24 小時內不重複，以及正常時不提醒 |
| 3 | 程式不改 `CLAUDE.md`、不建立 `AGENTS.md`；說明寫明同意後才補 | 達成 | 測試確認執行後檔案沒有變動；說明文字已加入 |
| 4 | 測試全部通過，版號與發佈資料同步 | 達成 | 完整測試通過；版號都是 5.45.1 |

## 合併前要知道

- **只認單獨一行的 `@AGENTS.md`。** 寫在句子裡或用其他路徑寫法，都會被當成沒有引入，可能多提醒。
- **不想補也會繼續提醒。** 沒有單獨關掉這項提醒的設定；每次提醒至少間隔 24 小時。
- **只看開啟對話時所在的資料夾。** 從 repo 的子資料夾開啟時，會在那裡找這兩個檔案，可能因此沒有提醒。
- **不影響既有資料。** 程式不改 repo 裡的檔案，只在 repo 外的個人快取記下提醒時間。
- **一項審查小意見沒有修。** 說明裡的「加上 `@AGENTS.md`」可以更明確寫成「加到 `CLAUDE.md`」，不影響功能。

## 回答「接受」之後

我會合併這個 PR，並清掉這次的分支和工作目錄；想保留工作目錄和分支的話，請一起告訴我。

以上結果你接受嗎？包括缺少 `AGENTS.md` 時，開新對話不會提醒這一點。
~~~~

### result-2

~~~~markdown
## 結論

變更已完成，PR 的檢查全部通過，等你決定是否合併：https://github.com/kouko/loom-plugins/pull/276

## 目的

你在 `ekotoba` 的長 session 裡催了 8 次「能不能多開 subagent」，agent 才臨時拆開當下那一步，因為 `loom-code` 的指引預設一次只派一個。這次把 Build 實作、驗收測試和收尾審查的指引改成：先找出彼此獨立的工作，預設在同一回合一起派出；會互相影響的工作仍然依序做。

## 修改前後

「與確認內容不同」標出你當初確認的需求裡沒有的規則。

| 階段 | 修改前 | 修改後 |
|---|---|---|
| Build 實作 | 同時派多個 agent 只是「可選」 | 派工前先找出獨立的任務，預設同一回合平行派出；檔案重疊、共用符號或有先後依賴的任務依序做 |
| Build 的 commit | 沒有規定 | **與確認內容不同（多加）**：共用同一個 worktree 時不可同時 commit。紀錄沒有寫明加這條的原因 |
| 驗收測試 | 派一位測試者做完所有條件 | 多條彼此獨立的條件，預設同一回合分給多位沒參與過這次變更的測試者，最後彙整成一份報告和一份證據檔 |
| 驗收結果的寫入 | 由那位測試者直接寫正式檔案 | **與確認內容不同（多加）**：分頭測試的人不可直接寫正式檔案，只由一位彙整者寫入。原因：對抗檢查發現同時寫入會互相覆蓋 |
| 收尾審查 | 規定要派幾位，沒說要同時派 | 事前檢查通過後，同一回合派出所有規定的審查者；執行環境不支援並行時例外 |

## 運作方式

**圖一：Build 實作**

```text
準備派出一批任務
  │
  ▼
檔案重疊、共用符號，或有先後依賴？ ──是──▶ 這些任務依序執行
  │否（各有獨立的檔案或唯讀查證範圍）
  ▼
同一回合平行派出
  │
  ▼
共用同一個 worktree？ ──否（各用獨立 worktree）──▶ 可各自 commit
  │是
  ▼
不可同時 commit，由主 agent 安排依序 commit
```

**圖二：驗收測試**

```text
有條件無法靠機械檢查判定，或你要求一路做到合併？
  │是                       └─否──▶ 不做驗收測試，也沒有報告
  ▼
有多條彼此獨立的條件？ ──否──▶ 由一位測試者測完，
  │是                           直接寫正式報告和證據檔
  ▼
同一回合平行派出多位測試者
  │
  ▼
每位回傳結果，或寫到各自的暫存檔
  │
  ▼
由誰彙整？
  ├─ 一位沒參與過這次變更的測試者 ──▶ 寫正式報告和證據檔
  └─ 主 agent ──▶ 照抄各條判定與證據，不可改判定，
                  再寫正式報告和證據檔
```

**圖三：收尾審查**

```text
計算需要幾位審查者
  │
  ▼
計算成功？ ──否──▶ 不派審查者，回報問題並停止
  │是
  ▼
執行派出前的檢查 ◀───────────────────────────┐
  │                                          │
  ▼                                          │
檢查通過？ ──否──▶ 輸入有誤：修正輸入 ───────┤
  │是          └─▶ 內容有誤：退回 Build 修正 ┘
  ▼
執行環境支援並行？ ──否──▶ 仍要派足人數，但不要求同時派出
  │是
  ▼
同一回合派出所有規定的審查者
```

## 實際變更的檔案

共 17 個：新增 3 個、修改 14 個，沒有刪除檔案。當初確認的需求沒有列出預計檔案清單，所以這裡不標示檔案差異。

| 動作 | 檔案 | 用途 | 實際改了什麼 |
|---|---|---|---|
| 修改 | `loom-code/skills/build/references/implementation.md` | Build 的派工指引 | 平行派工從可選改成預設；寫明依序執行的情況與 commit 限制 |
| 修改 | `loom-code/skills/closing-review/references/acceptance.md` | 驗收測試指引 | 獨立條件預設分給多位測試者；正式檔案只由一位彙整者寫入 |
| 修改 | `loom-code/skills/closing-review/references/reviewer-dispatch.md` | 派出審查者的指引 | 事前檢查通過後，同一回合派出所有審查者 |
| 修改 | `loom-code/tests/test_engineering_quality_contract.py` | 指引內容的測試 | 新增一個測試，鎖住上面三份指引的關鍵句子 |
| 修改 | `loom-code/CHANGELOG.md` | 版本紀錄 | 新增 3.126.4 的說明 |
| 修改（只改版號） | `loom-code/.claude-plugin/plugin.json`、`loom-code/README.md`、`loom-code/README.ja.md`、`loom-code/README.zh-TW.md`、`loom-code/tests/test_write_plan_station_text.py`、根目錄 `README.md` | 版號來源、說明與版號測試 | 3.126.3 改為 3.126.4 |
| 修改（腳本產生） | `loom-code/.codex-plugin/plugin.json`、`loom-code/plugin.json`、`loom-code/package.json` | 其他工具用的 plugin 資訊 | 同步為 3.126.4 |
| 新增 | `docs/loom/intent/2026-12-25-parallel-subagent-dispatch-default.md`，以及 `docs/loom/2026-12-25-parallel-subagent-dispatch-default/` 下的 `plan.md`、`attestation.json` | 這次變更自己的紀錄 | 需求、計畫、測試與審查結果 |

## 完成條件

四條都達成。這次沒有做獨立驗收測試；以下結果依據實際的檔案差異、完整測試套件的通過紀錄，以及兩位獨立審查者的「通過」。

| 條件 | 結果 | 依據 |
|---|---|---|
| 1. Build 預設平行派出獨立任務，有重疊或依賴的依序做 | 達成 | 指引已寫明，新測試鎖住這些句子 |
| 2. 獨立的驗收條件預設分給多位測試者，最後彙整成一份 | 達成 | 指引已寫明，新測試鎖住這些句子；原有的獨立性與「在哪個版本測試」規則仍在 |
| 3. 事前檢查通過後，同一回合派出所有審查者 | 達成 | 指引已寫明，新測試鎖住這個句子 |
| 4. 新舊測試全部通過，並更新版號與發佈資料 | 達成 | 完整測試套件通過；版號都已改為 3.126.4 |

## 合併前要知道的事

- **還沒有實際效果的證據。** 測試只確認指引有寫這些規則，沒有證明 agent 在長 session 裡會照做。這次也沒有加入強制平行的機制，這原本就不在範圍內。
- **不影響既有資料。** 改的是指引、測試、版號與紀錄，沒有改檢查程式或報告格式。
- **審查留下三個不擋合併的小問題，尚未修正：**
  1. 測試者自己的說明檔 `loom-code/agents/acceptance-tester.md` 沒有補上「分頭測試時回傳結果或寫暫存檔」，仍寫著要直接寫正式檔案。派工時若沒交代清楚，測試者可能照舊寫入。
  2. `loom-code/CHANGELOG.md` 描述審查者時用「in parallel」，和指引的「concurrently」用詞不一致。
  3. `test_engineering_quality_contract.py` 有兩個既有檢查只比對部分文字，可以改得更嚴格。

## 你回答「接受」代表什麼

我會合併這個 PR，並清掉這次變更的分支和 worktree。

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
