# 05　安全與隱私

[總目錄](../README.md) · [統計口徑](../evaluation-criteria.md) · 2026-12-15

本批集中在隱私、合規與身分管理。商店審查和法域盤點應分開查找。

| 集合與發行者 | 用途 | 可借用的方法或限制 |
| --- | --- | --- |
| 1 [mjmirza/app-store-compliance](https://github.com/mjmirza/app-store-compliance) · 個人 | 行動應用上架前的隱私聲明與資料安全檢核 | 借用退件原因對照流程，規範有效日期須回查商店 |
| 2 [microsoft/skills](https://github.com/microsoft/skills) · 官方 | Azure 合規與身分驗證 SDK | 依語言選擇身分模組，雲端查核另需帳號 |
| 3 [mukul975/Privacy-Data-Protection-Skills](https://github.com/mukul975/Privacy-Data-Protection-Skills) · 個人 | 跨法域資料保護與隱私影響評估 | 借用資料處理活動清單，逐項核對適用法域 |
| 4 [goul4rt/lgpd-skills](https://github.com/goul4rt/lgpd-skills) · 個人 | 巴西 LGPD 資料盤點、同意與匿名化 | 觀察總稽核如何分派子項，葡語與法域限制明確 |

## 維護與社群紀錄

PR、議題欄的數字為樣本計數，連結開啟其中一例。每列使用同一個集合編號。

| 編號 | 星數 | 入口名 | 推送日 · 活躍日 | 貢獻者 | PR | 議題 | 測試線索 | 證據 |
| --- | ---: | ---: | --- | ---: | ---: | ---: | --- | --- |
| 1 | 11,926 | 3 | 2026-12-05 · 5 | 16 | [23](https://github.com/mjmirza/app-store-compliance/pull/2491) | [6](https://github.com/mjmirza/app-store-compliance/issues/2486) | [檔案](https://github.com/mjmirza/app-store-compliance/blob/ad37ccff08d6aeb3d0eb7eeb8ab4e8145412eade/evals/gold-cases.json) | 互動 |
| 2 | 3,341 | 214 | 2026-12-14 · 9 | 25 | [1](https://github.com/microsoft/skills/pull/537) | 0 | [檔案](https://github.com/microsoft/skills/blob/a50fc3f32c922763fef923d8ce4623fd5badbf73/tests/compare-experiment.mjs) | 待核 |
| 3 | 373 | 283 | 2026-03-16 · 3 | 1 | 0 | 0 | — | 待核 |
| 4 | 371 | 19 | 2026-11-30 · 4 | 3 | [4](https://github.com/goul4rt/lgpd-skills/pull/12) | 0 | [檔案](https://github.com/goul4rt/lgpd-skills/blob/a6ba081a5d99e2dfb52ab6a25f199eb31846140b/tests/audit-log.test.ts) | 待核 |

## 固定版本文件抽查

每庫兩份文件，確認入口格式。大型 repo 的抽樣只代表其中部分用途。

1. [app-store-compliance](https://github.com/mjmirza/app-store-compliance/blob/ad37ccff08d6aeb3d0eb7eeb8ab4e8145412eade/directory/app-store-compliance/skills/app-store-compliance/SKILL.md)、[app-store-audit](https://github.com/mjmirza/app-store-compliance/blob/ad37ccff08d6aeb3d0eb7eeb8ab4e8145412eade/skills/app-store-audit/SKILL.md)
2. [azure-compliance](https://github.com/microsoft/skills/blob/a50fc3f32c922763fef923d8ce4623fd5badbf73/.github/plugins/azure-skills/skills/azure-compliance/SKILL.md)、[azure-identity-java](https://github.com/microsoft/skills/blob/a50fc3f32c922763fef923d8ce4623fd5badbf73/.github/plugins/azure-sdk-java/skills/azure-identity-java/SKILL.md)
3. [ai-dpia](https://github.com/mukul975/Privacy-Data-Protection-Skills/blob/9b2ef9eae161c00a17241d42a388571321b33e9f/skills/privacy/ai-dpia/SKILL.md)、[china-pipl](https://github.com/mukul975/Privacy-Data-Protection-Skills/blob/9b2ef9eae161c00a17241d42a388571321b33e9f/skills/privacy/china-pipl/SKILL.md)
4. [lgpd-dpa](https://github.com/goul4rt/lgpd-skills/blob/a6ba081a5d99e2dfb52ab6a25f199eb31846140b/skills/lgpd-dpa/SKILL.md)、[lgpd-dsar](https://github.com/goul4rt/lgpd-skills/blob/a6ba081a5d99e2dfb52ab6a25f199eb31846140b/skills/lgpd-dsar/SKILL.md)
