# 把 dbt-model-style 併入 coding-style — 我試了什麼、結果如何

Tried on 2026-12-13, in a clean copy of the project at 86482c0a34492c39db8870525a1d2720c44c2cea. 每一條怎麼試、回來什麼：`docs/loom/2026-12-13-merge-dbt-model-style-into-coding-style/evidence/acceptance-test-evidence.md`。

## 你要求的，一條一條看

| # | 你要求的 | 結果 | 實際發生了什麼 | Re-run |
|---|---|---|---|---|
| 1 | coding-style 的 skill 資料夾內含 dbt-model-style 的全部規則、範例 model、自我檢查清單與檔頭檢查程式，且 coding-style 的 SKILL.md 指示寫 dbt model 時要讀哪些檔、跑哪個檢查。 | works | 規則、範例、清單、檢查程式都在 coding-style 裡，除了規則檔裡一個連結改成新位置，其餘內容與原本完全一樣；coding-style 的主說明明寫「寫 dbt model 先讀規則全文」，並點名要跑的檢查清單和檔頭檢查程式；涵蓋這條的測試通過，完整測試套件會在接受這個變更之前執行，失敗就擋下。 | — |
| 2 | 一個只讀 coding-style（不讀 dbt-model-style）的全新 agent，被要求寫一個 dbt model 時，寫出的 model 符合 dbt 規範的核心規則（`final` CTE 無邏輯與無別名、引用上游的 CTE 大寫並 `SELECT *`、欄位註解寫商業定義），並實際跑 coding-style 內附的檔頭檢查程式且通過。 | works | 兩個全新 agent（一個用英文要一個 mart、一個用中文要一個 intermediate model）只看 coding-style，各自寫出的 model 三條核心規則都符合，而且兩個都自己跑了 coding-style 內附的檔頭檢查並通過，我再跑一次也通過。 | — |
| 3 | 對同一批 dbt model 檔案，coding-style 內附的檔頭檢查程式與 dbt-model-style 原本的檔頭檢查程式給出相同的結果（相同的通過／失敗與相同的錯誤）。 | works | 用 11 個 model 檔（3 個正確、8 個各壞一種方式），以 17 種方式分別跑兩支檢查程式，通過／失敗、錯誤訊息、結束代碼全部一模一樣。 | — |
| 4 | dbt-model-style 仍然存在，用它寫 dbt model 的行為與合併前相同。 | works | dbt-model-style 的每個檔案與合併前完全相同，它的檢查程式照常運作、它自己的測試通過，而且在同時裝了兩個 plugin 的 Claude Code 裡請它檢查一個 dbt model，叫起來的仍是 dbt-model-style。 | — |

## 對你既有的資料做了什麼

沒有——這個變更只新增了 coding-style 裡的檔案並修改 coding-style 的說明與版號，dbt-model-style 和你既有的 dbt 專案都沒有被讀寫；測試用的 dbt 專案都是我在專案外另建的臨時資料夾。

## 我替你決定的事

- **怎麼在乾淨環境「裝」這個版本** — 說明裡的安裝指令會裝到已發佈的版本而不是這條分支，所以我改成直接從乾淨副本載入這兩個 plugin。日後要驗證已發佈的版本，就得等合併後再照說明安裝一次。
- **第 4 條怎麼證明「行為相同」** — dbt-model-style 的檔案一個位元都沒變，所以我沒有另找 agent 用它寫一次 model，而是比對檔案、跑它的檢查程式與測試，再確認 dbt 請求仍會叫起它。若你認為「行為」還包括它和 coding-style 同時被叫起時的互動，這部分沒有測。
- **有一次試驗不算數** — 第一次請 Claude Code「寫一個 dbt model」時，被另一個「先確認需求」的流程攔下，沒走到任何風格規範，所以我改用「檢查一個 dbt model」再試；只有後者列為證據。

## 你叫我跳過的步驟

沒有——沒有任何步驟被跳過。

## 我不確定你要不要的事

- Claude Code 的技能清單會把 coding-style 的說明截短，剛好截掉「寫 dbt model 也用這個」那半句；兩個 skill 並存時沒問題（會叫起 dbt-model-style），但之後刪掉 dbt-model-style 時，coding-style 可能不會被 dbt 請求自動叫起。要不要現在就把 dbt 字眼移到說明的前面？
- 搬過去的規則檔和檢查程式裡還有兩處文字沿用 dbt-model-style 的說法（例如「這個 SKILL.md 所在的資料夾」），因為要求兩份逐字一致才保留；agent 照樣找得到檔案。要在刪掉 dbt-model-style 那一步再一起改嗎？
