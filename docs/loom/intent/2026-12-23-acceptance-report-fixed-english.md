# 驗收報告用中文或日文寫時，不再因固定字句被翻譯而卡住
originator: kouko
kind: engineering
needs-design: no — 只改測試 agent 讀的說明與報告範本，沒有使用者直接操作的畫面或指令
evidence: [docs/loom/ROADMAP.md]
status: confirmed 2026-12-23
intent_confirmed_sha: 14d277a9605490da05ad646496532f1a85dffaba
publication: automatic — authorized 2026-12-23 by kouko

## Problem
驗收測試的 agent 被要求用使用者的語言寫整份報告，但收尾檢查只認得報告裡幾處固定的英文：記錄測試版本的「Tried on … at …」那一行，以及每一條的結果（works／partly／not verified／fails）。說明沒有講這幾處不能翻譯。

agent 照說明把它們翻成中文或日文時，收尾審查就會被擋下，要改回英文再跑一次。不用英文的使用者都可能遇到。目前的做法是派出測試 agent 時，另外提醒它保留英文。

## Proposed outcome
測試 agent 只看現有說明，就知道哪幾處要保留英文、其餘用使用者的語言寫，不必另外提醒，報告也不會因翻譯而被收尾檢查擋下。

## Acceptance
1. 測試 agent 照著做的說明清楚指出：「Tried on … at …」的固定字句和每一條的結果用字要保留英文，其餘內容用使用者的語言。
2. 沒有得到額外提醒的 agent，照新說明分別寫出中文和日文報告，兩份都能通過收尾檢查對測試版本和逐條結果的讀取，其餘內容仍是該語言。
3. 收尾檢查接受和拒絕報告的條件與修改前相同。
4. Roadmap 不再把這個問題列為待做，同一項下其他尚未處理的小問題仍保留。

## Constraints
- none

## Out of scope
- 讓收尾檢查接受翻譯後的字句
- Roadmap 同一項下的其他小修正
- 改寫過去的驗收報告

## Open questions
- none
