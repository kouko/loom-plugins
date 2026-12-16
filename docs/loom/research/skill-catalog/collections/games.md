# 07　遊戲與互動

[總目錄](../README.md) · [統計口徑](../evaluation-criteria.md) · 2026-12-15

先選企劃或引擎實作。跨引擎設計規則與特定版本 API 應分別核對。

| 集合與發行者 | 用途 | 可借用的方法或限制 |
| --- | --- | --- |
| 1 [Donchitos/Claude-Code-Game-Studios](https://github.com/Donchitos/Claude-Code-Game-Studios) · 個人 | 遊戲工作室的企劃、架構與資產審查 | 可借用美術規範與資產盤點，完整協作依賴 Claude Code |
| 2 [gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) · 社群 | 多引擎選型、遊戲製作與試玩 | 先辨識引擎再安排試玩，確認版本相容性 |
| 3 [thedivergentai/Game-Dev-Agentic-Skills](https://github.com/thedivergentai/Game-Dev-Agentic-Skills) · 社群 | Godot 與 Bevy 的類型設計及工程模式 | 區分遊戲類型藍圖與引擎專用指引 |
| 4 [jammyfu/open-game-skills](https://github.com/jammyfu/open-game-skills) · 個人 | 遊戲手感、鏡頭與引擎適配 | 參照範例拆出鏡頭設計規則，社群規模較小 |

## 維護與社群紀錄

PR、議題欄的數字為樣本計數，連結開啟其中一例。每列使用同一個集合編號。

| 編號 | 星數 | 入口名 | 推送日 · 活躍日 | 貢獻者 | PR | 議題 | 測試線索 | 證據 |
| --- | ---: | ---: | --- | ---: | ---: | ---: | --- | --- |
| 1 | 43,250 | 78 | 2026-11-09 · 15 | 1 | [1](https://github.com/Donchitos/Claude-Code-Game-Studios/pull/129) | [5](https://github.com/Donchitos/Claude-Code-Game-Studios/issues/186) | — | 待核 |
| 2 | 15,343 | 83 | 2026-12-15 · 6 | 12 | [26](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/pull/92) | [8](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/issues/40) | [檔案](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/b673603e9cbb12c02bf8efe8f21881bbfeeae2e5/evals/triggers.json) | 互動 |
| 3 | 1,070 | 184 | 2026-10-16 · 5 | 1 | 0 | [2](https://github.com/thedivergentai/Game-Dev-Agentic-Skills/issues/6) | — | 待核 |
| 4 | 28 | 195 | 2026-11-15 · 6 | 2 | [25](https://github.com/jammyfu/open-game-skills/pull/26) | 0 | [檔案](https://github.com/jammyfu/open-game-skills/blob/cdd133e8fd71b45fb519c49cd3532b1bed3ec83c/tests/behavior/ab_experiment.py) | 觀察 |

## 固定版本文件抽查

每庫兩份文件，確認入口格式。大型 repo 的抽樣只代表其中部分用途。

1. [art-bible](https://github.com/Donchitos/Claude-Code-Game-Studios/blob/abc0de79d6ceb0b5d7aa693945849b3937afbe6a/.claude/skills/art-bible/SKILL.md)、[asset-audit](https://github.com/Donchitos/Claude-Code-Game-Studios/blob/abc0de79d6ceb0b5d7aa693945849b3937afbe6a/.claude/skills/asset-audit/SKILL.md)
2. [card-game](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/b673603e9cbb12c02bf8efe8f21881bbfeeae2e5/skills/genres/card-game/SKILL.md)、[godot-audio](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/b673603e9cbb12c02bf8efe8f21881bbfeeae2e5/skills/godot/godot-audio/SKILL.md)
3. [godot-rea](https://github.com/thedivergentai/Game-Dev-Agentic-Skills/blob/db004d74c40686ca2f7a35fe067b119a9cda593e/skills/godot-rea/SKILL.md)、[godot-master](https://github.com/thedivergentai/Game-Dev-Agentic-Skills/blob/db004d74c40686ca2f7a35fe067b119a9cda593e/skills/godot-master/SKILL.md)
4. [godot](https://github.com/jammyfu/open-game-skills/blob/cdd133e8fd71b45fb519c49cd3532b1bed3ec83c/skills/engines/godot/SKILL.md)、[game-qa](https://github.com/jammyfu/open-game-skills/blob/cdd133e8fd71b45fb519c49cd3532b1bed3ec83c/skills/disciplines/game-qa/SKILL.md)
