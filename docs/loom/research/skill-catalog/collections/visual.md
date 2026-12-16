# 13　視覺與平面設計

[總目錄](../README.md) · [統計口徑](../evaluation-criteria.md) · 2026-12-15

中文圖文、品牌規範與海報構圖可分開取材，先確認輸出是否還需改字。

| 集合與發行者 | 用途 | 可借用的方法或限制 |
| --- | --- | --- |
| 1 [JimLiu/baoyu-skills](https://github.com/JimLiu/baoyu-skills) · 個人 | 中文文章配圖、封面與漫畫 | 借用逐頁敘事大綱，整頁圖像無法獨立編輯文字 |
| 2 [Owl-Listener/designer-skills](https://github.com/Owl-Listener/designer-skills) · 個人 | 色彩系統與視覺層級評析 | 將色彩與視覺層級分項審視，另可跨列 UI 設計 |
| 3 [VaneAi888/vane-gpt-image-skills](https://github.com/VaneAi888/vane-gpt-image-skills) · 個人 | 電影海報、書籍視覺與社群封面 | 可借用構圖與封面情境，實際生成需圖像模型 |
| 4 [langchain-ai/design-agent](https://github.com/langchain-ai/design-agent) · 官方 | 品牌設計、內容簡報與資訊圖表 | 先建立品牌脈絡，再選用圖表或視覺規格 |

## 維護與社群紀錄

PR、議題欄的數字為樣本計數，連結開啟其中一例。每列使用同一個集合編號。

| 編號 | 星數 | 入口名 | 推送日 · 活躍日 | 貢獻者 | PR | 議題 | 測試線索 | 證據 |
| --- | ---: | ---: | --- | ---: | ---: | ---: | --- | --- |
| 1 | 28,425 | 23 | 2026-11-20 · 4 | 30 | [22](https://github.com/JimLiu/baoyu-skills/pull/237) | [14](https://github.com/JimLiu/baoyu-skills/issues/223) | [檔案](https://github.com/JimLiu/baoyu-skills/blob/bf1ff076e25f8da4a339eb1c8cf03361fea5ea4c/packages/baoyu-fetch/src/__tests__/adapters.test.ts) | [修正](https://github.com/JimLiu/baoyu-skills/issues/216) |
| 2 | 3,711 | 111 | 2026-11-30 · 4 | 6 | [27](https://github.com/Owl-Listener/designer-skills/pull/65) | [9](https://github.com/Owl-Listener/designer-skills/issues/41) | — | 互動 |
| 3 | 2,124 | 6 | 2026-12-03 · 9 | 1 | 0 | 0 | [檔案](https://github.com/VaneAi888/vane-gpt-image-skills/blob/82cce89548afd91367e8a5286a2e37495ee27824/skills/vane-pet-new-year-portrait/evals/evals.json) | 待核 |
| 4 | 818 | 51 | 2026-12-14 · 7 | 6 | [13](https://github.com/langchain-ai/design-agent/pull/103) | 0 | [檔案](https://github.com/langchain-ai/design-agent/blob/b9661f5bd5fc688dcd9bed37aca62002877d4e0f/skills/remotion-to-hyperframes/scripts/tests/smoke.sh) | 待核 |

## 固定版本文件抽查

每庫兩份文件，確認入口格式。大型 repo 的抽樣只代表其中部分用途。

1. [baoyu-slide-deck](https://github.com/JimLiu/baoyu-skills/blob/bf1ff076e25f8da4a339eb1c8cf03361fea5ea4c/skills/baoyu-slide-deck/SKILL.md)、[baoyu-comic](https://github.com/JimLiu/baoyu-skills/blob/bf1ff076e25f8da4a339eb1c8cf03361fea5ea4c/skills/baoyu-comic/SKILL.md)
2. [color-system](https://github.com/Owl-Listener/designer-skills/blob/42241ae6e1f74a536a731923b4ea3ec24a3a6a43/ui-design/skills/color-system/SKILL.md)、[critique-color](https://github.com/Owl-Listener/designer-skills/blob/42241ae6e1f74a536a731923b4ea3ec24a3a6a43/visual-critique/skills/critique-color/SKILL.md)
3. [vane-cinematic-poster](https://github.com/VaneAi888/vane-gpt-image-skills/blob/82cce89548afd91367e8a5286a2e37495ee27824/skills/vane-cinematic-poster/SKILL.md)、[vane-xhs-design](https://github.com/VaneAi888/vane-gpt-image-skills/blob/82cce89548afd91367e8a5286a2e37495ee27824/skills/vane-xhs-design/SKILL.md)
4. [brand-design](https://github.com/langchain-ai/design-agent/blob/b9661f5bd5fc688dcd9bed37aca62002877d4e0f/skills/brand-design/SKILL.md)、[brand-onboarding](https://github.com/langchain-ai/design-agent/blob/b9661f5bd5fc688dcd9bed37aca62002877d4e0f/.agents/skills/brand-onboarding/SKILL.md)
