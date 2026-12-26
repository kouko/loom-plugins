# 驗收測試不重複做已測過的事
originator: kouko
kind: engineering
needs-design: no — 只調整驗收測試的執行指引與對應測試，沒有新增使用者介面、指令或檔案格式
evidence: [loom-code/agents/acceptance-tester.md, loom-code/skills/closing-review/references/acceptance.md]
status: confirmed 2026-12-26
intent_confirmed_sha: 86cc3e089439e730b64f6b8a73ddc0b30f60c8f6
publication: automatic — authorized 2026-12-26 by kouko

## Problem
kouko 在 2026-12-26 的 ekotoba session 看到，最後的驗收測試派出 6 個測試者，其中不少工作重複。舊詞編號已有自動測試檢查，測試者仍另外寫腳本重新比對；查長焦、查三角配色、弄壞資料檔看錯誤訊息，也由不同測試者各做一次。結果是驗收等待變久、用量增加，多做的部分沒有帶來新的證據。

## Proposed outcome
驗收測試仍逐條檢查每個驗收條件和操作流程，但自動測試已涵蓋的部分不再用別的方式重查，多個項目都需要的同一個操作只做一次。

## Acceptance
1. 驗收指引要求測試者先確認自動測試是否涵蓋整條條件：完全涵蓋時只跑那些測試；只涵蓋一部分時，只對缺少的部分實際操作；沒有涵蓋時照常實際操作。
2. 驗收指引要求多個項目都需要的同一個操作只做一次，其他項目引用同一份結果；項目分給不同測試者時也適用。
3. 每條驗收條件和每個操作流程在驗收報告中仍各有自己的一列、結果和證據。
4. 把 ekotoba 這次的 5 條驗收條件和 2 個操作流程交給沒看過這次討論的 agent，依新指引安排時，重疊的操作各只安排一次，而且 7 個項目都沒有遺漏。
5. 改過的指引敘述順序合理：讀者從頭依序讀，在執行某一步之前就已經看到那一步需要的規則和條件。

## Constraints
- user-decided — 派幾個測試者和預設平行拆分的規則這次不改。
- 測試者仍不能是參與實作的 agent。
- 測試者仍不跑完整測試套件。

## Out of scope
- 派工人數、平行上限，以及依模型調整派工
- Build 與正式審查的派工方式
- 驗收條件與操作流程的寫法

## Open questions
- none
