# 24　個人生產力與生活

[總目錄](../README.md) · [統計口徑](../evaluation-criteria.md) · 2026-12-15

行事曆連線和本機筆記可分流。旅行與居家仍缺充分社群證據。

| 集合與發行者 | 用途 | 可借用的方法或限制 |
| --- | --- | --- |
| 1 [googleworkspace/cli](https://github.com/googleworkspace/cli) · 社群 | 日程摘要與郵件轉待辦 | 可參考將訊息整理成任務的欄位，讀寫 Workspace 需對應授權 |
| 2 [ballred/obsidian-claude-pkm](https://github.com/ballred/obsidian-claude-pkm) · 個人 | 每日行程、待辦回顧與晚間反思 | 將一天的規劃及反思寫入同一則每日筆記 |
| 3 [davekilleen/Dex](https://github.com/davekilleen/Dex) · 個人 | 規劃每日工作 | 注意每日規劃依賴專案內的 Node hook |
| 4 [xcrrr/claude-skills](https://github.com/xcrrr/claude-skills) · 個人 | 將每週目標拆成待辦事項 | 從模糊目標拆出具體下一步 |
| 5 [mostafa-drz/claude-skills](https://github.com/mostafa-drz/claude-skills) · 個人 | 旅行行程與工作日時間線 | 從既有討論逐日排程，時間線保留來源 |

## 維護與社群紀錄

PR、議題欄的數字為樣本計數，連結開啟其中一例。每列使用同一個集合編號。

| 編號 | 星數 | 入口名 | 推送日 · 活躍日 | 貢獻者 | PR | 議題 | 測試線索 | 證據 |
| --- | ---: | ---: | --- | ---: | ---: | ---: | --- | --- |
| 1 | 32,781 | 95 | 2026-12-11 · 4 | 29 | [2](https://github.com/googleworkspace/cli/pull/1001) | [2](https://github.com/googleworkspace/cli/issues/987) | — | 互動 |
| 2 | 1,910 | 13 | 2026-02-18 · 11 | 3 | [4](https://github.com/ballred/obsidian-claude-pkm/pull/10) | 0 | — | 待核 |
| 3 | 531 | 128 | 2026-12-09 · 5 | 13 | [28](https://github.com/davekilleen/Dex/pull/868) | [3](https://github.com/davekilleen/Dex/issues/832) | [檔案](https://github.com/davekilleen/Dex/blob/013cdf10c4c8c211f0b1aa73de2e5de00c251fe3/.agents/skills/commitments/evals/trigger-cases.yaml) | 待核 |
| 4 | 6 | 69 | 2026-03-19 · 2 | 1 | 0 | 0 | — | 觀察 |
| 5 | 5 | 61 | 2026-11-17 · 12 | 1 | [20](https://github.com/mostafa-drz/claude-skills/pull/62) | 0 | [檔案](https://github.com/mostafa-drz/claude-skills/blob/3d409fab1457e3a10e87891f18833de760ddc8ea/code/change-timeline/evals/evals.json) | 觀察 |

## 固定版本文件抽查

每庫兩份文件，確認入口格式。大型 repo 的抽樣只代表其中部分用途。

1. [gws-calendar-agenda](https://github.com/googleworkspace/cli/blob/8e945eed02a8230af122ec6247cc218d28c1f1ce/skills/gws-calendar-agenda/SKILL.md)、[gws-workflow-email-to-task](https://github.com/googleworkspace/cli/blob/8e945eed02a8230af122ec6247cc218d28c1f1ce/skills/gws-workflow-email-to-task/SKILL.md)
2. [daily](https://github.com/ballred/obsidian-claude-pkm/blob/ef1e4da2f30789334aa08c756f66913570f937a5/vault-template/.claude/skills/daily/SKILL.md)、[weekly](https://github.com/ballred/obsidian-claude-pkm/blob/ef1e4da2f30789334aa08c756f66913570f937a5/vault-template/.claude/skills/weekly/SKILL.md)
3. [daily-plan](https://github.com/davekilleen/Dex/blob/013cdf10c4c8c211f0b1aa73de2e5de00c251fe3/.agents/skills/daily-plan/SKILL.md)、[daily-review](https://github.com/davekilleen/Dex/blob/013cdf10c4c8c211f0b1aa73de2e5de00c251fe3/.agents/skills/daily-review/SKILL.md)
4. [habit-builder](https://github.com/xcrrr/claude-skills/blob/145342ceff6318d2f5ffe8f95473fecc8b27d1e9/skills/productivity/habit-builder/SKILL.md)、[task-planner](https://github.com/xcrrr/claude-skills/blob/145342ceff6318d2f5ffe8f95473fecc8b27d1e9/skills/productivity/task-planner/SKILL.md)
5. [day-timeline](https://github.com/mostafa-drz/claude-skills/blob/3d409fab1457e3a10e87891f18833de760ddc8ea/desktop/day-timeline/SKILL.md)、[make-it-itinerary](https://github.com/mostafa-drz/claude-skills/blob/3d409fab1457e3a10e87891f18833de760ddc8ea/desktop/make-it-itinerary/SKILL.md)
