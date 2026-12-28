# 讓 agent 不會漏掉獨立驗收和剩下的 loom 步驟
originator: kouko
kind: engineering
needs-design: no — checker refusal, hook text and skill rules only; no new command, screen or file format
status: confirmed 2026-12-28 — Acceptance 4 reconfirmed the same day by kouko
intent_confirmed_sha: 6cb4c9ff7b08310887b9def2e1d4d9ce46cdf15c
publication: automatic — authorized 2026-12-28 by kouko

## Problem
使用 loom 的人會以為取得審查證明的變更都經過獨立驗收，實際上不一定。2026-12-24 到 12-25 有 6 個變更沒有驗收報告，也沒有使用者要求跳過的紀錄，仍取得審查證明並合併。現行規則讓 agent 自行判斷要不要驗收，檢查程式不會擋。

在 Antigravity CLI（agy）上，對話壓縮後不會再收到 loom 的流程說明。使用 `goal-create` 時，產生的目標也沒有要求帶入 loom 剩下的步驟。2026-12-28 查看的一個 agy session 就跳過了計畫、驗收和審查，直接合併。使用者要事後檢查才會發現。

## Proposed outcome
agent 不能再自行省略獨立驗收；agy 壓縮對話後會重新收到流程說明；為進行中的 loom 變更建立的目標會列出剩下的步驟。

```mermaid
flowchart TD
    A[準備產生審查證明] --> B{有驗收報告？}
    B -->|有| P[照原有規則繼續檢查]
    B -->|沒有| C{使用者要求跳過驗收，且已有紀錄？}
    C -->|是| P
    C -->|否| D{變更小到符合程式的自動省略條件？}
    D -->|是| P
    D -->|否| E[拒絕產生，說明缺少驗收報告]
    E --> F[執行獨立驗收並提交報告]
    F --> A
```

```mermaid
flowchart TD
    A[agy 準備呼叫模型] --> B{對話剛開始？}
    B -->|是| S[附上流程說明]
    B -->|否| C{有尚未處理的對話壓縮？}
    C -->|是| R[重新附上一次流程說明]
    C -->|否| N[不附上]
```

```mermaid
flowchart TD
    A[使用者執行 goal-create] --> B{目標是完成一個進行中的 loom 變更？}
    B -->|否| N[照現在的方式產生目標]
    B -->|是| C[寫入從目前位置到使用者已同意終點的剩餘步驟]
    C --> D{使用者已同意合併？}
    D -->|是| M[終點是合併]
    D -->|否| O[終點是開好 PR 等待合併]
```

「進行中」指需求已確認、尚未合併。使用者已要求跳過的步驟不寫進目標。

預計的檔案清單（依 `926245e05` 的現況推估）：

| 動作 | 檔案 | 用途 | 這次的內容 |
|---|---|---|---|
| 修改 | `loom-code/scripts/loom_checker/command_handlers/finalize.py`、`land.py` | 產生審查證明；合併 | 產生證明前檢查驗收報告，和合併共用同一個判斷 |
| 修改 | `loom-code/skills/closing-review/` 的 `SKILL.md`、`README.md`、`references/acceptance.md`，`loom-code/skills/build/references/integration.md` | 何時需要驗收的規則 | 移除由 agent 判斷是否省略的文字 |
| 修改 | `write-plan`、`capture-intent`、`write-spec` 各自的 `references/station-summary.md`，`loom-code/README.md` | 流程說明 | 改成相同的規則 |
| 修改 | `loom-code/hooks/agy_adapter.py` | 在 agy 上附加流程說明 | 對話壓縮後重新附上一次 |
| 修改 | `loom-workflow/skills/goal-create/SKILL.md`、`references/goal-shape.md` | 目標的撰寫規則 | 加入剩餘步驟的規則 |
| 修改 | `loom-code/tests/`、`loom-workflow/tests/goal-create/` 的相關測試 | 測試 | 涵蓋上述行為 |
| 修改 | 三個 plugin 的版號檔、更新紀錄、README 和版號測試，以及根目錄 `README.md` | 版號 | `loom-code`、`loom-workflow` 和 `loom-design` 升版 |
| 新增 | `docs/loom/` 下這次變更的需求、計畫、驗收和審查紀錄 | 開發紀錄 | 由流程產生 |
| 刪除 | 無 | | |

還無法判斷：有多少既有測試是在沒有驗收報告的情況下產生審查證明，需要一起更新。

## Acceptance
1. 沒有驗收報告、使用者沒有要求跳過，且變更不符合自動省略條件時，loom 拒絕產生審查證明，並說明缺少驗收報告。
2. 使用者要求跳過驗收且已有紀錄，或變更符合自動省略條件時，沒有驗收報告仍可產生審查證明。
3. loom 的規則和說明文件不再允許 agent 自行判斷是否省略獨立驗收。
4. 在 agy 上，每次對話壓縮後，最晚在第二次模型呼叫收到流程說明，而且每次壓縮只附上一次；沒有壓縮時不重複附上。
5. 為進行中的 loom 變更使用 `goal-create` 時，目標列出從目前位置到使用者已同意終點的剩餘步驟；沒有同意合併時，終點是等待合併的 PR。
6. 目標和進行中的 loom 變更無關時，`goal-create` 不加入 loom 步驟。

## Constraints
- 已經產生的審查證明仍然有效，不要求補做驗收。
- 自動省略的條件不變。
- 目標中的步驟不代表使用者同意推送或合併。
- agy 先呼叫 hook 才寫入壓縮紀錄，所以壓縮後的第一次模型呼叫看不到流程說明；使用者在 2026-12-28 接受晚一次。

## Out of scope
- 阻擋直接執行 `gh pr merge`。
- 精簡驗收證據。
- 其他專案已經合併的變更。

## Open questions
- none
