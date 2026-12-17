# 01　軟體工程

[總目錄](../README.md) · [統計口徑](../evaluation-criteria.md) · 2026-12-15

需求與交接先看 Matt Pocock，測試和除錯看 Superpowers，跨階段審查看 Addy。

| 集合與發行者 | 用途 | 可借用的方法或限制 |
| --- | --- | --- |
| 1 [mattpocock/skills](https://github.com/mattpocock/skills) · 個人 | 需求訪談、程式設計與交接 | 先釐清需求歧義，再提取交接所需的決策脈絡 |
| 2 [obra/superpowers](https://github.com/obra/superpowers) · 社群 | 規劃、測試驅動開發、系統化除錯 | 可單獨借用先重現再縮小根因的除錯順序 |
| 3 [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) · 個人 | 依開發階段選擇測試與程式審查方法 | 可借用階段式路由與品質評估，宿主掛鉤另查 |
| 4 [github/awesome-copilot](https://github.com/github/awesome-copilot) · 官方 | GitHub 工作流、程式審查與專案維護 | 官方託管的社群合集，查核 skills 目錄及個別作者 |

## 維護與社群紀錄

PR、議題欄的數字為樣本計數，連結開啟其中一例。每列使用同一個集合編號。

| 編號 | 星數 | 入口名 | 推送日 · 活躍日 | 貢獻者 | PR | 議題 | 測試線索 | 證據 |
| --- | ---: | ---: | --- | ---: | ---: | ---: | --- | --- |
| 1 | 347,415 | 39 | 2026-12-14 · 10 | 3 | [29](https://github.com/mattpocock/skills/pull/1605) | [3](https://github.com/mattpocock/skills/issues/1599) | — | 待核 |
| 2 | 337,975 | 15 | 2026-12-12 · 10 | 30 | [18](https://github.com/obra/superpowers/pull/2792) | [4](https://github.com/obra/superpowers/issues/2768) | [檔案](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/tests/antigravity/run-tests.sh) | 互動 |
| 3 | 124,808 | 26 | 2026-12-03 · 2 | 30 | [21](https://github.com/addyosmani/agent-skills/pull/834) | [9](https://github.com/addyosmani/agent-skills/issues/824) | [檔案](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/evals/cases/accessibility-engineering.json) | 互動 |
| 4 | 42,135 | 494 | 2026-12-15 · 2 | 26 | [15](https://github.com/github/awesome-copilot/pull/7184) | [28](https://github.com/github/awesome-copilot/issues/7172) | [檔案](https://github.com/github/awesome-copilot/blob/ecb02268b515947916b88e818aa253de7cab48e0/extensions/agent-session-board/test/collect.test.mjs) | 互動 |

## 固定版本文件抽查

每庫兩份文件，確認入口格式。大型 repo 的抽樣只代表其中部分用途。

1. [handoff](https://github.com/mattpocock/skills/blob/665a2d04a818b88e57e5f535f958794134857c25/skills/productivity/handoff/SKILL.md)、[code-review](https://github.com/mattpocock/skills/blob/665a2d04a818b88e57e5f535f958794134857c25/skills/engineering/code-review/SKILL.md)
2. [systematic-debugging](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/systematic-debugging/SKILL.md)、[receiving-code-review](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/receiving-code-review/SKILL.md)
3. [code-review-and-quality](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/code-review-and-quality/SKILL.md)、[debugging-and-error-recovery](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/debugging-and-error-recovery/SKILL.md)
4. [git-commit](https://github.com/github/awesome-copilot/blob/ecb02268b515947916b88e818aa253de7cab48e0/skills/git-commit/SKILL.md)、[java-debugging](https://github.com/github/awesome-copilot/blob/ecb02268b515947916b88e818aa253de7cab48e0/skills/java-debugging/SKILL.md)
