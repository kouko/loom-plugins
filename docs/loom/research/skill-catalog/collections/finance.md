# 21　財務與投資

[總目錄](../README.md) · [統計口徑](../evaluation-criteria.md) · 2026-12-15

區分資料供應、模型與研究報告。方法須保留資料時間點、假設與適用市場。

| 集合與發行者 | 用途 | 可借用的方法或限制 |
| --- | --- | --- |
| 1 [anthropics/financial-services](https://github.com/anthropics/financial-services) · 官方 | 投資銀行估值、交易及研究報告 | 共用建模技巧與資料連接器分開，分析前確認有權讀取輸入 |
| 2 [tradermonty/claude-trading-skills](https://github.com/tradermonty/claude-trading-skills) · 個人 | 美股市場廣度、篩選與選擇權研究 | 依研究問題選擇市場指標，把投資組合連線列為環境前提 |
| 3 [himself65/finance-skills](https://github.com/himself65/finance-skills) · 個人 | 股價、財報及相關性分析 | 資料取得依賴 yfinance，區分資料供應與分析工作 |
| 4 [JoelLewis/finance_skills](https://github.com/JoelLewis/finance_skills) · 個人 | 財富管理、投資組合建構與法遵 | 依資產類別與任務分派專門流程 |

## 維護與社群紀錄

PR、議題欄的數字為樣本計數，連結開啟其中一例。每列使用同一個集合編號。

| 編號 | 星數 | 入口名 | 推送日 · 活躍日 | 貢獻者 | PR | 議題 | 測試線索 | 證據 |
| --- | ---: | ---: | --- | ---: | ---: | ---: | --- | --- |
| 1 | 41,866 | 64 | 2026-11-30 · 18 | 15 | [14](https://github.com/anthropics/financial-services/pull/408) | 0 | — | 待核 |
| 2 | 10,977 | 83 | 2026-12-15 · 2 | 29 | [28](https://github.com/tradermonty/claude-trading-skills/pull/1051) | [3](https://github.com/tradermonty/claude-trading-skills/issues/1008) | [檔案](https://github.com/tradermonty/claude-trading-skills/blob/5b2719afd957e07cec43941cb6770e51480a5198/examples/daily-market-dashboard/tests/__init__.py) | 互動 |
| 3 | 3,685 | 26 | 2026-11-04 · 12 | 3 | ？ | 0 | [檔案](https://github.com/himself65/finance-skills/blob/a0850786e72aa23b92862f9f1635b0de506fe206/opencli-plugins/hyperliquid/tests/api.test.js) | 待核 |
| 4 | 299 | 91 | 2026-11-26 · 7 | 2 | [6](https://github.com/JoelLewis/finance_skills/pull/12) | 0 | [檔案](https://github.com/JoelLewis/finance_skills/blob/90a62e205583062044697ad83d97fca1b12ad9b8/evals/evals.json) | 待核 |

## 固定版本文件抽查

每庫兩份文件，確認入口格式。大型 repo 的抽樣只代表其中部分用途。

1. [ic-memo](https://github.com/anthropics/financial-services/blob/18162e3e891fc005e5e44523e392e73a1a202da8/plugins/agent-plugins/valuation-reviewer/skills/ic-memo/SKILL.md)、[audit-xls](https://github.com/anthropics/financial-services/blob/18162e3e891fc005e5e44523e392e73a1a202da8/plugins/agent-plugins/earnings-reviewer/skills/audit-xls/SKILL.md)
2. [earnings-calendar](https://github.com/tradermonty/claude-trading-skills/blob/5b2719afd957e07cec43941cb6770e51480a5198/skills/earnings-calendar/SKILL.md)、[portfolio-manager](https://github.com/tradermonty/claude-trading-skills/blob/5b2719afd957e07cec43941cb6770e51480a5198/skills/portfolio-manager/SKILL.md)
3. [earnings-recap](https://github.com/himself65/finance-skills/blob/a0850786e72aa23b92862f9f1635b0de506fe206/plugins/market-analysis/skills/earnings-recap/SKILL.md)、[yfinance-data](https://github.com/himself65/finance-skills/blob/a0850786e72aa23b92862f9f1635b0de506fe206/plugins/market-analysis/skills/yfinance-data/SKILL.md)
4. [market-data](https://github.com/JoelLewis/finance_skills/blob/90a62e205583062044697ad83d97fca1b12ad9b8/plugins/data-integration/skills/market-data/SKILL.md)、[qualitative-valuation](https://github.com/JoelLewis/finance_skills/blob/90a62e205583062044697ad83d97fca1b12ad9b8/plugins/wealth-management/skills/qualitative-valuation/SKILL.md)
