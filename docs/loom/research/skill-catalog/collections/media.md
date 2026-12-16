# 14　3D、動畫與影音

[總目錄](../README.md) · [統計口徑](../evaluation-criteria.md) · 2026-12-15

分開搜尋建模、時間軸與音訊。能生成素材不保證能完成最終合成。

| 集合與發行者 | 用途 | 可借用的方法或限制 |
| --- | --- | --- |
| 1 [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) · 官方 | 以 HTML 合成動態影片與字幕 | 借用分鏡和字幕覆疊策略，渲染需工具鏈 |
| 2 [remotion-dev/skills](https://github.com/remotion-dev/skills) · 官方 | 程式化影片、字幕與可重用元素 | 可借用時間軸分段，交付影片需 Remotion 渲染環境 |
| 3 [arjun988/blender-skills](https://github.com/arjun988/blender-skills) · 個人 | Blender 建模、風格與動畫 | 建模操作依賴 Blender MCP，保留幾何與場景組織方法 |
| 4 [elevenlabs/skills](https://github.com/elevenlabs/skills) · 官方 | 語音、配音、音樂與音效 | 按語音用途選取工作流，服務呼叫需 API 授權 |

## 維護與社群紀錄

PR、議題欄的數字為樣本計數，連結開啟其中一例。每列使用同一個集合編號。

| 編號 | 星數 | 入口名 | 推送日 · 活躍日 | 貢獻者 | PR | 議題 | 測試線索 | 證據 |
| --- | ---: | ---: | --- | ---: | ---: | ---: | --- | --- |
| 1 | 104,950 | 23 | 2026-12-15 · 2 | 27 | [27](https://github.com/heygen-com/hyperframes/pull/10278) | [2](https://github.com/heygen-com/hyperframes/issues/10240) | [檔案](https://github.com/heygen-com/hyperframes/blob/3b13ee8c26e23c803dec9952694b0cca7886d187/packages/inspector/tests/browser.ts) | 互動 |
| 2 | 9,405 | 14 | 2026-12-14 · 19 | 1 | 0 | [2](https://github.com/remotion-dev/skills/issues/28) | — | 待核 |
| 3 | 7,890 | 95 | 2026-12-10 · 6 | 2 | [1](https://github.com/arjun988/blender-skills/pull/14) | [1](https://github.com/arjun988/blender-skills/issues/9) | — | 待核 |
| 4 | 627 | 14 | 2026-12-08 · 11 | 9 | [13](https://github.com/elevenlabs/skills/pull/161) | [3](https://github.com/elevenlabs/skills/issues/135) | [檔案](https://github.com/elevenlabs/skills/blob/19f67eb4da5a6f66466f2f57baf01909d137241f/evals/agents/evals.json) | 互動 |

## 固定版本文件抽查

每庫兩份文件，確認入口格式。大型 repo 的抽樣只代表其中部分用途。

1. [reverse-any-video](https://github.com/heygen-com/hyperframes/blob/3b13ee8c26e23c803dec9952694b0cca7886d187/skills/reverse-any-video/SKILL.md)、[changelog-video](https://github.com/heygen-com/hyperframes/blob/3b13ee8c26e23c803dec9952694b0cca7886d187/.agents/skills/changelog-video/SKILL.md)
2. [remotion-docs](https://github.com/remotion-dev/skills/blob/5aa7ec5dea3e3f8dcb97345393b05a4f43648e1a/skills/remotion-docs/SKILL.md)、[remotion-maps](https://github.com/remotion-dev/skills/blob/5aa7ec5dea3e3f8dcb97345393b05a4f43648e1a/skills/remotion-maps/SKILL.md)
3. [blender-modeler](https://github.com/arjun988/blender-skills/blob/7b6c2b12b00c9774d4e504f785db32ce9761f250/.claude/skills/blender-modeler/SKILL.md)、[vfx-fx](https://github.com/arjun988/blender-skills/blob/7b6c2b12b00c9774d4e504f785db32ce9761f250/.claude/skills/vfx-fx/SKILL.md)
4. [voice-changer](https://github.com/elevenlabs/skills/blob/19f67eb4da5a6f66466f2f57baf01909d137241f/voice-changer/SKILL.md)、[voice-isolator](https://github.com/elevenlabs/skills/blob/19f67eb4da5a6f66466f2f57baf01909d137241f/voice-isolator/SKILL.md)
