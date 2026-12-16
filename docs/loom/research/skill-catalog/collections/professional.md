# 23　專業服務與公共領域

[總目錄](../README.md) · [統計口徑](../evaluation-criteria.md) · 2026-12-15

本批集中在法務。優先核對適用法域、使用角色與文件類別。

| 集合與發行者 | 用途 | 可借用的方法或限制 |
| --- | --- | --- |
| 1 [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) · 官方 | 商業合約審查 | 逐條檢閱，與企業既有立場比對 |
| 2 [anthropics/claude-for-legal](https://github.com/anthropics/claude-for-legal) · 官方 | 隱私法務案件受理 | 先區分律師與非律師角色，設定文件標示及審查點 |
| 3 [rohasnagpal/legal-ai-skills](https://github.com/rohasnagpal/legal-ai-skills) · 個人 | 從指定當事人角度審閱商業合約 | 排序風險、標明條款位置與談判建議 |
| 4 [ThomasMoreAI/legal-skills-open](https://github.com/ThomasMoreAI/legal-skills-open) · 社群 | 隱私權政策與服務條款缺漏檢查 | 記錄司法管轄、實務領域及原作者。跨集合需去重 |

## 維護與社群紀錄

PR、議題欄的數字為樣本計數，連結開啟其中一例。每列使用同一個集合編號。

| 編號 | 星數 | 入口名 | 推送日 · 活躍日 | 貢獻者 | PR | 議題 | 測試線索 | 證據 |
| --- | ---: | ---: | --- | ---: | ---: | ---: | --- | --- |
| 1 | 38,078 | 236 | 2026-12-14 · 9 | 29 | [17](https://github.com/anthropics/knowledge-work-plugins/pull/1490) | 0 | — | 待核 |
| 2 | 10,251 | 118 | 2026-12-05 · 9 | 6 | [10](https://github.com/anthropics/claude-for-legal/pull/104) | [1](https://github.com/anthropics/claude-for-legal/issues/18) | — | 互動 |
| 3 | 237 | 497 | 2026-12-07 · 5 | 1 | [2](https://github.com/rohasnagpal/legal-ai-skills/pull/2) | 0 | [檔案](https://github.com/rohasnagpal/legal-ai-skills/blob/34e27e840d0d7cf6c0cb930eb38e5b656562c8ad/plugins/legal-ai-skills/tests/argentina-jurisdiction-routing-behavioral-evals.yaml) | 待核 |
| 4 | 160 | 17,979+ | 2026-10-12 · 3 | 2 | [5](https://github.com/ThomasMoreAI/legal-skills-open/pull/6) | 0 | [檔案](https://github.com/ThomasMoreAI/legal-skills-open/blob/2896ce4c0ca1632b43efb29647c2811eadc89247/at/litigation/skills/ris-rechtsprechung/tests/test_ris_search.py) | 觀察 |

## 固定版本文件抽查

每庫兩份文件，確認入口格式。大型 repo 的抽樣只代表其中部分用途。

1. [brief](https://github.com/anthropics/knowledge-work-plugins/blob/f25a35d97b8f776bae5361a19172c4d23b7694d6/legal/skills/brief/SKILL.md)、[triage-nda](https://github.com/anthropics/knowledge-work-plugins/blob/f25a35d97b8f776bae5361a19172c4d23b7694d6/legal/skills/triage-nda/SKILL.md)
2. [customize](https://github.com/anthropics/claude-for-legal/blob/4a6c651889c97cc9140580363c73e0eb17379c2b/privacy-legal/skills/customize/SKILL.md)、[dpa-review](https://github.com/anthropics/claude-for-legal/blob/4a6c651889c97cc9140580363c73e0eb17379c2b/privacy-legal/skills/dpa-review/SKILL.md)
3. [contract-drafter](https://github.com/rohasnagpal/legal-ai-skills/blob/34e27e840d0d7cf6c0cb930eb38e5b656562c8ad/plugins/legal-ai-skills/skills/contract-drafter/SKILL.md)、[contract-reviewer](https://github.com/rohasnagpal/legal-ai-skills/blob/34e27e840d0d7cf6c0cb930eb38e5b656562c8ad/plugins/legal-ai-skills/skills/contract-reviewer/SKILL.md)
4. [app-agb](https://github.com/ThomasMoreAI/legal-skills-open/blob/2896ce4c0ca1632b43efb29647c2811eadc89247/de/contracts/skills/app-agb/SKILL.md)、[bank-agb](https://github.com/ThomasMoreAI/legal-skills-open/blob/2896ce4c0ca1632b43efb29647c2811eadc89247/de/contracts/skills/bank-agb/SKILL.md)
