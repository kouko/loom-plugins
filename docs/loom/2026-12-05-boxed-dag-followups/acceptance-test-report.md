# 框內 DAG 收尾 — 我試了什麼、發生什麼事

Tried on 2026-12-05, in a clean copy of the project at beeb4c736f693f7eb341d190a733d8aae56b46f0. How I tried each line and what came back: `docs/loom/2026-12-05-boxed-dag-followups/evidence/acceptance-test-evidence.md`.

## 你要求的事，一條一條看

| # | 你要求的事 | 判定 | 發生了什麼 | 重測 |
|---|---|---|---|---|
| 1 | `docs/loom/memory/word-context-for-v-glyphs-lives-in-one-shared-predicate.md` 的差異比對計數敘述與 change 2026-12-04-visualization-boxed-dag-nodes 證據檔記錄的輸入計數一致（或移除該括號計數）；sources 線同時記錄修正 commit（0a193d635）與窄化 commit（1caee2aa7）。 | works | 計數已改成與證據檔記錄一致的說法（破損圖輸入嵌在記錄的 23/24 輸入差異比對裡），引用的兩個 commit 都真實存在、訊息與各自角色相符。 | re-tested |
| 2 | `loom-workflow/skills/loom-visualization/references/node-structure.md` 的 width budget 段落加上範圍限定，與 template 12 不再矛盾：40-cell 預設屬於產生器 payload，template 12 的框內樣式在寬度上限內換行到框寬；現有 pin（`test_references.py` 要求該檔含字串 "40" 與 "width budget"）仍通過。 | works | 寬度預算段落已加上範圍限定、與 template 12 的敘述互相一致；該檔的 30 支 pin 測試全部通過。 | re-tested |
| 3 | `docs/loom/memory/` 新增一條目記錄框寬裁量與使用者 2026-12-05 的延後決定，`index.md` 有對應行；該條目在 change store 之外可被檢索到。 | works | 新條目存在且格式合法，index 有對應行，store 驗證通過，而且在舊 change 的 store 之外檢索得到。 | re-tested |
| 4 | 完整 package suite 通過；loom-workflow 版號依 repo 規則 bump（patch）、CHANGELOG 加區段、三份 loom-workflow README 與 root README 的版本字串同步。 | works | 版號 5.31.1 在四個 manifest、三份 loom-workflow README、root README 與 CHANGELOG 全部一致，版號 pin 測試在新 commit 通過；完整 package suite 已由 build 階段在同一 commit 重跑通過（exit 0），驗收前仍由「失敗即擋下」的自動測試套件把關。 | re-tested |

## 修正之後的重新驗收

第一次驗收之後，這個 change 又疊了兩個修正 commit（1d6474f24 到 beeb4c736）：一個幫 intent 檔補上結尾換行——文字內容零變動，只修掉一個會讓版本指紋檢查誤擋的檔案結尾問題；另一個新增一支記錄該陷阱的 memory 條目（不是驗收表面）。我逐檔確認過這兩個 commit 的差異：四條驗收線涉及的檔案位元組零變動。四條線仍在新 commit 的乾淨複本上各自重試一遍，結果與第一次相同（上表四列全部 works）。完整 package suite 在 build 階段於同一新 commit 重跑通過（exit 0）。

## 對你既有的資料做了什麼

這個 change 改到了 repo 裡你已經有的文件內容：既有 memory 條目的計數與引用文字、skill reference 的寬度預算段落、memory index 新增的一行（該檔是產生檔，驗證器會保證它與重新產生的結果完全相同）、以及 loom-workflow 的版本 metadata（5.30.0 升到 5.31.1，含 manifest、README、CHANGELOG 與一支版號 pin 測試）。修正輪只多動了三處：intent 檔補一個結尾換行（文字零變動）、memory store 新增一支記錄該陷阱的條目、以及 index 對應的新增一行。舊形式全部留在 git 歷史裡（合併前的 main 即可讀回），不需要另外的備份。這次驗收在乾淨複本進行，碰不到你真正的資料——這個 change 也只改 repo 內已 commit 的文字，不碰任何外部資料。

## 我替你決定的事

- **寬度預算段落的新措辭** — build 階段自行決定（plan 有記錄）：沿用 template 12 自己的範圍限定句意來寫 reference 端。之後改這段措辭不會動到任何測試——指名的檢查只認 "40" 與 "width budget" 兩個字串。
- **新 memory 條目的結構** — build 階段自行決定：照 memory store 慣例的英文格式（含 Why / How to apply 兩段）。不合格式的條目會被驗證器擋下，要改就得照格式重寫。
- **store 驗證器改用 repo 自帶版本** — 指派建議用已安裝 plugin 的 5.31.1 版腳本，但這台機器的外掛快取只到 5.30.0；我改跑受測 commit 自帶的同一支腳本——驗證的正是交付狀態本身的 store，比對舊安裝更貼近你要驗的東西。
- 主 agent 沒有駁回任何 important 或更嚴的審查發現；對抗測試只留兩個 nit，均未達需上報的門檻。

## 你要我跳過的步驟

沒有——沒有任何步驟依你的指示被跳過。

## 我不確定你想知道的事

沒有。
