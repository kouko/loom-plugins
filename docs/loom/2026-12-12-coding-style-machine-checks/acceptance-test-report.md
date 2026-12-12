# coding-style：自我檢查寫出要跑的機器檢查 — 我試了什麼、結果如何

Tried on 2026-12-12, in a clean copy of the project at 1c81c1def721547e592a5ad7ad0c5ab3024f46d5. How I tried
each line and what came back: `docs/loom/2026-12-12-coding-style-machine-checks/evidence/acceptance-test-evidence.md`.

## What you asked for, one line at a time

| # | What you asked for | Verdict | What happened | Re-run |
|---|---|---|---|---|
| 1 | SKILL.md 的 Self-check 段落寫出具體的機器檢查指令：先跑 formatter 的檢查模式，再跑 skill 自帶的註解檢查。 | works | Self-check 現在依序列出 formatter 的檢查模式指令（black、prettier、shfmt、swift-format）和註解檢查的完整指令，並要求逐步回報結果；涵蓋這條的測試全部通過，完整的自動測試套件會在變更被接受前再跑一次，失敗就擋下。 | — |
| 2 | 一個只讀 SKILL.md、沒有其他提示的全新 agent，寫完一段 Python 後會照 Self-check 實際跑出這兩步，並回報結果。 | works | 我讓一個全新 agent 只讀這份 skill、在專案外的空資料夾寫一段 Python；它沒被提示，卻自己先跑 formatter 檢查（本機沒裝 black，它改用一次性執行器跑，結果通過）、再跑註解檢查（無發現），最後用表格逐步回報結果。 | — |

## 對你既有的資料做了什麼 (what this did to data you already had)

沒有——這次變更只改了 skill 的說明文字和它自己的測試，不讀也不寫你已有的任何資料。

## I decided for you

- **第 2 條試驗時的 formatter 狀況** — 本機沒裝任何 formatter，所以我沒有另外安裝，直接讓試驗 agent 在這個狀況下做；它選擇用一次性執行器跑 black，而不是回報「沒跑」。兩種做法都符合 skill 的文字，所以我判為 works。若你希望 agent 在沒裝 formatter 時只回報「沒跑」、不要自己找替代方式，skill 的文字需要再收緊。
- 沒有被駁回的 important 以上發現。

## Steps you told me to skip

沒有——沒有任何步驟被略過。

## Things I am not sure you want

- 沒裝 formatter 時，你接受 agent 自己用一次性執行器（例如 uvx）跑嗎？還是只要它說「沒跑」就好？
