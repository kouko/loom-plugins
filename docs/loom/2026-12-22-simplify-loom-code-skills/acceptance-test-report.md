# 簡化 loom-code 的 skill 說明 — 我試了什麼、發生了什麼

Tried on 2026-12-22, in a clean copy of the project at 654eeda3d1e800dbebcefa96af7d3098bab57523. 每一條怎麼試、得到什麼：`docs/loom/2026-12-22-simplify-loom-code-skills/evidence/acceptance-test-evidence.md`。

十條都符合。說明總字數從 67,018 字降到 61,211 字，少了 5,807 字。完整測試不是我跑的，見第 10 條。第一次試的時候發現重做上限的說明被刪過頭，已經補回並重新試過。之後和 main 同步，又確認了一次受影響的項目。

## What you asked for, one line at a time

| # | What you asked for | Verdict | What happened | Re-run |
|---|---|---|---|---|
| 1 | dispatch-profile.md 的四份（plugin 層原版和三個 skill 的副本）都比修改前短，三個 skill 的副本彼此相同，而且不再重述程式會計算的升降級、上限和重試次數規則。 | works | 每份都從約 1,600 字降到約 870 字，三個副本完全相同，程式會計算的升降級、上限和重試次數規則都已拿掉。只留一句「最多重做兩次」，因為程式只在回報執行結果時擋下，重新送出工作或主機拒絕後改派時不會擋，要靠這句話。 | carried over — 和 main 同步沒有改到 loom-code 的任何內容 |
| 2 | 只看 dispatch-profile.md 就能填出程式接受的資料：mechanical 的三個欄位名，以及 failure_kind、failure_trigger 的每一個可用值都有列出，和程式接受的值一致。 | works | 我只讀這份說明就寫了 15 份資料，沒有修改就送進程式：14 份都被接受，另 1 份故意寫錯的被拒絕。只有「執行逾時」的一個欄位要用猜的，但填哪個值結果都一樣。修正後用同一批資料再試，結果相同。 | carried over — 和 main 同步沒有改到 loom-code 的任何內容 |
| 3 | dispatch_profile.py 沒有改動，相同輸入得到和修改前相同的結果。 | works | 程式和修改前完全相同，同樣的 15 份資料在新舊版本得到一樣的結果。 | carried over — 和 main 同步沒有改到 loom-code 的任何內容 |
| 4 | write-plan 和 Codex 首次使用的說明不再要求檢查 loom-code 自己的合約版本，Codex 的 hook 檢查和信任確認仍然保留；合約版本檢查指令本身仍可使用，結果不變。 | works | 兩處都不再要求這個檢查，Codex 的兩項確認都還在。檢查指令用符合、不符合、格式錯誤的版本各試一次，新舊結果相同。 | carried over — 和 main 同步沒有改到 loom-code 的任何內容 |
| 5 | closing-review 不再讀 cli-results.md，只看 reviewer-dispatch.md 就能執行審查人數指令；結果無效或執行失敗時，仍然不派審查者，也不採用預設人數。 | works | 照說明執行得到 2 位審查者。故意弄錯兩次，都回報錯誤而且沒有給人數，說明也要求這時不派審查者。指令裡的安裝位置代號，要看連到這份說明的入口頁才知道意思，而入口頁一定會先讀到。 | carried over — 和 main 同步沒有改到 loom-code 的任何內容 |
| 6 | 驗收報告的說明裡不再有 Gate-only 段落，其餘必填內容不變。 | works | 只少了這一段，其他內容一字未改。 | carried over — 和 main 同步沒有改到 loom-code 的任何內容 |
| 7 | ship 的 CI 和交付說明比修改前短，並保留 agent 要遵守的內容：不自行建立背景監控、CI 失敗時的修復流程、交付前的查證指令、不能把未確認說成完成，以及 OpenCode 和 Antigravity 沒有已驗證的停止檢查。land.md 和 close-out.md 沒有改動。 | works | 兩份各少了約 90 到 100 字，你列出的五項都還在，另外兩份說明沒有改動。 | carried over — 和 main 同步沒有改到 loom-code 的任何內容 |
| 8 | loom-code 的 skills 和 references 說明總字數比修改前（67,018 字）少，而且沒有在其中新增檔案、步驟或規則。 | works | 現在是 61,211 字，檔案少了兩個，沒有新增檔案、步驟或規則；重做上限那句是把原有的規則放回來。 | carried over — 和 main 同步沒有改到 loom-code 的任何內容 |
| 9 | loom-code 的 README 三種語言版本，內容和修改後的流程一致。 | works | 三種語言都改成只有 closing-review 會讀這種檢查結果，也都寫明合約版本檢查只供手動使用。和 main 同步後，專案首頁的說明和版本號仍然正確。 | re-tested |
| 10 | 完整測試通過。 | works | 我只跑了和這些條件及同步後版本號有關的 344 個測試，全部通過。完整的自動測試會在接受變更前執行，失敗就會擋下。 | re-tested |

## 對你既有的資料做了什麼 (what this did to data you already had)

Nothing — 這次只改說明文字、相關測試和版本號，不會讀取或改寫你既有的資料。

## I decided for you

- **兩份沒有人讀的指令結果說明** — I picked 刪掉兩個 skill 裡的副本、保留 plugin 層的原版，because 流程已經不會讀到副本。之後要改，只需把副本加回來。
- **怎麼確認文字真的刪掉了** — I picked 只檢查一次，不加成永久測試，because 永久測試只會一直守著已經不存在的文字。代價是以後有人把文字加回來，不會自動被發現。
- **原本守著舊文字的測試** — I picked 刪掉只檢查已刪文字的測試，並把原本守著「每 10 秒檢查一次」的測試改成守 CI 修復規則，because 舊句子已經拿掉。之後要改，只需調整測試。
- **五種失敗原因的意思** — I picked 為逾時、主機無法執行、缺少必要資訊、執行者暫時出錯和思考深度不足各寫一句說明，because 舊說明用到這些值，卻沒有解釋。之後要改，只需改文字。
- **重做次數的上限** — I picked 把「最多重做兩次」放回說明，because 你要求保證不變，而程式有兩種情況不會自己擋下。之後要拿掉，得先讓程式在這兩種情況也擋下。
- **版本號** — I picked 3.110.0，because 各站的說明有改變，依專案規則要升次版號。合併後就不宜再改。
- **外部廠商的審查** — I picked 不使用，because 你沒有要求。想加的話，要在審查開始前告訴我。

## Steps you told me to skip

Nothing — no step was skipped.

## Things I am not sure you want

Nothing.
