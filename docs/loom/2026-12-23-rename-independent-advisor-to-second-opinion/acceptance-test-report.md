# `independent-advisor` 改名為 `second-opinion` — 我試了什麼、結果如何

Tried on 2026-12-23, in a clean copy of the project at 38a76b12a8e522f0efdccf14de8b279e5d55cadd.

每一條怎麼試、得到什麼結果：`docs/loom/2026-12-23-rename-independent-advisor-to-second-opinion/evidence/acceptance-test-evidence.md`。

五條全部成立。第 3 條第一次測試時只成立一部分：只說「給我第二意見」時，agent 也會選用這個 skill。之後改寫了它的用途說明，這次重測已經不會。

## 你要求的事，逐條結果

| # | 你要求的 | 結果 | 實際情況 | 重跑 |
|---|---|---|---|---|
| 1 | 安裝後的 loom-workflow 提供 `second-opinion`，不再提供 `independent-advisor`。 | works | 在全新的隔離設定裡重新安裝後，17 個 skill 中有 `second-opinion`，沒有 `independent-advisor`，用途說明也是新版。 | re-tested |
| 2 | 使用者要求其他模型的第二意見，或明確要求外部 agent 審查時，agent 會選用 `second-opinion`。 | works | 15 句中、英、日文的要求（6 句是新的）交給 4 個全新 agent，60 次全部選用 `second-opinion`。 | re-tested |
| 3 | 使用者只要求一般審查、評估提案或詢問看法，沒有要求換模型或外部 agent 時，agent 不會選用 `second-opinion`。 | works | 23 句要求（8 句是新的）共 92 次，都沒有選用它；其中 6 句只說要「第二意見」、沒提到換模型，24 次也都沒有選用。 | re-tested |
| 4 | 外部審查的授權、費用與外送資料說明，以及審查者須來自不同模型家族的要求，都與改名前相同。 | works | 逐字比對後，這些規則一字未動；給 agent 的指示只改了名稱、標題和用途說明。這是比對文字，沒有真的送出外部審查。 | re-tested |
| 5 | 目前使用中的說明、連結和 skill 清單都指向新名稱，沒有失效的連結。 | works | 使用中的說明和清單都是新名稱，這次改名沒有造成任何失效連結；相關的 137 項測試通過。另有 the automated test suite, which runs before the change is accepted and blocks it on failure（完整的自動測試，沒通過就不會接受這次變更），我寫這份報告時還在跑。 | re-tested |

## 對你既有的資料做了什麼

這次變更不會讀取或改寫你既有的資料。更新後舊名稱會失效，而且沒有別名；如果你自己的筆記或指示裡寫了 `independent-advisor`，需要自行改成 `second-opinion`。過去的紀錄保留舊名稱，部分舊研究紀錄裡指向舊位置的連結會打不開，這屬於你排除在範圍外的部分。

## 我替你決定的事

- **改寫 skill 的用途說明** — agent 靠這段文字決定要不要選用它。原文會讓單獨一句「給我第二意見」也選中它，不符合你的第 3 條；舊名稱也有同樣情況，所以不是改名造成的。新說明寫明：要求中必須提到另一個模型、更高的 effort、另一家廠商或另一個 agent。因此你會感覺到一個差別：以後只說「給我第二意見」，不會再啟用它。之後要改回來，只需修改一段文字並重新實測。
- **說明文件的觸發例句** — 選擇拿掉單獨的「第二意見」，改成「請另一個模型給第二意見」這類例句，和新的用途說明一致。之後要改，只需修改文字。
- **版本號** — 選擇兩個 plugin 都升一個小版本（loom-workflow 5.42.0、loom-code 3.120.0），因為兩邊都有提到這個名稱。發布後不能收回，只能再出新版。

沒有重要的審查意見被駁回。

## 你要求略過的步驟

沒有，每個步驟都保留。

## 我不確定你是否想要的事

沒有。
