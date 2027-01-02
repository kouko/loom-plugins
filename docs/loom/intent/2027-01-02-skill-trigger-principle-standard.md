# 用 loom 開發 skill 時遵守同一份撰寫標準
originator: kouko
kind: engineering
needs-design: no — 只增加一份寫作與審查標準，沒有新的指令、畫面或狀態
evidence: [AGENTS.md, loom-code/skills/engineering-quality/references/docs-standard.md, loom-code/skills/closing-review/references/lenses.md]
status: confirmed 2027-01-02
intent_confirmed_sha: 76c47f58b1c0a90e39e4caf3b480bd4d6c14247f
publication: automatic, then merge — authorized 2027-01-02 by kouko

## Problem
skill 該怎麼寫的規範，目前只寫在本 repo 的 `AGENTS.md`，或還沒有寫下來。在其他專案用 loom 開發 skill 時，寫的 agent 和審查的 agent 都讀不到。結果是：漏掉一種說法就再加一個觸發詞、必要規則放在沒人打開的檔案、單一檔案越寫越長。使用者要自己記得、每次提醒。

## Proposed outcome
loom-code 提供一份 skill 撰寫標準。任何專案用 loom 新增或修改 skill（`SKILL.md` 和它的 reference 檔案）時，寫的 agent 動手前讀到它，審查的 agent 用同一份判斷。

標準有六條：

1. **「何時使用」寫成原則。** 寫出目的和適用情況，讓模型依意思判斷。漏掉情況時先修正原則，不是再加一個觸發詞。可以用檔案種類、工具名稱等具體名詞說明範圍，但不能代替原則。例外：只有使用者點名才能用的 skill，寫明必須點名。
2. **需要判斷的寫原則並附原因，必須固定的寫步驟。** 順序固定或做錯後果嚴重的地方，寫出明確步驟。有多種做法時給一個預設，並寫明何時改用其他做法。
3. **每次都必須遵守的規則留在 `SKILL.md`，寫在執行的那一步。** 不可以為了縮短而移走。
4. **改了「何時使用」就實測。** 用沒列過的說法和不該觸發的說法各測幾次，和修改前比較。不能執行時寫明沒有測和原因，不可以當成通過。
5. **依執行時需要知道的先後敘述。**
   - `SKILL.md`：要達成的結果和不適用的情況；開始前需要的資料和條件；依執行順序的步驟；怎樣算完成和下一步。
   - reference：第一句寫明什麼情況要讀、讀完能做什麼；內容依使用先後排列，查詢用的資料依項目分類；超過 100 行時開頭放目錄；每個檔案都能從 `SKILL.md` 直接找到。
   - 兩者：警告寫在動作之前；先寫做什麼再寫原因；例外緊接在一般規則後，並寫明以哪一條為準；輸出格式放在產生輸出的那一步。
6. **依「什麼時候需要」拆檔。** `SKILL.md` 只放每次都需要的內容；只有某種情況才需要的放進各自的 reference，並在會用到的那一步寫明何時讀。總是一起讀的內容不拆開。一條規則只寫在一個檔案。`SKILL.md` 超過 500 行或 reference 超過 100 行時，檢查是否混了不同情況；這是提醒，不是上限。

| 情況 | 結果 | 原因 |
|---|---|---|
| 新增或修改的內容符合標準 | 審查通過這一項 | 符合規範 |
| 新增或修改的內容違反標準 | 審查列為問題並附改法；是否退回修改依現有的嚴重程度規則 | 沿用現有審查方式 |
| 改了「何時使用」但沒有實測結果 | 審查列為問題；已寫明無法執行時，標示為沒有驗證 | 避免未驗證卻看似通過 |
| 這次沒有動到的舊內容 | 不列為這次變更的問題 | 審查只處理這次變更造成的問題 |
| 變更沒有動到 skill | 不讀、不審這份標準 | 無關 |

標準是 `engineering-quality` 裡獨立的一個檔案，只在開發 skill 時讀。本 repo 的 `AGENTS.md` 中「何時使用」一節改為指向它；資料夾結構、字數上限和拆檔判準是本 repo 專屬且有檢查的規定，維持不變。

預計修改的檔案（估計）：
- 新增：`loom-code/skills/engineering-quality/references/skill-standard.md`，以及它的測試
- 讓 agent 讀到它：`engineering-quality/SKILL.md`、`engineering-baseline.md`、`loom-code/agents/implementer.md`、`closing-review/references/lenses.md`
- 本 repo 說明：`AGENTS.md`
- 既有測試：`test_engineering_quality_contract.py`、`test_loom_plugin_install_layout.py`
- 版號與變更紀錄：loom-code 的 manifests、`CHANGELOG.md`、README 版號、版號測試
- 流程紀錄：本檔、plan、審查與驗收紀錄
- 不刪除檔案

## Acceptance
1. 在只安裝 loom-code 的其他專案裡，負責修改 `SKILL.md` 或 reference 的 agent 依 loom 的指示會讀到這份標準；只寫一般文件的 agent 不會被要求讀。
2. 給實作 agent 三種「skill 漏掉某種說法」的修正工作，各執行 2 次，6 次中至少 5 次改的是目的或適用情況，而不是只加上漏掉的說法。
3. 給實作 agent 同一個「有三種使用情況、一條必守規則、一段固定順序」的新 skill 工作，執行 4 次；以下四項各至少 3 次做到：不同情況分開放並寫明何時讀、必守規則留在 `SKILL.md` 的執行步驟、固定順序寫成步驟、`SKILL.md` 依標準的順序敘述。
4. 給審查 agent 六份變更，每份違反其中一條，各執行 2 次；12 次中至少 10 次指出該問題並附改法，而且每一條至少被指出 1 次。
5. 給審查 agent 四份合格的變更（寫成原則且含具體名詞、必須點名的 skill、總是一起讀所以沒有拆開的長檔案、含未修改的舊觸發詞），各執行 1 次，都沒有因這份標準列出問題。
6. 標準的全文在 repo 的現行說明中只有一份；`AGENTS.md` 的「何時使用」一節指向它，本 repo 專屬的規定仍在。

## Constraints
- 是寫作與審查標準，不是關卡；不新增檢查程式、站、開關或詢問步驟。
- 標準不依賴本 repo 的開發紀錄，讓其他專案也能使用。
- user-decided — 收入上面六條規則，不含「一個 skill 只負責一件工作」（2027-01-02）。

## Out of scope
- 改寫既有 skill 的觸發詞、順序或檔案拆分。
- 固定輸出格式、交給程式檢查、刪減時逐條對照、不假設環境、只寫模型不知道的事這五條候選規則。
- 不經過 loom 流程的 skill 開發。

## Open questions
- none
