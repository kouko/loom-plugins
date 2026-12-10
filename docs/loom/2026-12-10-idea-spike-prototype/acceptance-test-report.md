# 新點子先做 concept prototype — 我試了什麼、結果如何

Tried on 2026-12-10, in a clean copy of the project at a11322854. How I tried each line and what came back: `docs/loom/2026-12-10-idea-spike-prototype/evidence/acceptance-test-evidence.md`.

## 你要的，一條一條

| # | 你要的 | 結果 | 實際發生 | Re-run |
|---|---|---|---|---|
| 1 | Asked for a concept prototype of a new idea, Loom produces a runnable throwaway artifact, isolated from production code, in which the idea's key moment works; everything else may be faked. | works | 新 agent 在空資料夾內做出單一可執行網頁；分帳含小費的總額與每人分攤額顯示正確（例如 1000 元加 15% 小費變 1150 元，四人各付 287.50）；我親自執行確認了關鍵時刻確實可動，其餘皆用假資料，專案內沒有一個檔案被改動。 | re-tested |
| 2 | The concept prototype ends with a verdict on whether the idea holds (holds, unclear, or does not hold) with one line of reason, what was faked, and a short brief the user can paste to start the formal path. | works | 結尾的短報告包含「持有／不明確／不成立」判定與一句理由、哪些是假的清單、以及可以貼回正式流程開始用的 brief；這四項在說明文字中都有寫明，並由已通過的測試鎖定，一次完整跑過也確實產出這三樣。 | re-tested |
| 3 | The concept prototype is aimed at about 15 minutes of work and stops at 30 minutes, keeping track of elapsed time itself rather than waiting to be told; one that cannot answer its question within that limit says what blocked it instead of continuing. | works | 目標 15 分鐘、上限 30 分鐘；agent 自己記起始時間、每個主要步驟前自己查時間，接近上限時就停下並說明卡在哪，沒有等別人說停（用的是模擬時鐘，未真的等 30 分鐘，30 分鐘那一刻的確切越界也沒被演練）。 | re-tested |
| 4 | For a request to build a new idea, the user is offered the choice between a concept prototype first and building it properly, without adding a separate confirmation stop beyond the existing ones. | works | 說「幫我做一個習慣追蹤 app」時，第一句就問「先做 concept prototype 快速試，還是直接正式做」，講明它只判斷值不值得做、程式碼不保留；這只是一般訪談問題，正式確認點仍只有原本那一個，也沒寫任何檔案。 | re-tested |
| 5 | A concept prototype never confirms an intent, approves a spec, counts as acceptance, or is carried into production code; building the idea afterwards goes through the normal Loom path, and bringing its brief back skips only the offer, not the questions the normal interview still needs answered. | works | 把一份只有點子、試做結果、判定「值得做」的 brief 貼回去說要正式做：沒有再提議一次 concept prototype；它列出 brief 沒回答的必填項目並從第一題開始一題一題問，沒有寫任何檔案；說明仍寫明概念原型不算確認、不算驗收、程式碼不帶進正式版。 | re-tested |
| 6 | Existing prototype uses (comparing interface structures, exploring business rules) and existing capture-intent behaviour for requests that are not new ideas are unchanged. | works | 加「匯出 CSV」按鈕到現有記帳 app：沒有提議 concept prototype，照常訪談；比較兩種結帳畫面、檢查折扣規則仍走原本的路；對不是新點子的請求不提議概念原型。 | re-tested |

## 對你既有的資料做了什麼

Nothing — it only touched files this change created.（這個改動只改技能說明文字；概念原型的產物都產在專案外的暫存資料夾，使用者已有的資料沒有被讀取或改寫。）

## 我替你決定的

- **用「全新 agent 照著技能檔做」來代表使用者實際體驗** — 這類技能本身就是給 agent 照讀的文字，所以我讓沒看過這次改動的 agent 只拿乾淨複本裡的技能檔去完成每個情境，再記錄發生了什麼。之後若想用真人對話再驗一次，成本是一輪手動試用。
- **第 3 條用模擬時鐘** — 沒有真的等 30 分鐘；我讓 agent 自備一個每查詢一次就往前九分鐘的模擬 `date`，這證明它會自己查時間、在上限前停下，但不是真實時間下的表現。
- **完整套件測試留給 finalize-review** — 這裡只跑涉及每條驗收線的測試（46 項通過）；完整套件測試會在接受前再跑一次，失敗就會擋下證書。

## 你叫我跳過的步驟

Nothing — no step was skipped.

## 我不確定你要的

Nothing.
