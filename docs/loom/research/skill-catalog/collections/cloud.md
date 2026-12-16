# 04　雲端與基礎設施

[總目錄](../README.md) · [統計口徑](../evaluation-criteria.md) · 2026-12-15

先依供應商選來源，再區分規劃、診斷與會修改資源的操作。

| 集合與發行者 | 用途 | 可借用的方法或限制 |
| --- | --- | --- |
| 1 [google/skills](https://github.com/google/skills) · 官方 | Google Cloud、GKE 與模型平台維運 | 先查發行者索引，再按服務讀取對應指南 |
| 2 [aws/agent-toolkit-for-aws](https://github.com/aws/agent-toolkit-for-aws) · 官方 | AWS 發布準備與維運事件調查 | 先抽取發布判準，實際調查需另核對雲端服務權限 |
| 3 [cloudflare/skills](https://github.com/cloudflare/skills) · 官方 | Workers、Agents SDK 與邊緣應用 | 可讀取平台選型邏輯，發布需帳號與目標資源權限 |
| 4 [microsoft/azure-skills](https://github.com/microsoft/azure-skills) · 官方 | Azure 服務查找、AKS 疑難排解及成本管理 | 可借用依服務發現子技能的方法，實際查詢要核對訂閱 |

## 維護與社群紀錄

PR、議題欄的數字為樣本計數，連結開啟其中一例。每列使用同一個集合編號。

| 編號 | 星數 | 入口名 | 推送日 · 活躍日 | 貢獻者 | PR | 議題 | 測試線索 | 證據 |
| --- | ---: | ---: | --- | ---: | ---: | ---: | --- | --- |
| 1 | 26,089 | 237 | 2026-12-15 · 4 | 8 | [7](https://github.com/google/skills/pull/271) | [6](https://github.com/google/skills/issues/235) | [檔案](https://github.com/google/skills/blob/1bf529fd23fc06d88de3e12fba66a9dc5afea3b8/skills/cloud/cloud-trace-querying/scripts/fetch_entire_trace/tests/main_test.py) | [修正](https://github.com/google/skills/issues/235) |
| 2 | 3,818 | 184 | 2026-12-15 · 5 | 29 | [27](https://github.com/aws/agent-toolkit-for-aws/pull/980) | [1](https://github.com/aws/agent-toolkit-for-aws/issues/966) | [檔案](https://github.com/aws/agent-toolkit-for-aws/blob/f7d045913e08becb582462f14a7622ff3cd13db1/plugins/aws-agents/skills/agents-pay/packages/openclaw/test/fixtures/v2-security-contract.json) | 互動 |
| 3 | 3,678 | 25 | 2026-12-14 · 11 | 30 | [26](https://github.com/cloudflare/skills/pull/315) | [2](https://github.com/cloudflare/skills/issues/296) | [檔案](https://github.com/cloudflare/skills/blob/26a7b484ceb2a820a38febe110d190e8cefc7913/skills/turnstile-spin/tests/test_persist_skill.py) | 互動 |
| 4 | 1,712 | 59 | 2026-12-10 · 12 | 14 | 0 | [4](https://github.com/microsoft/azure-skills/issues/339) | — | 待核 |

## 固定版本文件抽查

每庫兩份文件，確認入口格式。大型 repo 的抽樣只代表其中部分用途。

1. [gke-basics](https://github.com/google/skills/blob/1bf529fd23fc06d88de3e12fba66a9dc5afea3b8/skills/cloud/gke-basics/SKILL.md)、[gke-storage](https://github.com/google/skills/blob/1bf529fd23fc06d88de3e12fba66a9dc5afea3b8/skills/cloud/gke-storage/SKILL.md)
2. [aws-deployment](https://github.com/aws/agent-toolkit-for-aws/blob/f7d045913e08becb582462f14a7622ff3cd13db1/skills/core-skills/aws-deployment/SKILL.md)、[agents-deploy](https://github.com/aws/agent-toolkit-for-aws/blob/f7d045913e08becb582462f14a7622ff3cd13db1/plugins/aws-agents/skills/agents-deploy/SKILL.md)
3. [gateway-workers](https://github.com/cloudflare/skills/blob/26a7b484ceb2a820a38febe110d190e8cefc7913/skills/gateway-workers/SKILL.md)、[workers-profiling](https://github.com/cloudflare/skills/blob/26a7b484ceb2a820a38febe110d190e8cefc7913/skills/workers-profiling/SKILL.md)
4. [azure-deploy](https://github.com/microsoft/azure-skills/blob/6ba8673946c3571c5b0dcf51fe0422cc26d2ada6/skills/azure-deploy/SKILL.md)、[azure-appservice-deploy](https://github.com/microsoft/azure-skills/blob/6ba8673946c3571c5b0dcf51fe0422cc26d2ada6/skills/azure-appservice-deploy/SKILL.md)
