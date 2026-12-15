# 09　資料分析與商業智慧

[總目錄](../README.md) · [統計口徑](../evaluation-criteria.md) · 2026-12-15

區分指標定義、分析計畫和平台查詢。前兩者能先在文件層審閱。

| 集合與發行者 | 用途 | 可借用的方法或限制 |
| --- | --- | --- |
| 1 [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) · 官方 | data 子套件涵蓋資料探索、查詢與分析驗證 | 先從可用來源擷取資料背景與欄位定義，再提出查詢 |
| 2 [openai/plugins](https://github.com/openai/plugins) · 官方 | data-analytics 子套件分流 KPI、儀表板與圖表任務 | 依是否需要量化證據篩選分析任務，宿主限定的操作需另核對 |
| 3 [microsoft/skills-for-fabric](https://github.com/microsoft/skills-for-fabric) · 官方 | Microsoft Fabric 工作負載查詢與分析平台操作 | 區分查詢模式與平台操作，實際存取需 Fabric 權限 |
| 4 [nimrodfisher/data-analytics-skills](https://github.com/nimrodfisher/data-analytics-skills) · 個人 | 世代分析、A/B 測試、分析規劃與儀表板規格 | 可分別取用分析計畫、品質檢查與成果說明 |

## 維護與社群紀錄

PR、議題欄的數字為樣本計數，連結開啟其中一例。每列使用同一個集合編號。

| 編號 | 星數 | 入口名 | 推送日 · 活躍日 | 貢獻者 | PR | 議題 | 測試線索 | 證據 |
| --- | ---: | ---: | --- | ---: | ---: | ---: | --- | --- |
| 1 | 38,078 | 236 | 2026-12-14 · 9 | 29 | [17](https://github.com/anthropics/knowledge-work-plugins/pull/1490) | 0 | — | 待核 |
| 2 | 8,817 | 527 | 2026-12-14 · 16 | 30 | [23](https://github.com/openai/plugins/pull/450) | 0 | [檔案](https://github.com/openai/plugins/blob/b81fd9eb0c96f5cfa06cab4479560bdec4c52592/plugins/boltz-api-cli/tests/test_scan_sites.py) | 待核 |
| 3 | 1,435 | 29 | 2026-12-10 · 12 | 11 | [16](https://github.com/microsoft/skills-for-fabric/pull/154) | [3](https://github.com/microsoft/skills-for-fabric/issues/69) | — | 互動 |
| 4 | 594 | 26 | 2026-12-13 · 5 | 2 | [4](https://github.com/nimrodfisher/data-analytics-skills/pull/7) | [1](https://github.com/nimrodfisher/data-analytics-skills/issues/1) | — | 待核 |

## 固定版本文件抽查

每庫兩份文件，確認入口格式。大型 repo 的抽樣只代表其中部分用途。

1. [analyze](https://github.com/anthropics/knowledge-work-plugins/blob/f25a35d97b8f776bae5361a19172c4d23b7694d6/data/skills/analyze/SKILL.md)、[create-viz](https://github.com/anthropics/knowledge-work-plugins/blob/f25a35d97b8f776bae5361a19172c4d23b7694d6/data/skills/create-viz/SKILL.md)
2. [index](https://github.com/openai/plugins/blob/b81fd9eb0c96f5cfa06cab4479560bdec4c52592/plugins/data-analytics/skills/index/SKILL.md)、[design-kpis](https://github.com/openai/plugins/blob/b81fd9eb0c96f5cfa06cab4479560bdec4c52592/plugins/data-analytics/skills/design-kpis/SKILL.md)
3. [fabriciq](https://github.com/microsoft/skills-for-fabric/blob/8f482d7765591d86cdcdd295a55a1de1a4c74710/skills/fabriciq/SKILL.md)、[fabric-policies-cli](https://github.com/microsoft/skills-for-fabric/blob/8f482d7765591d86cdcdd295a55a1de1a4c74710/skills/fabric-policies-cli/SKILL.md)
4. [cohort-analysis](https://github.com/nimrodfisher/data-analytics-skills/blob/edf0420f40fb7f5889f846e93740d8cfea813ccf/03-data-analysis-investigation/cohort-analysis/SKILL.md)、[funnel-analysis](https://github.com/nimrodfisher/data-analytics-skills/blob/edf0420f40fb7f5889f846e93740d8cfea813ccf/03-data-analysis-investigation/funnel-analysis/SKILL.md)
