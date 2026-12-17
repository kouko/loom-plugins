# 18　教育與學習

[總目錄](../README.md) · [統計口徑](../evaluation-criteria.md) · 2026-12-15

區分教師備課、學生練習與教材發布。教材評量要看年級、課程和地區。

| 集合與發行者 | 用途 | 可借用的方法或限制 |
| --- | --- | --- |
| 1 [GarethManning/education-agent-skills](https://github.com/GarethManning/education-agent-skills) · 個人 | 課程設計、鷹架與學習回饋 | 按學生卡點安排漸進提示，保留學生自主解題空間 |
| 2 [anthropics/k12-teacher-skills](https://github.com/anthropics/k12-teacher-skills) · 官方 | 中小學教案、差異化教學與理解檢核 | 把理解檢核獨立放在授課前後，對照學習目標 |
| 3 [flysheep-ai/education-skills](https://github.com/flysheep-ai/education-skills) · 社群 | 中國高考各科輔導 | 題型與評分規則有地區差異，適合借用分科結構 |
| 4 [kevintsai1202/teaching-site-skills](https://github.com/kevintsai1202/teaching-site-skills) · 個人 | 課程大綱、教材與教學網站製作 | 先完成教學大綱，再按電子書或網站選擇呈現方式 |

## 維護與社群紀錄

PR、議題欄的數字為樣本計數，連結開啟其中一例。每列使用同一個集合編號。

| 編號 | 星數 | 入口名 | 推送日 · 活躍日 | 貢獻者 | PR | 議題 | 測試線索 | 證據 |
| --- | ---: | ---: | --- | ---: | ---: | ---: | --- | --- |
| 1 | 1,149 | 173 | 2026-12-05 · 10 | 2 | [6](https://github.com/GarethManning/education-agent-skills/pull/23) | [6](https://github.com/GarethManning/education-agent-skills/issues/21) | [檔案](https://github.com/GarethManning/education-agent-skills/blob/17b648edd3aeab085f3cae80c5c0d769b71cf7c1/evals/blind_compare.py) | 互動 |
| 2 | 697 | 4 | 2026-12-07 · 6 | 2 | [5](https://github.com/anthropics/k12-teacher-skills/pull/15) | [1](https://github.com/anthropics/k12-teacher-skills/issues/1) | [規準](https://github.com/anthropics/k12-teacher-skills/blob/48a3b672c2a5ee785140c27695de97848a69fcf1/evals/k12-check-for-understanding/rubrics/math.csv) | 互動 |
| 3 | 136 | 5 | 2026-01-30 · 1 | 1 | 0 | 0 | — | 待核 |
| 4 | 54 | 11 | 2026-05-15 · 2 | 1 | 0 | 0 | — | 觀察 |

## 固定版本文件抽查

每庫兩份文件，確認入口格式。大型 repo 的抽樣只代表其中部分用途。

1. [udl-lesson-auditor](https://github.com/GarethManning/education-agent-skills/blob/17b648edd3aeab085f3cae80c5c0d769b71cf7c1/skills/inclusive-design/udl-lesson-auditor/SKILL.md)、[lesson-opening-designer](https://github.com/GarethManning/education-agent-skills/blob/17b648edd3aeab085f3cae80c5c0d769b71cf7c1/plugins/edu-core/skills/lesson-opening-designer/SKILL.md)
2. [k12-lesson-prep](https://github.com/anthropics/k12-teacher-skills/blob/48a3b672c2a5ee785140c27695de97848a69fcf1/plugin/skills/k12-lesson-prep/SKILL.md)、[k12-lesson-plan-creation](https://github.com/anthropics/k12-teacher-skills/blob/48a3b672c2a5ee785140c27695de97848a69fcf1/plugin/skills/k12-lesson-plan-creation/SKILL.md)
3. [gaokao-chinese-tutor](https://github.com/flysheep-ai/education-skills/blob/b4c935210206d38cc4990cfe7dc02ba2f946c29f/gaokao-chinese-tutor/SKILL.md)、[gaokao-english-tutor](https://github.com/flysheep-ai/education-skills/blob/b4c935210206d38cc4990cfe7dc02ba2f946c29f/gaokao-english-tutor/SKILL.md)
4. [course-outline-design](https://github.com/kevintsai1202/teaching-site-skills/blob/8ef63880775765d21513a480d7aa662b30e3a0ac/course-outline-design/SKILL.md)、[teaching-site](https://github.com/kevintsai1202/teaching-site-skills/blob/8ef63880775765d21513a480d7aa662b30e3a0ac/teaching-site/SKILL.md)
