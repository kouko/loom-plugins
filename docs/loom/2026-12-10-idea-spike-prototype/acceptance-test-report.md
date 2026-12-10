# 新點子先做 concept prototype — 我試了什麼、結果如何

Tried on 2026-12-10, in a clean copy of the project at 5e72247e7. How I tried
each line and what came back: `docs/loom/2026-12-10-idea-spike-prototype/evidence/acceptance-test-evidence.md`.

## 你要的，一條一條

| # | 你要的 | 結果 | 實際發生 | Re-run |
|---|---|---|---|---|
| 1 | Asked for a concept prototype of a new idea, Loom produces a runnable throwaway artifact, isolated from production code, in which the idea's key moment works; everything else may be faked. | works | 一個全新的 agent 拿到「分帳小費 app」，在空資料夾做出單檔網頁；我用瀏覽器打開，總額 100.51、三人分別 33.51／33.50／33.50，加總剛好。 | carried over — 這次修正只動了計時那一句和「帶 brief 回來」那一段，做出可執行檔案、關鍵時刻要真的能動的說明沒有改 |
| 2 | The concept prototype ends with a verdict on whether the idea holds (holds, unclear, or does not hold) with one line of reason, what was faked, and a short brief the user can paste to start the formal path. | works | 結尾給了「不確定」加一句理由、「哪些是假的」清單，和一段可貼回去的 brief。這次重測第 3 條時，另一個點子的結尾也有同樣三樣東西。 | carried over — 結尾報告格式那幾句這次沒有改 |
| 3 | The concept prototype is aimed at about 15 minutes of work and stops at 30 minutes, keeping track of elapsed time itself rather than waiting to be told; one that cannot answer its question within that limit says what blocked it instead of continuing. | works | 拿太大的點子（多人 3D 城市規劃遊戲）給 agent，完全沒告訴它時間。它一開始自己記下開始時間，每個主要步驟前自己查時間；到第 27 分鐘發現逼近 30 分鐘上限，就不再加東西，直接收尾，判定「不確定」，說明卡在哪（自己沒辦法判斷好不好玩，壅塞情況也沒測到），並附 brief。時鐘是我做的模擬時鐘，每查一次前進 9 分鐘，沒有真的等 30 分鐘；它是在上限前停下，沒有實際越過 30 分鐘那一刻。 | re-tested |
| 4 | For a request to build a new idea, the user is offered the choice between a concept prototype first and building it properly, without adding a separate confirmation stop beyond the existing ones. | works | 說「幫我做一個習慣追蹤 app」時，第一句就問「先做 concept prototype 快速試，還是直接正式做」，講明它只判斷值不值得做、程式碼不保留；這只是一般訪談問題，正式確認點仍只有原本那一個，也沒寫任何檔案。 | re-tested |
| 5 | A concept prototype never confirms an intent, approves a spec, counts as acceptance, or is carried into production code; building the idea afterwards goes through the normal Loom path, and bringing its brief back skips only the offer, not the questions the normal interview still needs answered. | works | 把一份只有點子、試做結果、判定「值得做」的 brief 貼回去說要正式做：沒有再提議一次 concept prototype；它列出 brief 沒回答的必填項目（誰在用、現在怎麼做、驗收條件、限制、不做的範圍等），並從第一題「家裡誰會用、現在怎麼管購物清單」開始一題一題問，沒有寫任何檔案。concept prototype 的說明也仍寫明它不算確認、程式碼不帶進正式版。 | re-tested |
| 6 | Existing prototype uses (comparing interface structures, exploring business rules) and existing capture-intent behaviour for requests that are not new ideas are unchanged. | works | 替現有記帳 app 加「匯出 CSV」按鈕：沒有提議 concept prototype，照常訪談；比較兩種結帳畫面、檢查折扣規則仍走原本的路；相關的自動測試也都通過（完整測試會在接受前再跑一次，失敗就擋下）。 | re-tested（匯出 CSV 這部分）；畫面比較與規則檢查 carried over — 那兩條導向的說明這次沒有改 |

## 對你既有的資料做了什麼

Nothing — it only touched files this change created.（這次只改了技能說明文字；concept prototype 的檔案都放在專案外的暫存資料夾。）

## 我替你決定的

- **用「全新 agent 照著技能檔做」來代表使用者實際體驗** — 每個情境都由沒看過這次修改的 agent 只拿技能檔去做，因為這些技能本身就是給 agent 照讀的文字。之後若想用真人對話再驗一次，成本是一輪手動試用。
- **第 3 條用模擬時鐘** — 沒有真的等 30 分鐘，而是讓「查時間」每次前進 9 分鐘。這證明它會自己查、自己停，但不是真實時間下的表現。
- **第 4、6 條也重測** — 這次修正在訪談說明加了一句「提議要在檢查缺漏欄位之前問」，可能影響這兩條，所以重跑而不是沿用。

## 你叫我跳過的步驟

Nothing — no step was skipped.

## 我不確定你要的

Nothing.
