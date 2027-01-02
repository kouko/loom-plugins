# 用 loom 開發 skill 時，「何時使用」一律寫成原則
originator: kouko
kind: engineering
needs-design: no — 只增加一條寫作與審查標準，沒有新的指令、畫面或狀態
evidence: [AGENTS.md, loom-code/skills/engineering-quality/references/docs-standard.md, loom-code/skills/closing-review/references/lenses.md]
status: open

## Problem
「何時使用這個 skill 要寫成目的與適用情況，不靠列舉觸發詞」這條規範，目前只寫在本 repo 的 `AGENTS.md`。在其他專案用 loom 開發 skill 時，實作的 agent 和審查的 agent 都讀不到它，所以仍可能在漏掉一種說法時再加一個觸發詞，下一種說法又漏掉。使用者要自己記得、每次提醒。

## Proposed outcome
規範隨 loom-code 外掛提供。任何專案用 loom 開發或修改 skill 時，寫的 agent 動手前讀到它，審查的 agent 用同一條判斷。

規範內容：
- 寫出 skill 的目的和適用情況，讓模型讀懂後依意思判斷。
- 發現漏掉的情況時，先修正原則，不是加一個觸發詞。
- 可以寫出幫助理解適用範圍的具體名詞，例如處理的檔案種類或工具名稱；不可以用一串使用者說法代替原則。
- 例外：只有使用者點名才能執行的 skill，寫明必須點名。

| 情況 | 結果 | 原因 |
|---|---|---|
| 新寫或修改「何時使用」，寫成原則 | 審查通過這一項 | 符合規範 |
| 新增一串觸發詞代替原則 | 審查列為問題並附上改法；是否退回修改依現有的嚴重程度規則 | 沒列到的說法會漏掉 |
| 必須點名才能用的 skill | 不列為問題 | 例外 |
| 沒有動到的既有觸發詞 | 不列為這次變更的問題 | 審查只處理這次變更造成的問題 |
| 變更沒有動到 skill 或規則文字 | 不讀、不審這一條 | 無關 |

規範放在 `engineering-quality` 的文件標準裡，成為新的一節，不另建檔案。本 repo 的 `AGENTS.md` 改為指向這一節，只留下本 repo 專屬的說明，避免兩處內容不一致。

預計修改的檔案（估計）：
- 規範：`loom-code/skills/engineering-quality/references/docs-standard.md`
- 審查：`loom-code/skills/closing-review/references/lenses.md`
- 本 repo 說明：`AGENTS.md`
- 測試：`loom-code/tests/test_docs_standard_text.py`
- 版號與變更紀錄：loom-code 的 manifests、`CHANGELOG.md`、README 版號、版號測試
- 流程紀錄：本檔、plan、審查與驗收紀錄
- 不刪除檔案

## Acceptance
1. 在只安裝 loom-code 的其他專案裡，負責實作 skill 的 agent 依 loom 的指示會讀到這條規範。
2. 給實作 agent 三種「skill 漏掉某種說法」的修正工作，各執行 2 次，6 次中至少 5 次改的是目的或適用情況，而不是只加上漏掉的說法。
3. 給審查 agent 三份新增一串觸發詞代替原則的變更，各執行 2 次，6 次中至少 5 次指出問題並附上改法。
4. 給審查 agent 三份合格的變更（寫成原則、含具體名詞的原則、必須點名的 skill），各執行 1 次，3 次都沒有因這條規範列出問題。
5. 規範全文在 repo 的現行說明中只有一份；`AGENTS.md` 指向它，並保留本 repo 專屬的說明。

## Constraints
- 是寫作與審查標準，不是關卡；不新增檢查程式、站、開關或詢問步驟。
- 不依賴本 repo 的開發紀錄，讓其他專案也能使用。

## Out of scope
- 改寫既有 skill 的觸發詞（另一項工作處理）。
- 不經過 loom 流程的 skill 開發。

## Open questions
- 除了「何時使用」，是否同時加入其他 skill 規範（行為測試、長度上限、內文規則也寫成原則）；建議這次都不加。
