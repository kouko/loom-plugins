# 08　資料工程與資料庫

[總目錄](../README.md) · [統計口徑](../evaluation-criteria.md) · 2026-12-15

資料模型查 dbt、排程查 Airflow、引擎最佳化按方言查找。

| 集合與發行者 | 用途 | 可借用的方法或限制 |
| --- | --- | --- |
| 1 [supabase/agent-skills](https://github.com/supabase/agent-skills) · 官方 | Supabase 與 PostgreSQL 查詢最佳化 | 保留資料庫方言限制，跨引擎時重新驗證 |
| 2 [dbt-labs/dbt-agent-skills](https://github.com/dbt-labs/dbt-agent-skills) · 官方 | dbt 模型、語意層與單元測試 | 優先檢查專案欄位契約及測試，核對 tile.json 入口 |
| 3 [astronomer/agents](https://github.com/astronomer/agents) · 官方 | Airflow 工作流、外掛與狀態管理 | 把排程設計與環境連線分開，核對 Airflow 版本 |
| 4 [databricks/databricks-agent-skills](https://github.com/databricks/databricks-agent-skills) · 官方 | Databricks 資料管線與分析工作區 | 可借用管線設計與驗收，平台執行需工作區授權 |
| 5 [motherduckdb/agent-skills](https://github.com/motherduckdb/agent-skills) · 官方 | MotherDuck 資料管線與儀表板 | 分開檢查資料轉換和呈現，雲端查詢需帳號 |

## 維護與社群紀錄

PR、議題欄的數字為樣本計數，連結開啟其中一例。每列使用同一個集合編號。

| 編號 | 星數 | 入口名 | 推送日 · 活躍日 | 貢獻者 | PR | 議題 | 測試線索 | 證據 |
| --- | ---: | ---: | --- | ---: | ---: | ---: | --- | --- |
| 1 | 3,240 | 2 | 2026-12-13 · 9 | 10 | [14](https://github.com/supabase/agent-skills/pull/604) | [1](https://github.com/supabase/agent-skills/issues/168) | [檔案](https://github.com/supabase/agent-skills/blob/c9be0e931b7930f7d02126d04774d904c381e7d7/test/sanity.test.ts) | 互動 |
| 2 | 790 | 17 | 2026-12-07 · 17 | 21 | [18](https://github.com/dbt-labs/dbt-agent-skills/pull/179) | [1](https://github.com/dbt-labs/dbt-agent-skills/issues/119) | [檔案](https://github.com/dbt-labs/dbt-agent-skills/blob/b8facde20b7a92c40ce3e6b86b71c4b92aa44040/evals/scenarios/dbt-docs-arguments/skill-sets.yaml) | 互動 |
| 3 | 468 | 35 | 2026-12-08 · 12 | 24 | [15](https://github.com/astronomer/agents/pull/293) | [2](https://github.com/astronomer/agents/issues/267) | [檔案](https://github.com/astronomer/agents/blob/ca2d2e72aa216864207a3ad8c502010ff40b1dab/astro-airflow-mcp/tests/__init__.py) | 互動 |
| 4 | 439 | 42 | 2026-12-14 · 6 | 23 | 0 | 0 | [檔案](https://github.com/databricks/databricks-agent-skills/blob/8830b0cba13a53ac193e452fb2470952b3251cd4/tests/antigravity_plugin_test.py) | 待核 |
| 5 | 63 | 24 | 2026-12-14 · 7 | 5 | [28](https://github.com/motherduckdb/agent-skills/pull/77) | 0 | [檔案](https://github.com/motherduckdb/agent-skills/blob/d0827658d67e1f34cce6f757f1a1a44ce5933d9e/evals/golden_tasks.json) | 觀察 |

## 固定版本文件抽查

每庫兩份文件，確認入口格式。大型 repo 的抽樣只代表其中部分用途。

1. [supabase-postgres-best-practices](https://github.com/supabase/agent-skills/blob/c9be0e931b7930f7d02126d04774d904c381e7d7/skills/supabase-postgres-best-practices/SKILL.md)、[supabase](https://github.com/supabase/agent-skills/blob/c9be0e931b7930f7d02126d04774d904c381e7d7/skills/supabase/SKILL.md)
2. [using-dbt-state](https://github.com/dbt-labs/dbt-agent-skills/blob/b8facde20b7a92c40ce3e6b86b71c4b92aa44040/skills/dbt/skills/using-dbt-state/SKILL.md)、[fetching-dbt-docs](https://github.com/dbt-labs/dbt-agent-skills/blob/b8facde20b7a92c40ce3e6b86b71c4b92aa44040/skills/dbt/skills/fetching-dbt-docs/SKILL.md)
3. [airflow](https://github.com/astronomer/agents/blob/ca2d2e72aa216864207a3ad8c502010ff40b1dab/skills/airflow/SKILL.md)、[airflow-hitl](https://github.com/astronomer/agents/blob/ca2d2e72aa216864207a3ad8c502010ff40b1dab/skills/airflow-hitl/SKILL.md)
4. [databricks-pipelines](https://github.com/databricks/databricks-agent-skills/blob/8830b0cba13a53ac193e452fb2470952b3251cd4/skills/databricks-pipelines/SKILL.md)、[databricks-apps](https://github.com/databricks/databricks-agent-skills/blob/8830b0cba13a53ac193e452fb2470952b3251cd4/skills/databricks-apps/SKILL.md)
5. [motherduck-build-data-pipeline](https://github.com/motherduckdb/agent-skills/blob/d0827658d67e1f34cce6f757f1a1a44ce5933d9e/skills/motherduck-build-data-pipeline/SKILL.md)、[motherduck-cli](https://github.com/motherduckdb/agent-skills/blob/d0827658d67e1f34cce6f757f1a1a44ce5933d9e/skills/motherduck-cli/SKILL.md)
