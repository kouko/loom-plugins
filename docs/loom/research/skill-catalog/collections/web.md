# 02　Web 開發

[總目錄](../README.md) · [統計口徑](../evaluation-criteria.md) · 2026-12-15

React 與 Vue 以框架分流，登入流程另查 Better Auth。

| 集合與發行者 | 用途 | 可借用的方法或限制 |
| --- | --- | --- |
| 1 [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) · 官方 | React 效能、元件組合與網頁設計審查 | 可按影響程度排序效能規則，部署另需專案權限 |
| 2 [antfu/skills](https://github.com/antfu/skills) · 個人 | Vite、Vue 與前端工具鏈 | 可借用從上游文件產生參考資料的做法，先核對版本 |
| 3 [vuejs-ai/skills](https://github.com/vuejs-ai/skills) · 社群 | Vue 除錯、元件設計與組合式函式 | 依 Options API 或 Composition API 選對參考文件 |
| 4 [better-auth/skills](https://github.com/better-auth/skills) · 官方 | Web 登入流程、組織成員與雙因素驗證 | 依應用所需的登入方式挑選設定指南 |

## 維護與社群紀錄

PR、議題欄的數字為樣本計數，連結開啟其中一例。每列使用同一個集合編號。

| 編號 | 星數 | 入口名 | 推送日 · 活躍日 | 貢獻者 | PR | 議題 | 測試線索 | 證據 |
| --- | ---: | ---: | --- | ---: | ---: | ---: | --- | --- |
| 1 | 35,952 | 9 | 2026-12-11 · 6 | 29 | [15](https://github.com/vercel-labs/agent-skills/pull/388) | [4](https://github.com/vercel-labs/agent-skills/issues/307) | [檔案](https://github.com/vercel-labs/agent-skills/blob/18e8440f8e9eebe072fe1617bf19af957e942a97/packages/vercel-optimize-tests/test/account-scope-grading.test.mjs) | 互動 |
| 2 | 6,152 | 18 | 2026-12-15 · 10 | 12 | [20](https://github.com/antfu/skills/pull/53) | [2](https://github.com/antfu/skills/issues/37) | — | 互動 |
| 3 | 3,443 | 8 | 2026-10-23 · 7 | 5 | [10](https://github.com/vuejs-ai/skills/pull/60) | [6](https://github.com/vuejs-ai/skills/issues/52) | — | 互動 |
| 4 | 235 | 6 | 2026-10-19 · 9 | 9 | [10](https://github.com/better-auth/skills/pull/17) | [1](https://github.com/better-auth/skills/issues/14) | — | 互動 |

## 固定版本文件抽查

每庫兩份文件，確認入口格式。大型 repo 的抽樣只代表其中部分用途。

1. [react-native-skills](https://github.com/vercel-labs/agent-skills/blob/18e8440f8e9eebe072fe1617bf19af957e942a97/skills/react-native-skills/SKILL.md)、[react-best-practices](https://github.com/vercel-labs/agent-skills/blob/18e8440f8e9eebe072fe1617bf19af957e942a97/skills/react-best-practices/SKILL.md)
2. [vue](https://github.com/antfu/skills/blob/33347c73b1227a4e15ee653fc4d617ac2e820b86/skills/vue/SKILL.md)、[vite](https://github.com/antfu/skills/blob/33347c73b1227a4e15ee653fc4d617ac2e820b86/skills/vite/SKILL.md)
3. [vue-debug-guides](https://github.com/vuejs-ai/skills/blob/198f0cd8f7f9c0a3d9b566ccc16de6677519ee78/skills/vue-debug-guides/SKILL.md)、[vue-best-practices](https://github.com/vuejs-ai/skills/blob/198f0cd8f7f9c0a3d9b566ccc16de6677519ee78/skills/vue-best-practices/SKILL.md)
4. [twoFactor](https://github.com/better-auth/skills/blob/20c9e88a5c007461a703f1c213572b073196113e/better-auth/twoFactor/SKILL.md)、[create-auth](https://github.com/better-auth/skills/blob/20c9e88a5c007461a703f1c213572b073196113e/better-auth/create-auth/SKILL.md)
