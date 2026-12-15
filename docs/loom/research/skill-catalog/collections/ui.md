# 12　UI 與產品設計

[總目錄](../README.md) · [統計口徑](../evaluation-criteria.md) · 2026-12-15

設計規則、元件比較和設計工具串接分屬不同工作。單一入口另列於缺口筆記。

| 集合與發行者 | 用途 | 可借用的方法或限制 |
| --- | --- | --- |
| 1 [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) · 社群 | 介面風格、設計系統、配色與元件規劃 | 可抽取設計選擇準則，實際套用前須對照既有品牌 |
| 2 [google-labs-code/stitch-skills](https://github.com/google-labs-code/stitch-skills) · 官方 | Stitch 設計生成、既有介面轉設計規範與系統管理 | 可借用 DESIGN.md 設計規範，各項遠端操作另需核對服務 |
| 3 [ibelick/skills](https://github.com/ibelick/skills) · 個人 | UI 元件比較畫布、視覺基準與設計規範擷取 | 可將現有元件變體並排檢查，再整理為設計規則 |

## 維護與社群紀錄

PR、議題欄的數字為樣本計數，連結開啟其中一例。每列使用同一個集合編號。

| 編號 | 星數 | 入口名 | 推送日 · 活躍日 | 貢獻者 | PR | 議題 | 測試線索 | 證據 |
| --- | ---: | ---: | --- | ---: | ---: | ---: | --- | --- |
| 1 | 163,850 | 7 | 2026-12-14 · 9 | 30 | [28](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/pull/669) | [6](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/issues/664) | [檔案](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/8b1c52645dde6310ec1e2635b26ee59cd54a28c1/.claude/skills/brand/scripts/tests/test_sync_brand_to_tokens.py) | 互動 |
| 2 | 18,121 | 16 | 2026-12-12 · 7 | 30 | [26](https://github.com/google-labs-code/stitch-skills/pull/147) | [1](https://github.com/google-labs-code/stitch-skills/issues/94) | [檔案](https://github.com/google-labs-code/stitch-skills/blob/953d8f86cb1d19517afc93350e376b56778ee73e/plugins/stitch-build/skills/react-components/test/call-arguments.test.js) | 互動 |
| 3 | 3,256 | 15 | 2026-12-11 · 5 | 1 | [5](https://github.com/ibelick/skills/pull/7) | 0 | [檔案](https://github.com/ibelick/skills/blob/9cbc21ecaadc099e4ba6478b051b615cbe9d066a/skills/session-reels/test/security.mjs) | 待核 |

## 固定版本文件抽查

每庫兩份文件，確認入口格式。大型 repo 的抽樣只代表其中部分用途。

1. [design](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/8b1c52645dde6310ec1e2635b26ee59cd54a28c1/.claude/skills/design/SKILL.md)、[ui-styling](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/8b1c52645dde6310ec1e2635b26ee59cd54a28c1/.claude/skills/ui-styling/SKILL.md)
2. [remotion](https://github.com/google-labs-code/stitch-skills/blob/953d8f86cb1d19517afc93350e376b56778ee73e/plugins/stitch-build/skills/remotion/SKILL.md)、[shadcn-ui](https://github.com/google-labs-code/stitch-skills/blob/953d8f86cb1d19517afc93350e376b56778ee73e/plugins/stitch-build/skills/shadcn-ui/SKILL.md)
3. [create-canvas](https://github.com/ibelick/skills/blob/9cbc21ecaadc099e4ba6478b051b615cbe9d066a/skills/create-canvas/SKILL.md)、[ui-skills-root](https://github.com/ibelick/skills/blob/9cbc21ecaadc099e4ba6478b051b615cbe9d066a/skills/ui-skills-root/SKILL.md)
