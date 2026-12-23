# agy gemini model choice
originator: kouko
kind: engineering
needs-design: no — 只改外部審查 skill 給 agent 讀的說明，不改指令、輸出或其他使用者介面
status: confirmed 2026-12-23
intent_confirmed_sha: dfbd821753902ecbcd69ec19786be0db722091ad
publication: automatic — authorized 2026-12-23 by kouko

## Problem
用 agy 做外部審查時，說明只要求從 `agy models` 的清單選一個模型，沒有說該選哪個。清單現在有二十多個名稱，包含舊款、Orchestrator 和 Claude，所以每次可能選到不同等級的模型。名稱本身已含 effort，說明也沒提醒它要和另外指定的 effort 一致。使用者因此無法預期審查由哪個模型執行。

## Proposed outcome
用 agy 做外部審查時，agent 預設只從 Gemini 的 Carbon、Neon、Helium 選用，並依審查的重要程度決定選哪一個；選到的名稱與指定的 effort 一致。

## Acceptance
1. agy 的說明列出 Carbon、Neon、Helium 為預設選用範圍，並說明各自適用的審查。
2. 只讀這份說明的 agent，面對目前的 `agy models` 清單，在高風險、一般、小型審查三種情況下，分別選出 Carbon、Neon、Helium 的名稱。
3. 同一個 agent 指定的 effort 與所選名稱內含的 effort 相同。
4. 使用者明確指定清單上的其他模型時，仍依使用者的指定。

## Constraints
- 模型家族必須與目前 host 的模型家族不同，才算獨立審查；這條既有規則不變。

## Out of scope
- 修改執行外部審查的程式
- codex 與 claude 的選模型說明
- 在 agy 裡跑 loom 時再找其他家審查

## Open questions
- none
