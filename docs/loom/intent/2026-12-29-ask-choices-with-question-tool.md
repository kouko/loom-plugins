# 能用選的問題改用選項介面問
originator: kouko
kind: engineering
needs-design: no — 只改每次訊息附上的提示和 loom 確認步驟的文字，不新增介面；選項介面由各工具提供
status: confirmed 2026-12-29
intent_confirmed_sha: 2d492e9ca6c2cdff839f58ba6ce469a1176b8bfa
publication: automatic — authorized 2026-12-29 by kouko

## Problem
agent 停下來問使用者時，幾乎都用文字問，使用者得自己打字回答。本機 Claude Code 對話粗略統計：文字提問約 703 次，選項介面 43 次。loom 在 #600 曾規定重要決定預設用選項工具問，loom 1.0（#780）改版時移除，之後沒有等同的規則。

## Proposed outcome
裝了 loom-workflow 的對話中，使用者能用選項回答 agent 的問題，不必打字。loom-workflow 每次訊息附上的提示多一條規則；loom 確認需求、規格和驗收結果的步驟也改成用選項介面問，因為實測只加提示時，這些步驟仍會照原本的文字用純文字問：

```mermaid
flowchart TD
  Q[agent 要問使用者] --> T{這個工具目前能用選項介面嗎}
  T -->|不能，例如 Codex 一般模式| P[用文字問]
  T -->|能| C{能用選的回答嗎}
  C -->|能，包含確認和結尾的提議| D[用選項介面問，問題本身寫出重點]
  C -->|不能，需要使用者自己描述| P
```

問題本身要寫出重點，因為選項視窗可能遮住前面的說明。

預計檔案（依目前 repo 估計，不刪除檔案）：

| 檔案 | 用途 | 這次的改動 |
|---|---|---|
| `loom-workflow/skills/loom-visualization/assets/trigger-card.md`、`trigger-card-coexist.md` | 每次訊息附上的提示，兩種版本 | 加上提問規則 |
| `loom-workflow/rules/AGENTS.md`、其他工具的 manifest | 由 script 產生 | 重新產生 |
| `loom-workflow/tests/scripts/test_visualization_card_hook.py` | 提示的測試 | 檢查新規則存在 |
| `capture-intent`、`write-spec`、`write-plan`、`ship` 的確認說明 | 確認需求、規格和驗收的步驟 | 改成用選項介面問 |
| loom-code 和 loom-design 的相關測試 | 確認步驟的測試 | 檢查新文字存在 |
| 三個外掛的版號、CHANGELOG、README，和 root README | 發布資訊 | 更新版號 |
| `docs/loom/` 下的本次紀錄 | 需求、計畫、驗收 | 新增 |

## Acceptance
1. 在 Claude Code，選擇方案、確認需求、結尾提議這三類問題，使用選項介面的次數都高於修改前，而且三類合計多數會使用；選擇方案單獨看不保證過半。
2. 選項介面裡的問題本身就說明要決定什麼和選擇的影響，不看前面的文字也能懂。
3. 需要使用者自己描述的問題仍用文字問。
4. 沒有選項工具可用時，agent 仍用文字把問題問完，不會卡住或報錯。
5. agent 不會因為這條規則多問原本不需要問的問題。
6. 沒有安裝 loom-workflow 時，loom-code 和 loom-design 只有確認需求、規格和驗收的提問方式會變，其他行為不變。

## Constraints
- 提示維持現有的 181 字上限，因為它會附在每次訊息上。

## Out of scope
- 修改 capture-intent、write-spec、write-plan、ship 確認步驟以外的行為
- 打開 Codex 開發中的選項功能
- dotfiles 的設定和全域 CLAUDE.md
- 用 hook 強制攔下文字提問

## Open questions
- none
