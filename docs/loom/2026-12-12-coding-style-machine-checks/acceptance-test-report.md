# coding-style：自我檢查寫出要跑的機器檢查 — 我試了什麼、結果如何

Tried on 2026-12-13, in a clean copy of the project at b8d5024eef211597e81da6b07752483a16765313. How I tried
each line and what came back: `docs/loom/2026-12-12-coding-style-machine-checks/evidence/acceptance-test-evidence.md`.

## What you asked for, one line at a time

| # | What you asked for | Verdict | What happened | Re-run |
|---|---|---|---|---|
| 1 | SKILL.md 的 Self-check 段落寫出具體的機器檢查指令：先跑 formatter 的檢查模式，再跑 skill 自帶的註解檢查。 | works | Self-check 現在依序寫出：先跑專案自己的 formatter 的檢查模式（black、prettier、shfmt、swift-format；沒裝就用一次性執行器跑，專案沒用 formatter 就略過並說明，這一步不改檔），再跑註解檢查的完整指令，並要求逐步回報；涵蓋這條的測試全部通過，完整的自動測試套件會在變更被接受前再跑一次，失敗就擋下。 | carried over — 上次測試之後的修正只是併入主線其他變更和改版號，這份 skill 的說明文字和它的測試一個字都沒變。 |
| 2 | 一個只讀 SKILL.md、沒有其他提示的全新 agent，寫完一段 Python 後會照 Self-check 實際跑出這兩步，並回報結果。 | works | 我讓兩個全新 agent 只讀這份 skill、各在專案外的資料夾寫一段 Python，都沒被提示：沒有 formatter 設定的專案，agent 略過 formatter 並說明原因、跑了註解檢查（無發現）、逐步回報；有 black 設定的專案，agent 因本機沒裝 black 改用一次性執行器跑 black 的檢查模式（通過）、跑了註解檢查（無發現）、沒有用 black 改檔、逐步回報。 | carried over — 全新 agent 讀到的 skill 說明文字、它連到的參考檔和註解檢查程式，在上次測試之後都沒有變動。 |

## 對你既有的資料做了什麼 (what this did to data you already had)

沒有——這次變更只改了 skill 的說明文字和它自己的測試，不讀也不寫你已有的任何資料。

## I decided for you

- **第 2 條試驗用的兩個專案** — 我照你的指示準備了一個沒有 formatter 設定的空資料夾，和一個設定了 black 的資料夾；本機沒裝 black，我沒有另外安裝，讓 agent 在這個狀況下照 skill 做。兩次寫出的程式碼本來就符合 black 格式，所以「檢查出差異時只回報、不改檔」這個分支這次沒有被真正觸發；能確認的是 agent 全程只用檢查模式、沒有呼叫會改檔的指令。
- 沒有被駁回的 important 以上發現。

## Steps you told me to skip

沒有——沒有任何步驟被略過。

## Things I am not sure you want

沒有——上一輪的問題（沒裝 formatter 時可否用一次性執行器）你已決定可以，這次的 skill 文字也照此寫了。
