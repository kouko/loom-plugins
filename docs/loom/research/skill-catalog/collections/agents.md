# 11　Agent 與自動化

[總目錄](../README.md) · [統計口徑](../evaluation-criteria.md) · 2026-12-15

上下文設計看通用方法，編排看框架，n8n 需再核對服務與連線方式。

| 集合與發行者 | 用途 | 可借用的方法或限制 |
| --- | --- | --- |
| 1 [muratcankoylan/Agent-Skills-for-Context-Engineering](https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering) · 個人 | 上下文壓縮、退化診斷與 Agent 評估 | 可比較壓縮前後保留的任務約束與資訊損失 |
| 2 [czlonkowski/n8n-skills](https://github.com/czlonkowski/n8n-skills) · 個人 | n8n 表達式、腳本節點與錯誤處理 | 流程設計可獨立參考，整合操作以 n8n-mcp 為前提 |
| 3 [langchain-ai/langchain-skills](https://github.com/langchain-ai/langchain-skills) · 官方 | LangGraph 狀態流程、Deep Agents 記憶與編排 | 依任務狀態和持久化需求選擇框架，核對 Python 或 TypeScript 路線 |
| 4 [n8n-io/skills](https://github.com/n8n-io/skills) · 官方 | n8n 官方工作流、AI 節點與除錯 | 對接實例層級 MCP，需區分與社群版伺服器的工具契約 |

## 維護與社群紀錄

PR、議題欄的數字為樣本計數，連結開啟其中一例。每列使用同一個集合編號。

| 編號 | 星數 | 入口名 | 推送日 · 活躍日 | 貢獻者 | PR | 議題 | 測試線索 | 證據 |
| --- | ---: | ---: | --- | ---: | ---: | ---: | --- | --- |
| 1 | 18,524 | 20 | 2026-11-27 · 6 | 11 | [21](https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering/pull/146) | 0 | [檔案](https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering/blob/9f062cad10b9d2d46c0aa4206b025be6bb5a85b1/examples/interleaved-thinking/tests/__init__.py) | 待核 |
| 2 | 6,800 | 15 | 2026-12-08 · 7 | 5 | [17](https://github.com/czlonkowski/n8n-skills/pull/77) | [10](https://github.com/czlonkowski/n8n-skills/issues/30) | — | 互動 |
| 3 | 1,390 | 28 | 2026-12-14 · 8 | 22 | [5](https://github.com/langchain-ai/langchain-skills/pull/146) | 0 | [檔案](https://github.com/langchain-ai/langchain-skills/blob/f445b94388cb9211aa7269ad6fa6a1ab9b4ece2d/evals/allowlist.py) | 待核 |
| 4 | 668 | 15 | 2026-12-12 · 3 | 5 | [15](https://github.com/n8n-io/skills/pull/70) | [2](https://github.com/n8n-io/skills/issues/38) | [檔案](https://github.com/n8n-io/skills/blob/626f50fdf2934116eea2c5469339e03d2d524e83/tests/plugins.test.mjs) | 互動 |

## 固定版本文件抽查

每庫兩份文件，確認入口格式。大型 repo 的抽樣只代表其中部分用途。

1. [filesystem-context](https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering/blob/9f062cad10b9d2d46c0aa4206b025be6bb5a85b1/skills/filesystem-context/SKILL.md)、[context-compression](https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering/blob/9f062cad10b9d2d46c0aa4206b025be6bb5a85b1/skills/context-compression/SKILL.md)
2. [n8n-agents](https://github.com/czlonkowski/n8n-skills/blob/f370a6c7085e52ed9749c53820ff495584ecfbf2/skills/n8n-agents/SKILL.md)、[n8n-code-tool](https://github.com/czlonkowski/n8n-skills/blob/f370a6c7085e52ed9749c53820ff495584ecfbf2/skills/n8n-code-tool/SKILL.md)
3. [langgraph-cli](https://github.com/langchain-ai/langchain-skills/blob/f445b94388cb9211aa7269ad6fa6a1ab9b4ece2d/skills/.legacy/langgraph-cli/SKILL.md)、[langgraph-persistence](https://github.com/langchain-ai/langchain-skills/blob/f445b94388cb9211aa7269ad6fa6a1ab9b4ece2d/skills/.legacy/langgraph-persistence/SKILL.md)
4. [n8n-loops-official](https://github.com/n8n-io/skills/blob/626f50fdf2934116eea2c5469339e03d2d524e83/skills/n8n-loops-official/SKILL.md)、[n8n-agents-official](https://github.com/n8n-io/skills/blob/626f50fdf2934116eea2c5469339e03d2d524e83/skills/n8n-agents-official/SKILL.md)
