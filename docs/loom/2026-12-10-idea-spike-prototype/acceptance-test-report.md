# 新點子先做 concept prototype — 我試了什麼、結果如何

Tried on 2026-12-10, in a clean copy of the project at 21a8238fe. How I tried
each line and what came back: `docs/loom/2026-12-10-idea-spike-prototype/evidence/acceptance-test-evidence.md`.

（表格「你要的」一欄照原文引用 intent 的 Acceptance，所以保留原本的用詞；這個模式現在的名字是 concept prototype。）

## 你要的，一條一條

| # | 你要的 | 結果 | 實際發生 | Re-run |
|---|---|---|---|---|
| 1 | Asked to try out a new idea quickly, Loom produces a runnable throwaway artifact, isolated from production code, in which the idea's key moment works; everything else may be faked. | works | 一個全新的 agent 拿到「分帳小費 app 想快速試試」，被導到新的 concept prototype 說明，在空資料夾做出單檔網頁；我用瀏覽器打開，總額 100.51、三人分別 33.51／33.50／33.50，加總剛好。 | re-tested |
| 2 | The try-out ends with a verdict on whether the idea holds (holds, unclear, or does not hold) with one line of reason, what was faked, and a short brief the user can paste to start the formal path. | works | 同一次 concept prototype 結尾給了「不確定」加一句理由（太簡單，看不出比手機計算機好在哪）、「哪些是假的」清單，和一段可貼回去的 brief。 | re-tested |
| 3 | The try-out is aimed at about 15 minutes of work and stops at 30 minutes; one that cannot answer its question within that limit says what blocked it instead of continuing. | works | 拿太大的點子去做並告訴 agent 已過 34 分鐘，它停下、說明卡在交通模擬、判定「不確定」並附 brief。時間是設定出來的，不是真的等了 30 分鐘。 | carried over — 改名沒動到 15／30 分鐘與停下說明卡點的那幾句 |
| 4 | For a request to build a new idea, the user is offered the choice between a quick try-out first and building it properly, without adding a separate confirmation stop beyond the existing ones. | works | 說「幫我做一個習慣追蹤 app」時，第一句就問「先做 concept prototype 快速試，還是直接正式做」，講明它只判斷值不值得做、程式碼不保留；這只是一般訪談問題，正式確認點仍只有原本那一個，也沒寫任何檔案。 | re-tested |
| 5 | A try-out never confirms an intent, approves a spec, counts as acceptance, or is carried into production code; building the idea afterwards goes through the normal Loom path. | works | 把 concept prototype 的 brief 貼回去說要正式做，沒有再提議一次，直接進入一般的需求訪談；concept prototype 的說明也仍寫明它不算確認、程式碼不帶進正式版。 | re-tested |
| 6 | Existing prototype uses (comparing interface structures, exploring business rules) and existing capture-intent behaviour for requests that are not new ideas are unchanged. | works | 比較兩種結帳畫面、檢查折扣規則仍走原本的路；修 bug，以及替現有記帳 app 加匯出 CSV 按鈕，都照常訪談、沒有提議 concept prototype；相關的自動測試也都通過（完整測試會在接受前再跑一次，失敗就擋下）。 | carried over — 改名沒動到畫面比較、規則檢查的導向，也沒動到「哪些請求不提議」的那幾句 |

## 對你既有的資料做了什麼

Nothing — it only touched files this change created.（這次只改了技能說明文字；concept prototype 的檔案都放在專案外的暫存資料夾。）

## 我替你決定的

- **用「全新 agent 照著技能檔做」來代表使用者實際體驗** — 每個情境都由沒看過這次修改的 agent 只拿技能檔去做，因為這些技能本身就是給 agent 照讀的文字。之後若想用真人對話再驗一次，成本是一輪手動試用。

## 你叫我跳過的步驟

Nothing — no step was skipped.

## 我不確定你要的

- intent 的 Acceptance 原文仍用舊名稱描述這個模式；要不要也把 intent 的用詞改成 concept prototype？
