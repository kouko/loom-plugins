# 16　知識管理

[總目錄](../README.md) · [統計口徑](../evaluation-criteria.md) · 2026-12-15

本機檔案與連線工作區的操作條件不同。Wiki 候選先看合併、引用與稽核。

| 集合與發行者 | 用途 | 可借用的方法或限制 |
| --- | --- | --- |
| 1 [obsidianmd/obsidian-skills](https://github.com/obsidianmd/obsidian-skills) · 官方 | Markdown、Bases、JSON Canvas 與 CLI | 以節點及連線檢查畫布，檔案生成和互動驗收分開 |
| 2 [openai/plugins](https://github.com/openai/plugins) · 官方 | Notion 外掛內的知識擷取與研究文件整理 | 只評估 Notion 子目錄。實際存取工作區需授權 |
| 3 [kfchou/wiki-skills](https://github.com/kfchou/wiki-skills) · 個人 | 個人 Wiki 匯入、查詢、合併與稽核 | 可借用合併重複條目後的稽核順序 |
| 4 [vanillaflava/llm-wiki-skills](https://github.com/vanillaflava/llm-wiki-skills) · 個人 | Wiki 資料匯入、整合與知識提煉 | 區分原始來源匯入與後續跨頁整合 |

## 維護與社群紀錄

PR、議題欄的數字為樣本計數，連結開啟其中一例。每列使用同一個集合編號。

| 編號 | 星數 | 入口名 | 推送日 · 活躍日 | 貢獻者 | PR | 議題 | 測試線索 | 證據 |
| --- | ---: | ---: | --- | ---: | ---: | ---: | --- | --- |
| 1 | 58,852 | 7 | 2026-12-14 · 6 | 29 | [13](https://github.com/obsidianmd/obsidian-skills/pull/176) | [13](https://github.com/obsidianmd/obsidian-skills/issues/171) | — | [修正](https://github.com/obsidianmd/obsidian-skills/issues/163) |
| 2 | 8,817 | 527 | 2026-12-14 · 16 | 30 | [23](https://github.com/openai/plugins/pull/450) | 0 | [檔案](https://github.com/openai/plugins/blob/b81fd9eb0c96f5cfa06cab4479560bdec4c52592/plugins/boltz-api-cli/tests/test_scan_sites.py) | 待核 |
| 3 | 192 | 7 | 2026-11-03 · 8 | 1 | [5](https://github.com/kfchou/wiki-skills/pull/9) | [2](https://github.com/kfchou/wiki-skills/issues/4) | [檔案](https://github.com/kfchou/wiki-skills/blob/981261723217bd3805ca4260c5deb0751804509a/tests/_harness.py) | 待核 |
| 4 | 74 | 6 | 2026-07-11 · 5 | 1 | [4](https://github.com/vanillaflava/llm-wiki-skills/pull/6) | 0 | — | 觀察 |

## 固定版本文件抽查

每庫兩份文件，確認入口格式。大型 repo 的抽樣只代表其中部分用途。

1. [json-canvas](https://github.com/obsidianmd/obsidian-skills/blob/43d0e1faa2c671b07264cfd5e2406d6f5745eba5/plugins/obsidian/skills/json-canvas/SKILL.md)、[knap](https://github.com/obsidianmd/obsidian-skills/blob/43d0e1faa2c671b07264cfd5e2406d6f5745eba5/plugins/obsidian/skills/knap/SKILL.md)
2. [notion-knowledge-capture](https://github.com/openai/plugins/blob/b81fd9eb0c96f5cfa06cab4479560bdec4c52592/plugins/notion/skills/notion-knowledge-capture/SKILL.md)、[notion-meeting-intelligence](https://github.com/openai/plugins/blob/b81fd9eb0c96f5cfa06cab4479560bdec4c52592/plugins/notion/skills/notion-meeting-intelligence/SKILL.md)
3. [wiki-init](https://github.com/kfchou/wiki-skills/blob/981261723217bd3805ca4260c5deb0751804509a/skills/wiki-init/SKILL.md)、[wiki-lint](https://github.com/kfchou/wiki-skills/blob/981261723217bd3805ca4260c5deb0751804509a/skills/wiki-lint/SKILL.md)
4. [wiki-lint](https://github.com/vanillaflava/llm-wiki-skills/blob/ff6f7be1a0e397192a1ac4a0d06d298062e9b208/wiki-lint/SKILL.md)、[wiki-query](https://github.com/vanillaflava/llm-wiki-skills/blob/ff6f7be1a0e397192a1ac4a0d06d298062e9b208/wiki-query/SKILL.md)
