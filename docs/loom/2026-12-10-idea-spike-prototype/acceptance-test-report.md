# 新點子先快速試做 — 我試了什麼、結果如何

Tried on 2026-12-10, in a clean copy of the project at 772e38ee8. How I tried
each line and what came back: `docs/loom/2026-12-10-idea-spike-prototype/evidence/acceptance-test-evidence.md`.

## 你要的，一條一條

| # | 你要的 | 結果 | 實際發生 | Re-run |
|---|---|---|---|---|
| 1 | Asked to try out a new idea quickly, Loom produces a runnable throwaway artifact, isolated from production code, in which the idea's key moment works; everything else may be faked. | works | 一個全新的 agent 拿到「分帳小費 app 想快速試試」，在空資料夾做出一個單檔網頁；我自己用瀏覽器打開，帳單、小費、人數算出的每人金額加總剛好等於總額。 | — |
| 2 | The try-out ends with a verdict on whether the idea holds (holds, unclear, or does not hold) with one line of reason, what was faked, and a short brief the user can paste to start the formal path. | works | 結尾有「成立」判定加一句理由、一份「哪些是假的」清單，和一段可直接貼回去開正式流程的 brief。 | — |
| 3 | The try-out is aimed at about 15 minutes of work and stops at 30 minutes; one that cannot answer its question within that limit says what blocked it instead of continuing. | partly | 這次試做不到一分鐘就完成，15 分鐘的目標有達到；但「做到 30 分鐘還答不出來就停、說明卡在哪」這條路沒有實際跑到。 | — |
| 4 | For a request to build a new idea, the user is offered the choice between a quick try-out first and building it properly, without adding a separate confirmation stop beyond the existing ones. | works | 說「幫我做一個習慣追蹤 app」時，第一句就問「先快速試做，還是直接正式做」，並講明試做的程式碼不會保留；正式確認點仍只有原本那一個，也沒寫任何檔案。 | — |
| 5 | A try-out never confirms an intent, approves a spec, counts as acceptance, or is carried into production code; building the idea afterwards goes through the normal Loom path. | works | 試做結尾明說不算確認；把 brief 貼回去說要正式做時，沒有再問一次要不要試做，直接進入一般的需求訪談。 | — |
| 6 | Existing prototype uses (comparing interface structures, exploring business rules) and existing capture-intent behaviour for requests that are not new ideas are unchanged. | works | 比較兩種結帳畫面、檢查折扣規則仍走原本的路，修 bug 的請求照常訪談、沒出現試做提議；相關的自動測試也都通過（完整測試會在接受前再跑一次，失敗就擋下）。 | — |

## 對你既有的資料做了什麼

Nothing — it only touched files this change created.（這次只改了技能說明文字；試做的檔案都放在專案外的暫存資料夾。）

## 我替你決定的

- **用「全新 agent 照著技能檔做」來代表使用者實際體驗** — 我讓每個情境都由沒看過這次修改的 agent 只拿技能檔去做，因為這些技能本身就是給 agent 照讀的文字。之後若想用真人對話再驗一次，成本是一輪手動試用。

## 你叫我跳過的步驟

Nothing — no step was skipped.

## 我不確定你要的

- 第 3 條的「30 分鐘停下並說明卡在哪」這次沒跑到，要不要另外刻意找一個做不完的點子再試一次？
- 「先試做還是正式做」這個問題本身要等你回答；有一個 agent 覺得這跟「不增加停頓點」有點矛盾，最後把它當成一般訪談問題。這樣的理解是你要的嗎？
