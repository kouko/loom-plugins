# 把 dbt-model-style 併入 coding-style — 我試了什麼、結果如何

Tried on 2026-12-16, in a clean copy of the project at 3588fed5a64713975ce93c4c61eb2911cbab2673. 每一條怎麼試、回來什麼：`docs/loom/2026-12-13-merge-dbt-model-style-into-coding-style/evidence/acceptance-test-evidence.md`。

這是修正後的重測。主線先合進了另一個改寫 coding-style 說明文字的變更，這條分支把 dbt 的部分重新接到新的說明上，所以第 1、2、4 條重新完整試過一次。

## 你要求的，一條一條看

| # | 你要求的 | 結果 | 實際發生了什麼 | Re-run |
|---|---|---|---|---|
| 1 | coding-style 的 skill 資料夾內含 dbt-model-style 的全部規則、範例 model、自我檢查清單與檔頭檢查程式，且 coding-style 的 SKILL.md 指示寫 dbt model 時要讀哪些檔、跑哪個檢查。 | works | 規則、範例、清單、檢查程式都還在 coding-style 裡，除了規則檔裡一個連結改成新位置，其餘內容與原本完全一樣；主線改寫後的 coding-style 主說明仍明寫「寫 dbt model 先讀規則全文」，另外點名兩份輔助說明，並在自我檢查段點名要跑的檢查清單和檔頭檢查程式；涵蓋這條的測試通過，完整測試套件會在接受這個變更之前執行，失敗就擋下。 | re-tested |
| 2 | 一個只讀 coding-style（不讀 dbt-model-style）的全新 agent，被要求寫一個 dbt model 時，寫出的 model 符合 dbt 規範的核心規則（`final` CTE 無邏輯與無別名、引用上游的 CTE 大寫並 `SELECT *`、欄位註解寫商業定義），並實際跑 coding-style 內附的檔頭檢查程式且通過。 | works | 在新版本上另找兩個全新 agent（一個用英文要一個 mart、一個用中文要一個 intermediate model），只看 coding-style，各自寫出的 model 三條核心規則都符合，兩個都自己跑了 coding-style 內附的檔頭檢查並通過，我再跑一次也通過。 | re-tested |
| 3 | 對同一批 dbt model 檔案，coding-style 內附的檔頭檢查程式與 dbt-model-style 原本的檔頭檢查程式給出相同的結果（相同的通過／失敗與相同的錯誤）。 | works | 上次用 11 個 model 檔、17 種跑法比過，兩支程式結果完全相同；這次修正沒有動到任何一支檢查程式，兩支仍逐位元相同，我另外抽 6 種跑法再比一次，也全部相同。 | carried over — 修正沒有改動兩支檢查程式，它們在新版本上仍逐位元相同（另抽 6 種跑法重比，全部相同） |
| 4 | dbt-model-style 仍然存在，用它寫 dbt model 的行為與合併前相同。 | works | dbt-model-style 的每個檔案與合併前、也與主線完全相同，它自己的測試通過；在同時裝了兩個 plugin 的 Claude Code 裡請它檢查一個 dbt model，coding-style 的說明改過之後，叫起來的仍是 dbt-model-style。 | re-tested |

## 對你既有的資料做了什麼

沒有——這個變更只新增了 coding-style 裡的檔案並修改 coding-style 的說明、版號與一個測試，dbt-model-style 和你既有的 dbt 專案都沒有被讀寫；測試用的 dbt 專案都是我在專案外另建的臨時資料夾。

## 我替你決定的事

- **怎麼在乾淨環境「裝」這個版本** — 說明裡的安裝指令會裝到已發佈的版本而不是這條分支，所以我改成直接從乾淨副本載入這兩個 plugin。日後要驗證已發佈的版本，就得等合併後再照說明安裝一次。
- **第 4 條怎麼證明「行為相同」** — dbt-model-style 的檔案一個位元都沒變，所以我沒有另找 agent 用它寫一次 model，而是比對檔案、跑它的測試，再確認 dbt 請求仍會叫起它。若你認為「行為」還包括它和 coding-style 同時被叫起時的互動，這部分沒有測。
- **第 3 條沿用上次的結果** — 這次修正沒有碰兩支檢查程式，所以沒有重做 17 種跑法的完整比對，只確認它們仍逐位元相同並抽 6 種跑法重比。
- **試驗用的模型** — 這台機器預設的模型叫不起來，所以叫起 Claude Code 的那兩次試驗改用 Sonnet；這只影響「技能清單長什麼樣」和「dbt 請求叫起誰」這兩項觀察。

## 你叫我跳過的步驟

沒有——沒有任何步驟被跳過。

## 我不確定你要不要的事

- Claude Code 的技能清單仍把 coding-style 的說明截短在「Define cross-language comment and interface…」，「寫 dbt model 也用這個」那半句看不到；兩個 skill 並存時沒問題（會叫起 dbt-model-style），但之後刪掉 dbt-model-style 時，coding-style 可能不會被 dbt 請求自動叫起。要不要現在就把 dbt 字眼移到說明的前面？
- 搬過去的規則檔和檢查程式裡還有兩處文字沿用 dbt-model-style 的說法（例如「這個 SKILL.md 所在的資料夾」），因為要求兩份逐字一致才保留；agent 照樣找得到檔案。要在刪掉 dbt-model-style 那一步再一起改嗎？
- coding-style 主說明裡「MUST/SHOULD/MAY 的意思照 dbt-model-style」這句是主線原本就有的，刪掉 dbt-model-style 時這句會指向一個不存在的地方。要在那一步一起改嗎？
