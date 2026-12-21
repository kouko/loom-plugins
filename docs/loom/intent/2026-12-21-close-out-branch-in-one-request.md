# 一句話把 branch 收掉：從 commit 做到回到 main
originator: kouko
kind: engineering
needs-design: no — 只調整現有出貨流程的合併同意條件與先後順序，命令介面、PR 格式與交付行為不變
status: confirmed 2026-12-21
publication: automatic — authorized 2026-12-21 by kouko
intent_confirmed_sha: 497f29ecb654d2761154479fec0c353200835081

## Problem

kouko 說「收掉這個 branch」或「結束 收尾」時，指的是一整套動作：commit、push、開 PR、合併回 main、刪除遠端與本機的 branch、回到 main。現在執行者常常只做到 push 就切回 main 或其他 branch，或在合併前再停下來詢問，kouko 必須一再催促（例如「幫我合併吧」「走標準流程合併吧」）才能把同一個變更收完。

## Proposed outcome

對走 loom 流程的變更，kouko 用一句收尾的話，就能讓目前的 branch 一路做到合併並清理完成；這句話本身就是合併的同意。中途只在修不了或必須由 kouko 決定的事情上停下來。

## Acceptance

1. kouko 說出收尾的意思（例如「收掉這個 branch」「結束 收尾」）後，不再被詢問，結果是：變更已 commit、已 push、PR 已開並合併進 main、該 branch 在遠端與本機都已刪除、目前所在位置是含有這次合併的 main。
2. 這個變更的審查或驗收還沒做、或結果對不上目前內容時，先補做；通過後才合併。任何一條驗收條件沒有通過時不合併，並回報是哪一條。
3. 遇到 CI 失敗、和 main 衝突、版號已被其他變更使用時，自動修正並重試到合併完成。修不了或需要 kouko 決定時才停下，並說明卡在哪一步、已經做完哪些步驟。
4. 結束時的回報逐項列出每個步驟的實際結果，有驗收報告時一併附上。任何一個步驟沒有完成時，不會回報為已完成。
5. kouko 沒有說出收尾的意思時，合併前仍然停一次，等 kouko 看過結果並接受。

## Constraints

- user-decided — 說了收尾就算接受，驗收報告改在合併後的回報裡給。
- user-decided — 驗證缺少或過期時先補做，通過才合併。
- user-decided — 遇到障礙自行修到能合併，修不了才停。
- user-decided — 分成兩個變更；這個變更只處理走 loom 流程的 branch。
- 開立 PR 本身仍不代表同意合併；合併的同意只來自 kouko 說接受或說出收尾的意思。

## Out of scope

- 沒有需求文件的 branch（例如只改文件或研究筆記）；留給下一個變更。
- 需求確認與可見行為確認這兩個決策點。
- 變更 GitHub 的保護設定。

## Open questions
- none
