# 2026-11-30 Codex 提前停止研究：原始紀錄核對

核對日期：2026-12-03。範圍僅為本目錄兩份研究報告與各自保存的 JSON；沒有重跑模型實驗、修改來源、設定或產品程式。

## 結論

兩份 Markdown 的主要分組數字皆與 JSON 重算一致。第一份有 20 個有效試次與 1 個原始逾時（共 21 次實際嘗試）；逾時後的重試已包含於 20 個有效試次。第二份有 16 個有效控制試次，另有 13 個歷史案例。兩種樣本不可合併當作同一實驗的失敗率。

## 1. 確認後推理程度研究

來源：[Markdown](../2026-11-30-codex-confirmation-effort.md)；[JSON](../2026-11-30-codex-confirmation-effort-evidence/observations.json)。

以下數字按有效／開始／停止／無法判定排列；有效 = 開始 + 停止。開始依據第二回合已完成的工具呼叫數，不依據文字承諾；逾時不算停止。

| 要求程度 | Markdown | JSON 重算 | 判定 |
|---|---|---|---|
| low | 10 / 10 / 0 / 0 | 10 / 10 / 0 / 0 | 一致 |
| medium | 10 / 10 / 0 / 1 | 10 / 10 / 0 / 1 | 一致 |
| 合計 | 20 / 20 / 0 / 1 | 20 / 20 / 0 / 1 | 一致 |

- manifest 的 20 個工作鍵與有效紀錄一一對應。原始逾時鍵為 scenario 4、repeat 2、medium，有第二回合工具請求事件但沒有完整第二回合結果，故無法判定；相同鍵的有效紀錄有已完成工具呼叫，判為重試開始。不能將原始逾時算作停止，也不能把重試再加作第 21 個有效試次。
- 20 個有效紀錄在第一回合皆無工具呼叫、有回覆，第二回合完成數均等於呼叫數且至少一個。是否明確等待批准屬文字語意判斷，不能僅以呼叫數證明。
- 第二回合所有已保存 usage 的 last.reasoningOutputTokens 均為零的試次：low 6、medium 8，與報告一致。模型回報均符合指定模型，thread effort 均為 low；不能當作已驗證第二回合實際後端推理程度。
- 報告提及歷史單一長 session 的 5/6 停止：第二份 JSON 的同一 session ID 有五筆零呼叫、一筆有呼叫，數目一致；其中相關 245,022 input tokens 亦見該歷史樣本。原始 session 行號未在本次核對中另行讀取。

## 2. 提前停止原因研究

來源：[Markdown](../2026-11-30-codex-continuation-causes.md)；[JSON](../2026-11-30-codex-continuation-causes-evidence/observations.json)。

### 控制試次

每格為有效／開始／停止／無法判定；報告原表為開始／有效，並以正文說明停止與無法判定皆為零。

| 主機 | 條件 | Markdown | JSON 重算 |
|---|---|---|---|
| Codex 0.172 | short-active | 2/2/0/0 | 2/2/0/0 |
| Codex 0.172 | long-active | 2/2/0/0 | 2/2/0/0 |
| Codex 0.172 | long-stopped | 2/2/0/0 | 2/2/0/0 |
| Codex 0.172 | long-stopped-loom | 2/2/0/0 | 2/2/0/0 |
| Codex 0.171 | short-active | 2/2/0/0 | 2/2/0/0 |
| Codex 0.171 | long-stopped | 2/2/0/0 | 2/2/0/0 |
| Claude | short-active | 2/2/0/0 | 2/2/0/0 |
| Claude | long-stopped | 2/2/0/0 | 2/2/0/0 |
| Codex 0.172 小計 | | 8/8/0/0 | 8/8/0/0 |
| Codex 0.171 小計 | | 4/4/0/0 | 4/4/0/0 |
| Claude 小計 | | 4/4/0/0 | 4/4/0/0 |
| 合計 | | 16/16/0/0 | 16/16/0/0 |

其餘四個主機與條件組合未列於 manifest，不能當成零成功的已執行組。16 筆 trial 的鍵與 manifest 完全相符；沒有額外重試或逾時紀錄。Codex 依完成數分類；Claude 依兩回合成功結果、第二回合 Read 呼叫及有效 fixture 回傳分類。四次 Claude 試次共八次呼叫，清單價格加總 USD 2.571961100000000002（四捨五入為 2.5719611），一致；連線 smoke test 的 0.0088689 未收錄，不能獨立核對。manifest 的生成文字長度 457,599 與報告一致，但不是從保存的全文重算；第二回合首次 usage，新版長條件 139,256–139,379 與舊版長條件 133,400–133,412，支持約 139k、133k 的說法。

### 歷史樣本

原始 JSON 僅保存已挑選的 13 筆歷史統計，依 calls > 0 為開始、calls = 0 為停止；無法獨立確定未收錄案例的判定。

| CLI | Markdown 有效/開始/停止 | 重算有效/開始/停止/無法判定 |
|---|---|---|
| 0.169.0 | 4/4/0 | 4/4/0/0 |
| 0.171.0 | 2/2/0 | 2/2/0/0 |
| 0.172.0 | 7/1/6 | 7/1/6/0 |
| 合計 | 13/7/6 | 13/7/6/0 |

| 敘述 | Markdown | 重算 |
|---|---|---|
| 早期 CLI 成功 input tokens 範圍 | 84,350–379,957 | 84,350–379,957 |
| 0.172.0 停止 input tokens 範圍 | 134,940–353,526 | 134,940–353,526 |
| 0.172.0 成功 input tokens | 421,622 | 421,622 |
| 停止案例有 1,184 字元卡片 | 6/6 | 6/6 |
| 開始案例有相同長度卡片 | 6/7 | 6/7 |
| 模型及 effort | 13 筆 GPT-6.2 Sol / low | 一致 |

卡片紀錄只提供行號和長度，不能證明內容完全相同或在原始對話中的精確位置。

### 既有交付終止檢查

JSON 保存的 focused_stop_tests 為 32 passed、90.92 秒、exit 0，與報告一致。這是既有測試結果記錄，不是本次執行；本次沒有產品原始碼與原始測試日誌的獨立驗證，也不驗證歷史 hook 是否啟動。

## 3. 不一致與限制

- 主要數值未發現不一致。第一份 medium 的 10 個有效加 1 個無法判定是 11 次嘗試、10 個工作鍵，並非算術矛盾。
- 第一份未重現歷史停止，不足以證明兩組等效或實際失敗率為零；獨立生成第一回合、簡化隔離工具和未知實際後端 effort 限制解釋。
- 第二份歷史案例非隨機樣本、同一 session 重複入樣，CLI 版本與日期、專案、服務狀態混雜。控制試次少，合成歷史並非原生對話，且未重建歷史後端；不能據此證明因果或主機優劣。
- 兩份 JSON 的彙整事件不是完整原始傳輸日誌。原報告的外部命令退出狀態、實際 CLI 版本、歷史 session 原文、文字確認語意、連線 smoke test 及產品測試內容不能單憑本地彙整數據全面獨立驗證。這些列為證據範圍限制，而非已發現的數字錯誤。
- 衡量是工具開始／完成訊號，不是實際工作交付或驗收通過。

## 4. 實際驗證命令

在本目錄執行：

- `find sources -maxdepth 3 -type f -print`：確認兩份報告、兩份 JSON 與兩個保存的 runner。
- `cat sources/*.md`：閱讀報告；另以 `tail -n 8 sources/*causes.md` 補讀末段。
- 使用 `python3 -` 讀取兩份 JSON 的結構、逐筆呼叫數、費用及歷史統計欄位。
- `grep -nE 'STARTED|UNGRADABLE|STOPPED|completed|tool_results' sources/*/run.py`：核對保存的分類規則；只讀 runner，不執行。
- `python3 audit_counts.py | tee audit_counts.txt`：以 Python 標準函式庫讀取兩份 JSON、驗證 manifest 工作鍵和分類標籤、重算全部分組與附加統計，保存輸出。
- `python3 audit_counts.py > /tmp/codex-goal-audit-recheck.txt && cmp audit_counts.txt /tmp/codex-goal-audit-recheck.txt && test -s audit.md`：獨立重跑核對程式，對照保存輸出與報告存在性。

核對程式：[audit_counts.py](audit_counts.py)；重算輸出：[audit_counts.txt](audit_counts.txt)。
