# 精簡「寫計畫」其他參考文件的重複內容
originator: kouko
kind: engineering
needs-design: no — 只精簡 agent 讀的說明；使用者看到的問題、通知內容、指令和檔案格式不變
status: confirmed 2026-12-31
publication: automatic — authorized 2026-12-31 by kouko
intent_confirmed_sha: 3b9a1dd0c40eebdbff940f80528fe7cad7504a21

## Problem

「寫計畫」有 10 份參考文件（3,848 字）適合精簡，但不適合改成原則，因為 agent 要照著做或查。同一條規則在幾份文件裡重複，有些表格每列幾乎相同，各站總表的多數欄位在寫計畫時用不到。維護的人改一條規則要改好幾處；其中 5 份在其他站還有相同的副本，要一起改。

## Proposed outcome

每條規則只在一個地方說明，用不到的內容刪除，其餘寫短；規則本身和 agent 的行為不變。敘述順序也一併檢查，改成依實際使用的順序出現。

| 內容 | 份數與字數 | 做法 |
|---|---|---|
| 找其他廠商審查 | 5 份，1,656 字 | 合併重複的規則，縮短通知排版的說明 |
| 派出其他 agent | 2 份，916 字 | 縮短欄位說明；建置站和審查站的副本一起改 |
| 各站總表 | 1 份，317 字 | 刪掉 agent 在開始時用不到的內容；loom-design 兩站的副本一起改 |
| 各工具的差異 | 2 份，959 字 | 合併重複的表格列，保留名稱對照；建置站和審查站的副本一起改 |

預計會動到的檔案（依目前 repo 估計）：

- 修改 `loom-code/skills/write-plan/references/` 的上述 10 份，以及它們在 build、closing-review、capture-intent、write-spec 的 10 份相同副本。
- 修改核對這些文字的測試，以及 loom-code、loom-design 的版本檔、CHANGELOG、README。
- 新增本變更的需求、計畫與審查紀錄。
- 不刪除檔案。

## Acceptance

1. 這 10 份文件合計至少少 1,200 字（約 30%）。
2. 現行 10 份文件的每一條規則，都寫明留在哪裡；刪除的只有重複或用不到的內容，並寫明原因。
3. 送資料到外部之前要先得到使用者同意、使用者可以取消、不可替使用者選擇，這些保護都還在，而且條件不變。
4. 各站的相同副本改完後仍然完全相同。
5. 依執行順序從頭讀，每一步需要的資訊都在該步或更前面；沒有步驟要求先去看後面的章節。
6. 檢查程式的規則數不增加，也沒有新增機制。

## Constraints

- user-decided — 和「寫計畫」改成原則的變更同時進行（2026-12-31）。
- 不改檢查程式的判斷結果，不修改 PRINCIPLES.md，不減少審查、驗收或攻擊測試。

## Out of scope

- 「寫計畫」主檔和 4 份判斷規則的文件，由 `2026-12-30-trial-write-plan-principles` 處理。
- 格式範本和其他短說明，因為已經很短。

## Open questions
- none
