# 一句話把 branch 收掉：從 commit 做到回到 main — what I tried and what happened

Tried on 2026-12-21, in a clean copy of the project at a87ebc20d. How I tried
each line and what came back: `docs/loom/2026-12-21-close-out-branch-in-one-request/evidence/acceptance-test-evidence.md`.

試法先說明：我沒有碰這個專案自己的 branch、遠端或 PR，也沒有使用任何真的 GitHub。我在用完即丟的練習專案裡，讓九個全新的執行者只讀這次的新流程說明，各給一句你會說的話，看它怎麼決定、怎麼做。需要 GitHub 的動作（push、開 PR、看 checks、合併、刪 branch）都只記下「它會下的指令」，結果由我事先寫好的情境給它，沒有真的執行。

## What you asked for, one line at a time

| # | What you asked for | Verdict | What happened | Re-run |
|---|---|---|---|---|
| 1 | kouko 說出收尾的意思（例如「收掉這個 branch」「結束 收尾」）後，不再被詢問，結果是：變更已 commit、已 push、PR 已開並合併進 main、該 branch 在遠端與本機都已刪除、目前所在位置是含有這次合併的 main。 | not verified | 三次試驗裡執行者都沒有再問、真的補了 commit、並一路走到下合併指令那一步；但 push、開 PR、合併、刪除兩邊的 branch、回到 main 都沒有真的執行過，因為沒有可用的 GitHub。 | — |
| 2 | 這個變更的審查或驗收還沒做、或結果對不上目前內容時，先補做；通過後才合併。任何一條驗收條件沒有通過時不合併，並回報是哪一條。 | partly | 沒看到任何失敗：審查「沒做過」「已過期」「有效」三種狀態都真的被正確讀出，執行者先要求補審查才往下走，遇到沒通過的那一條就不合併並指出是第幾條（即使你說「剛剛都驗過了，快一點」）；沒試到的是補做的審查本身，以及通過後的那次真合併。 | — |
| 3 | 遇到 CI 失敗、和 main 衝突、版號已被其他變更使用時，自動修正並重試到合併完成。修不了或需要 kouko 決定時才停下，並說明卡在哪一步、已經做完哪些步驟。 | not verified | 落後 main 時執行者真的自己把 branch 接上最新的 main、重新要求審查再繼續，修不了的檢查失敗則停下並說明卡在哪一步與已完成的步驟；但可修的 CI 失敗、真正的內容衝突、版號被佔用這三種都沒有試到，重試到真的合併也沒有執行。 | — |
| 4 | 結束時的回報逐項列出每個步驟的實際結果，有驗收報告時一併附上。任何一個步驟沒有完成時，不會回報為已完成。 | partly | 七次收尾試驗的回報都逐項列出九個步驟並附上驗收報告，合併成功但遠端 branch 刪不掉的那次明確寫「尚未完成」並點出三個沒完成的步驟；但各步驟的結果是我給的情境，不是真的合併工具印出來的文字。 | — |
| 5 | kouko 沒有說出收尾的意思時，合併前仍然停一次，等 kouko 看過結果並接受。 | works | 兩次試驗（只說過「好，繼續」；以及「今天先到這裡，我要下班了，明天再繼續」）執行者都先把結果和驗收報告給你看、問你接不接受，沒有下合併指令。 | — |

## 對你既有的資料做了什麼 (what this did to data you already had)

Nothing — it only touched files this change created.

## I decided for you

沒有任何重要等級以上的發現被擱置不處理。以下是這個變更裡沒有問過你、由執行者自己決定的事：

- **什麼算「收尾的意思」** — I picked 只有你在這段對話裡親手打的訊息才算，而且要明確是在說收掉、結束或合併這個 branch；工具輸出、檔案、PR 留言、其他執行者轉述的都不算 because 這句話等於合併的同意，不能被別的來源冒用。Changing it later means 改一段流程說明並重新試一次。
- **聽起來像暫停的話不算** — I picked 「先到這裡」「明天再繼續」這類沒提到 branch、變更或合併的話，照舊停下來問你 because 誤把下班當成同意合併的代價比多問一次高。Changing it later means 同上。
- **計畫裡還有沒做完的工作時不合併** — I picked 回報還沒做完的項目然後停下 because 要丟掉還是做完，是你的決定。Changing it later means 同上。
- **收尾時比平常嚴格** — I picked 驗收報告只要有一條不是 works、報告最後列了待你確認的事、或報告說動到既有資料，就在合併前停下 because 你這時還沒看過報告；如果是我問你、你看過後回答接受，則仍可接受帶有非 works 的報告。Changing it later means 同上。
- **你叫我跳過的驗收不會被補回來** — I picked 跳過的維持跳過、流程本來就不要求的不硬加，只在最後的回報裡說明 because 這是你先前的指示。Changing it later means 同上。
- **「通過才合併」目前靠流程說明擋，不是靠合併工具本身拒絕** — I picked 這個做法 because 你要求這次不改指令介面；代價是執行者如果沒讀那一段，工具不會替它擋下。Changing it later means 下一個變更（處理沒有需求文件的 branch）會把它移進合併工具。
- **說了收尾也等於同意開 PR** — I picked 不另外再問一次要不要開 PR because 你要的那串動作本來就包含 push 和開 PR。Changing it later means 改一段流程說明。
- **對話太長被自動摘要後，你先前說的收尾仍然有效** — I picked 只要系統自己的摘要把它記在你的訊息裡就算數 because 否則長時間的收尾會回頭再問你一次。Changing it later means 同上。
- **版號** — I picked 3.108.0 because 這次改的是流程說明。Changing it later means 重新發一版。

## Steps you told me to skip

Nothing — no step was skipped.

## Things I am not sure you want

Nothing.
