# 19　產品與專案管理

[總目錄](../README.md) · [統計口徑](../evaluation-criteria.md) · 2026-12-15

先確認是訪談準備、資料綜整或決策。產品管理樣本多，專案排程樣本少。

| 集合與發行者 | 用途 | 可借用的方法或限制 |
| --- | --- | --- |
| 1 [phuryn/pm-skills](https://github.com/phuryn/pm-skills) · 個人 | 產品探索、訪談、數據分析與交付 | 將訪談前擬題與訪談後整理拆成各自入口 |
| 2 [deanpeters/Product-Manager-Skills](https://github.com/deanpeters/Product-Manager-Skills) · 個人 | 競品比較、精實 UX 與假設驗證 | 以競品矩陣對照待驗證假設與衡量方式 |
| 3 [mohitagw15856/pm-claude-skills](https://github.com/mohitagw15856/pm-claude-skills) · 個人 | 產品假設盤點、實驗規劃與版本溝通 | 先盤點假設再挑實驗，另查重複打包的入口 |
| 4 [RefoundAI/lenny-skills](https://github.com/RefoundAI/lenny-skills) · 官方 | 產品策略、使用者回饋與 AI 產品體驗 | 把案例中的決策前提一起保留，避免跨情境套用 |

## 維護與社群紀錄

PR、議題欄的數字為樣本計數，連結開啟其中一例。每列使用同一個集合編號。

| 編號 | 星數 | 入口名 | 推送日 · 活躍日 | 貢獻者 | PR | 議題 | 測試線索 | 證據 |
| --- | ---: | ---: | --- | ---: | ---: | ---: | --- | --- |
| 1 | 28,768 | 72 | 2026-11-08 · 5 | 3 | [8](https://github.com/phuryn/pm-skills/pull/72) | 0 | [檔案](https://github.com/phuryn/pm-skills/blob/9af7bfd0bc47fdad43c2eaa7a43cd13918e7aaef/tests/test_consistency.py) | 待核 |
| 2 | 8,374 | 97 | 2026-12-11 · 5 | 5 | [5](https://github.com/deanpeters/Product-Manager-Skills/pull/13) | [7](https://github.com/deanpeters/Product-Manager-Skills/issues/27) | — | 互動 |
| 3 | 1,682 | 1,882 | 2026-12-15 · 6 | 18 | [17](https://github.com/mohitagw15856/pm-claude-skills/pull/595) | [3](https://github.com/mohitagw15856/pm-claude-skills/issues/570) | [檔案](https://github.com/mohitagw15856/pm-claude-skills/blob/fde8f72d31074d351e18219c01d1b7ff59ed7878/evals/adversarial/cases.json) | 待核 |
| 4 | 1,634 | 76 | 2026-07-16 · 3 | 1 | 0 | 0 | — | 待核 |

## 固定版本文件抽查

每庫兩份文件，確認入口格式。大型 repo 的抽樣只代表其中部分用途。

1. [interview-script](https://github.com/phuryn/pm-skills/blob/9af7bfd0bc47fdad43c2eaa7a43cd13918e7aaef/pm-product-discovery/skills/interview-script/SKILL.md)、[summarize-interview](https://github.com/phuryn/pm-skills/blob/9af7bfd0bc47fdad43c2eaa7a43cd13918e7aaef/pm-product-discovery/skills/summarize-interview/SKILL.md)
2. [epic-hypothesis](https://github.com/deanpeters/Product-Manager-Skills/blob/222e27f4101d38146583874a92720593679dd809/skills/epic-hypothesis/SKILL.md)、[product-lifecycle-plays](https://github.com/deanpeters/Product-Manager-Skills/blob/222e27f4101d38146583874a92720593679dd809/skills/product-lifecycle-plays/SKILL.md)
3. [interview-me](https://github.com/mohitagw15856/pm-claude-skills/blob/fde8f72d31074d351e18219c01d1b7ff59ed7878/skills/interview-me/SKILL.md)、[interview-prep](https://github.com/mohitagw15856/pm-claude-skills/blob/fde8f72d31074d351e18219c01d1b7ff59ed7878/skills/interview-prep/SKILL.md)
4. [product-taste](https://github.com/RefoundAI/lenny-skills/blob/13598cc54e09399bc1bc1398b0fca284110efb2f/skills/product-taste/SKILL.md)、[product-vision](https://github.com/RefoundAI/lenny-skills/blob/13598cc54e09399bc1bc1398b0fca284110efb2f/skills/product-vision/SKILL.md)
