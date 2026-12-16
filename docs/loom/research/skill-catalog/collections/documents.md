# 15　寫作、文件與出版

[總目錄](../README.md) · [統計口徑](../evaluation-criteria.md) · 2026-12-15

原生 Office 文件查 Anthropic，論文與創作按語言及投稿格式細分。

| 集合與發行者 | 用途 | 可借用的方法或限制 |
| --- | --- | --- |
| 1 [anthropics/skills](https://github.com/anthropics/skills) · 官方 | 可編輯簡報、文書、PDF 與試算表 | 可獨立參考原生圖表和文件結構驗證 |
| 2 [WenyuChiou/academic-writing-skills](https://github.com/WenyuChiou/academic-writing-skills) · 個人 | 繁中、簡中與英文學術寫作及審稿 | 按語言選擇寫作或審稿入口，語言版本分開計數 |
| 3 [haowjy/creative-writing-skills](https://github.com/haowjy/creative-writing-skills) · 個人 | 創作研究、角色模擬與寫作技巧 | 先用角色視角檢查情節動機，再修訂段落 |
| 4 [bahayonghang/academic-writing-skills](https://github.com/bahayonghang/academic-writing-skills) · 個人 | LaTeX 論文、Typst 排版、答辯與投稿 | 可獨立參考文稿稽核，編譯另需對應工具 |

## 維護與社群紀錄

PR、議題欄的數字為樣本計數，連結開啟其中一例。每列使用同一個集合編號。

| 編號 | 星數 | 入口名 | 推送日 · 活躍日 | 貢獻者 | PR | 議題 | 測試線索 | 證據 |
| --- | ---: | ---: | --- | ---: | ---: | ---: | --- | --- |
| 1 | 208,173 | 19 | 2026-12-04 · 18 | 16 | [6](https://github.com/anthropics/skills/pull/2335) | [2](https://github.com/anthropics/skills/issues/2190) | [檔案](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/claude-api/shared/evals/report/build-report-lite.mjs) | 互動 |
| 2 | 700 | 6 | 2026-12-06 · 7 | 1 | [30](https://github.com/WenyuChiou/academic-writing-skills/pull/65) | 0 | [檔案](https://github.com/WenyuChiou/academic-writing-skills/blob/dda89236d43e40dbc47fb255a94cccee0b033e72/evals/comment_concern_cases.json) | 待核 |
| 3 | 654 | 25 | 2026-12-15 · 9 | 3 | [4](https://github.com/haowjy/creative-writing-skills/pull/13) | [3](https://github.com/haowjy/creative-writing-skills/issues/9) | [檔案](https://github.com/haowjy/creative-writing-skills/blob/399f8b0eebcd56d3f0b5928278fd266ba7f558bb/plugin/claude/skills/ai-checker/tests/test_ai_check.py) | 互動 |
| 4 | 601 | 8 | 2026-12-10 · 5 | 5 | [29](https://github.com/bahayonghang/academic-writing-skills/pull/40) | [2](https://github.com/bahayonghang/academic-writing-skills/issues/9) | [檔案](https://github.com/bahayonghang/academic-writing-skills/blob/3f908f9866b9d086909494c3acdb46fd61a66054/academic-writing-skills/academic-defense-beamer/evals/evals.json) | 互動 |

## 固定版本文件抽查

每庫兩份文件，確認入口格式。大型 repo 的抽樣只代表其中部分用途。

1. [pptx](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/pptx/SKILL.md)、[pdf](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/pdf/SKILL.md)
2. [academic-writing-skills](https://github.com/WenyuChiou/academic-writing-skills/blob/dda89236d43e40dbc47fb255a94cccee0b033e72/skills/academic-writing-skills/SKILL.md)、[academic-writing-skills-zh-cn](https://github.com/WenyuChiou/academic-writing-skills/blob/dda89236d43e40dbc47fb255a94cccee0b033e72/skills/academic-writing-skills-zh-cn/SKILL.md)
3. [character-sim](https://github.com/haowjy/creative-writing-skills/blob/399f8b0eebcd56d3f0b5928278fd266ba7f558bb/skills/character-sim/SKILL.md)、[writing-staffing](https://github.com/haowjy/creative-writing-skills/blob/399f8b0eebcd56d3f0b5928278fd266ba7f558bb/skills/writing-staffing/SKILL.md)
4. [paper-audit](https://github.com/bahayonghang/academic-writing-skills/blob/3f908f9866b9d086909494c3acdb46fd61a66054/academic-writing-skills/paper-audit/SKILL.md)、[typst-paper](https://github.com/bahayonghang/academic-writing-skills/blob/3f908f9866b9d086909494c3acdb46fd61a66054/academic-writing-skills/typst-paper/SKILL.md)
