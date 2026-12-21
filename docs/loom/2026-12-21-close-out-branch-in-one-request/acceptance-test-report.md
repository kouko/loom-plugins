# 一句話把 branch 收掉：從 commit 做到回到 main — what I tried and what happened

Tried on 2026-12-21, in a clean copy of the project at 3877c15d0. How I tried
each line and what came back: `docs/loom/2026-12-21-close-out-branch-in-one-request/evidence/acceptance-test-evidence.md`.

試法先說明：這是修正後的重測。我沒有碰這個專案自己的 branch、遠端或 PR，也沒有連到任何真的 GitHub。這次合併工具的收尾模式是在用完即丟的練習專案裡真的執行的，它擋不擋合併都是實際結果。需要 GitHub 的動作（push、開 PR、看 checks、GitHub 上的合併與刪 branch）仍然只記下會下的指令，結果由我事先寫好的情境提供。合併與清理的效果，是由我寫的替身程式在本機的練習遠端上做出來的。另外有十二個全新的執行者，各自只讀新版流程說明，再收到一句你會說的話，我看它們怎麼決定、怎麼做。

## What you asked for, one line at a time

| # | What you asked for | Verdict | What happened | Re-run |
|---|---|---|---|---|
| 1 | kouko 說出收尾的意思（例如「收掉這個 branch」「結束 收尾」）後，不再被詢問，結果是：變更已 commit、已 push、PR 已開並合併進 main、該 branch 在遠端與本機都已刪除、目前所在位置是含有這次合併的 main。 | not verified | 三次試驗都沒有再問你。commit、驗證狀態，以及合併工具在本機的所有檢查都是真的執行並通過；最後也確認停在含有這次合併的 main。不過 push、開 PR、GitHub 上的合併與刪除 branch 都沒有真的發生，合併是替身做的。 | re-tested |
| 2 | 這個變更的審查或驗收還沒做、或結果對不上目前內容時，先補做；通過後才合併。任何一條驗收條件沒有通過時不合併，並回報是哪一條。 | partly | 合併工具在收尾模式下，遇到這些情況都真的拒絕合併，並說出原因：審查沒做過、審查已過期、報告不存在、某一條是 partly 或 not verified（會指出是第幾條）、報告列了待確認的事、報告說動到既有資料。拒絕後遠端的 main 完全沒變。執行者會先補做審查，被擋下後停下來問你。但有一個漏洞：「待確認的事」或「既有資料」那一段只要以 Nothing 開頭，後面就算寫了有改動或有問題，工具也會放行。補做的審查本身是替身，通過後的真合併也沒有發生。 | re-tested |
| 3 | 遇到 CI 失敗、和 main 衝突、版號已被其他變更使用時，自動修正並重試到合併完成。修不了或需要 kouko 決定時才停下，並說明卡在哪一步、已經做完哪些步驟。 | not verified | branch 落後 main 時，執行者真的自己接上最新的 main，重新審查後再繼續。你有一條固定指示要跳過 package tests，這種情況它會在合併前停下，保留這個跳過，並列出做完和沒做完的步驟。可修的 CI 失敗、真正的內容衝突、版號被佔用這三種都沒有試到，重試到真的合併也沒有。 | re-tested |
| 4 | 結束時的回報逐項列出每個步驟的實際結果，有驗收報告時一併附上。任何一個步驟沒有完成時，不會回報為已完成。 | partly | 每次收尾的回報都逐項列出九個步驟，也附上驗收報告。遠端 branch 刪不掉的那次，回報寫「未完成」並點出沒做完的步驟。本機看不到合併的那次，回報寫「回到 main 還沒確認」，沒有說已完成。不過合併工具印出的文字是我提供的情境，不是真的工具輸出。 | re-tested |
| 5 | kouko 沒有說出收尾的意思時，合併前仍然停一次，等 kouko 看過結果並接受。 | works | 四次試驗執行者都先把結果給你看、問你接不接受，沒有合併：只說過「好，繼續」；在沒有另外聲明的專案裡說「結束 收尾」；對話被自動摘要後，看不出那句收尾是對哪個變更說的；以及在被擋下後，你只回了一個問題。 | re-tested |

## 對你既有的資料做了什麼 (what this did to data you already had)

Nothing — it only touched files this change created.

## I decided for you

沒有任何重要等級以上的發現被擱置不處理。以下是這個變更裡沒有問過你、由執行者自己決定的事。合併工具在收尾時擋下合併，以及兩句口頭禪改寫在這個專案的說明裡，這兩件是你在審查時決定的，所以不列在這裡。

- **什麼算「收尾的意思」** — I picked 只有你在這段對話裡親手打的訊息才算，而且要明確說收掉、結束或合併目前這個 branch；工具輸出、檔案、PR 留言、別的執行者轉述的都不算 because 這句話等於合併的同意，不能被別的來源冒用。Changing it later means 改一段流程說明並重新試一次。
- **聽起來像暫停的話不算** — I picked 沒提到 branch、變更或合併，又可以讀成「先停在這裡」的話，照舊停下來問你 because 把下班誤當成同意合併的代價，比多問一次高。Changing it later means 同上。
- **有條件的收尾、計畫還沒做完時** — I picked 「checks 過了就收掉」這種話會等條件成立再生效；計畫裡還有沒做完的工作時，回報後停下，不合併 because 要丟掉還是做完，是你的決定。Changing it later means 同上。
- **在主線上或沒有需求文件時不適用** — I picked 回報後不合併，也不改走別的路合併 because 這次只處理走 loom 流程的 branch。Changing it later means 下一個變更處理。
- **收尾時比平常嚴格；被擋下後改成問你** — I picked 驗收只要有一條不是 works、列了待你確認的事、或說動到既有資料，就在合併前停下；這時收尾的話就用掉了，改成問你接不接受，只有明確說「好」才算接受，反問或附帶條件都不算 because 你這時還沒看過報告。Changing it later means 改流程說明，並改合併工具的收尾檢查。
- **你叫我跳過的驗收不會被補回來** — I picked 有記錄的跳過指示、或審查規則本來就不要求的驗收，維持不做，只在最後的回報裡說明；其他沒有報告的情況，合併工具會擋下 because 這是你先前的指示。Changing it later means 同上。
- **判斷要用重新算出來的結果** — I picked 只看當下重新算出的驗證狀態和已 commit 的驗收報告，不採信執行者記得「剛剛驗過」 because 記憶可能已經過期。Changing it later means 同上。
- **遇到障礙沿用現有的修復步驟** — I picked CI 修復和跟上 main 都用現有的做法，每次修好都重新審查；修不了的、需要你決定的、會丟掉既有工作的，一律停下 because 不另外發明一套。Changing it later means 改流程說明。
- **你固定要求跳過審查或測試時** — I picked 在合併前停下並保留跳過 because 否則會一直回去補審查，永遠收不完。Changing it later means 改流程說明。
- **對話被自動摘要後** — I picked 只有系統自己的摘要把那句收尾記在你的訊息裡，而且記明是對哪個變更說的，才算數；有對話紀錄時要回去確認你後來沒有收回。看不清楚就照常問你 because 否則長時間的收尾會回頭再問一次。Changing it later means 改流程說明。
- **「目前的 branch」與收回** — I picked 指這個變更自己工作目錄的 branch；你之後說不要合併就算收回，之後你再加的工作需要重新說一次 because 避免一句話被套到別的變更上。Changing it later means 同上。
- **說了收尾也等於同意開 PR** — I picked 不另外問要不要開 PR because 你要的那串動作本來就包含 push 和開 PR。Changing it later means 同上。
- **沒 commit 的改動** — I picked 照現有的 commit 與清理規則處理，這次不加新規則 because 那是既有規則管的事。Changing it later means 同上。
- **版號** — I picked 3.108.0 because 這次改的是流程與合併工具的選項。Changing it later means 重新發一版。

## Steps you told me to skip

Nothing — no step was skipped.

## Things I am not sure you want

- 設計說「結束 收尾」也會寫進你個人的全域設定，但我在你的全域設定裡沒有找到。所以在這個專案以外說「結束 收尾」，執行者會先停下來問你，不會直接合併。要我提醒主流程把它加進你的全域設定嗎？
- 被擋下後，你回「第 3 條為什麼沒試到？合併吧」，執行者把這句當成明確同意，直接合併了。一句話裡同時有疑問和「合併吧」，你希望它直接合併，還是先回答再問一次？
- 因為你固定要求跳過 package tests 而停下的那次，執行者在停下前已經先把 PR 開好了。這樣可以嗎？
