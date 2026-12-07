# 在 herdr 終端裡點回覆中的路徑也能打開 file-preview 預覽
originator: kouko
kind: product
needs-design: no — 點路徑打開預覽、路徑後不多出網址的可見行為，已由 docs/loom/2026-12-05-file-preview-click-paths-in-reply/spec.md 的 UI flows 涵蓋；這次只讓同樣行為在 herdr 終端成立
evidence: [docs/loom/2026-12-05-file-preview-click-paths-in-reply/spec.md, docs/loom/2026-12-05-file-preview-click-paths-in-reply/acceptance-test-report.md]
status: confirmed 2026-12-07
intent_confirmed_sha: 5d46d29ceebb6dd49dfa193b7eb11eb8e23b41c1
publication: automatic — authorized 2026-12-07 by kouko

## Problem
使用者平常在 herdr 終端裡跑 Claude Code。更新到 file-preview 0.2.0 之後，回覆裡的檔案路徑雖然變成藍色，但點藍色路徑沒有反應；路徑後面還多出一段括號包住的 `file:///…` 網址，只有點那段網址才有動作。結果上一個變更要的「點回覆裡的路徑就打開預覽」在使用者實際用的終端裡沒有達成，而且回覆字面也多了原本沒有的文字。

## Proposed outcome
在 herdr 終端裡，回覆內文與工具執行紀錄裡的藍色檔案路徑本身就能點，點了打開 file-preview 的預覽；路徑後面不再多出網址。

## Acceptance
1. 在 herdr 終端的全螢幕 Claude Code 裡，單擊回覆內文中的藍色檔案路徑，打開的是 file-preview 的預覽（有三個切換按鈕），有行號時停在那一行。
2. 在 herdr 終端裡，單擊寫檔、編輯檔案那一列工具執行紀錄中的檔案路徑，打開的也是 file-preview 的預覽。
3. 在 herdr 終端裡，回覆內文與工具執行紀錄的檔案路徑後面不出現 `(file:///…)` 之類的網址文字。
4. 在 herdr 以外的全螢幕終端（例如一般 macOS 終端機），上述點擊與字面行為維持 0.2.0 的樣子，不退步。

## Constraints
- 只處理 Claude Code 全螢幕終端；桌面版維持現狀。
- 使用者的終端是 herdr（kouko 2026-12-07）。
- user-decided — 更新 plugin 後在 herdr 直接生效，使用者不需要加任何設定；若只靠 plugin 做不到，停下來回報，不改成要使用者設定（kouko 2026-12-07 選 A）。

## Value case
- 受益者：在 herdr 終端裡使用 Claude Code 的使用者（kouko 本人）。
- 急迫性：0.2.0 剛發佈的核心功能在使用者每天用的終端裡點不到，等於沒有作用。
- 既有替代：點路徑後面的 `file:///…` 網址會有動作，但多一段字、也不是使用者要點的地方。
- 被擠掉的工作：無。
- GO — 核心功能在主要使用環境失效，修好才有用。

## Out of scope
- 預覽面板的寬度（上一個變更的驗收第 7 條，使用者已決定先不管）。
- Codex、OpenCode、Antigravity；VS Code 等 IDE 內的 Claude Code。
- 改變 herdr 本身。
- 收成一行摘要、沒有檔名的讀檔紀錄（例如 `Read 1 file`）。

## Open questions
- none
