# 同一個目的，找交付來源和找方法有何不同？

[分類決策](../taxonomy.md) · [原始標註](../capabilities.md) · [後續簡報實驗](../../2026-12-15-skill-stage-reuse.md)

2026-12-15 · 研究分支的手工對照。八個情境各出兩題，刻意包含同庫不同入口、跨子領域和跨領域。各題預先指定一個可追查的來源作為檢查點。以下計算清單是否保留該來源，不衡量排序、交付品質或所有可能的正解。

## 結果

| 篩選方法 | 交付保留 | 方法保留 | 候選總筆次 |
| --- | ---: | ---: | ---: |
| A 原領域全頁 | 8/8 | 6/8 | 66 |
| B 領域與子領域都相同 | 8/8 | 4/8 | 28 |
| C 領域相同且動作符合 | 8/8 | 6/8 | 34 |
| D 加查相鄰領域的相同動作 | 8/8 | 8/8 | 42 |
| E 交付採 C，方法採 D | 8/8 | 8/8 | 39 |

B 漏掉指標設計與 Wiki 稽核。兩者和原交付在同一領域內，改用動作就能找回。寶玉大綱與 Blender 物件分組則在其他領域，C 仍漏掉。E 用五筆額外閱讀量找回這兩項。這是用本批案例設計的對照，尚無獨立樣本能證明 E 的優勢會延續。

## 重算方式

每題從第一欄的領域和子領域出發，動作取第二欄。以能力索引每列為一筆，依上表取集合。D 對 15 加查 13，對 03 加查 14，兩題型共用相同連結，其他領域沿用 C。這兩條單向連結依案例人工指定，實際查詢能否選對入口仍待驗證。✓ 表示候選中有指定編號的集合，× 表示沒有；數字為清單長度，跨題重複計入。點選固定版本可核對入口。

| 起點 | 意圖與動作 | 查詢 | 追查目標 | A | B | C | D |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| 15 辦公文件 | 交付 · 生成 | 產出文字與圖表可改的簡報 | [15.1 pptx](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/pptx/SKILL.md) | ✓4 | ✓1 | ✓3 | ✓6 |
| 15 辦公文件 | 方法 · 規劃 | 借逐頁敘事大綱，停在圖片生成前 | [13.1 baoyu-slide-deck](https://github.com/JimLiu/baoyu-skills/blob/bf1ff076e25f8da4a339eb1c8cf03361fea5ea4c/skills/baoyu-slide-deck/SKILL.md) | ×4 | ×1 | ×1 | ✓3 |
| 18 教學設計 | 交付 · 生成 | 建立一份課堂教案 | [18.2 k12-lesson-plan-creation](https://github.com/anthropics/k12-teacher-skills/blob/48a3b672c2a5ee785140c27695de97848a69fcf1/plugin/skills/k12-lesson-plan-creation/SKILL.md) | ✓4 | ✓2 | ✓2 | ✓2 |
| 18 教學設計 | 方法 · 審查 | 借用既有課程的參與及表達檢查 | [18.1 udl-lesson-auditor](https://github.com/GarethManning/education-agent-skills/blob/17b648edd3aeab085f3cae80c5c0d769b71cf7c1/skills/inclusive-design/udl-lesson-auditor/SKILL.md) | ✓4 | ✓2 | ✓1 | ✓1 |
| 19 產品探索 | 交付 · 整理 | 將訪談逐字稿整理成摘要 | [19.1 summarize-interview](https://github.com/phuryn/pm-skills/blob/9af7bfd0bc47fdad43c2eaa7a43cd13918e7aaef/pm-product-discovery/skills/summarize-interview/SKILL.md) | ✓4 | ✓2 | ✓1 | ✓1 |
| 19 產品探索 | 方法 · 規劃 | 借訪談前的問題設計 | [19.1 interview-script](https://github.com/phuryn/pm-skills/blob/9af7bfd0bc47fdad43c2eaa7a43cd13918e7aaef/pm-product-discovery/skills/interview-script/SKILL.md) | ✓4 | ✓2 | ✓3 | ✓3 |
| 09 資料探索 | 交付 · 生成 | 將查詢結果製成圖表 | [09.1 create-viz](https://github.com/anthropics/knowledge-work-plugins/blob/f25a35d97b8f776bae5361a19172c4d23b7694d6/data/skills/create-viz/SKILL.md) | ✓4 | ✓2 | ✓1 | ✓1 |
| 09 資料探索 | 方法 · 規劃 | 先定義指標與護欄 | [09.2 design-kpis](https://github.com/openai/plugins/blob/b81fd9eb0c96f5cfa06cab4479560bdec4c52592/plugins/data-analytics/skills/design-kpis/SKILL.md) | ✓4 | ×2 | ✓2 | ✓2 |
| 24 日程 | 交付 · 整理 | 列出跨行事曆近期事件 | [24.1 gws-calendar-agenda](https://github.com/googleworkspace/cli/blob/8e945eed02a8230af122ec6247cc218d28c1f1ce/skills/gws-calendar-agenda/SKILL.md) | ✓5 | ✓3 | ✓5 | ✓5 |
| 24 日程 | 方法 · 規劃 | 借用承諾與優先順序安排法 | [24.3 daily-plan](https://github.com/davekilleen/Dex/blob/013cdf10c4c8c211f0b1aa73de2e5de00c251fe3/.agents/skills/daily-plan/SKILL.md) | ✓5 | ✓3 | ✓4 | ✓4 |
| 17 文獻與引用 | 交付 · 整理 | 整理文獻回顧 | [17.2 literature-review](https://github.com/K-Dense-AI/scientific-agent-skills/blob/157fc7be3a4b6784821be0b58fa19d69b26990e0/skills/literature-review/SKILL.md) | ✓4 | ✓2 | ✓2 | ✓2 |
| 17 文獻與引用 | 方法 · 驗證 | 借用引文資料核對方式 | [17.2 citation-management](https://github.com/K-Dense-AI/scientific-agent-skills/blob/157fc7be3a4b6784821be0b58fa19d69b26990e0/skills/citation-management/SKILL.md) | ✓4 | ✓2 | ✓2 | ✓2 |
| 16 筆記與畫布 | 交付 · 生成 | 建立可編輯節點與連線 | [16.1 json-canvas](https://github.com/obsidianmd/obsidian-skills/blob/43d0e1faa2c671b07264cfd5e2406d6f5745eba5/plugins/obsidian/skills/json-canvas/SKILL.md) | ✓4 | ✓1 | ✓1 | ✓1 |
| 16 筆記與畫布 | 方法 · 審查 | 借用孤頁與失效引用檢查 | [16.3 wiki-lint](https://github.com/kfchou/wiki-skills/blob/981261723217bd3805ca4260c5deb0751804509a/skills/wiki-lint/SKILL.md) | ✓4 | ×1 | ✓2 | ✓2 |
| 03 桌面應用 | 交付 · 發布 | 以原生工具封裝分層圖示 | [03.3 app-icon](https://github.com/daveebbelaar/bama/blob/22dc792ea040a35270c219c669f626594267aa1f/skills/design/app-icon/SKILL.md) | ✓4 | ✓1 | ✓2 | ✓2 |
| 03 桌面應用 | 方法 · 建置 | 借用建模時物件與集合分組方式 | [14.3 blender-modeler](https://github.com/arjun988/blender-skills/blob/7b6c2b12b00c9774d4e504f785db32ce9761f250/.claude/skills/blender-modeler/SKILL.md) | ×4 | ×1 | ×2 | ✓5 |

## 反例與停止條件

- 19.1 同時涵蓋擬題和整理逐字稿，17.2 同時涵蓋文獻回顧和引文管理。命中 repo 後，還要根據現有輸入選擇文件。沒有逐字稿時，不能把擬題當成已完成訪談摘要。
- 15.1 是可編輯簡報的候選。13.1 的大綱可借用，整頁圖片不滿足原生文字和圖表要求。若指定可編輯 Keynote 原生檔，這兩份文件都不足以認定可交付。
- 03.3 需要 macOS 和 Xcode。14.3 可以提供場景分組參考，實際操作依賴 MCP。缺少工具時，即使方法有用，也要分開回報哪一段仍未完成。
- 已有本地能力能完成的例行摘要，在進入目錄前即可停止。上表只計需要找來源的題目。

本輪的問題、動作、頁面連結與目標由同一研究者編製。未使用獨立盲評，未執行外部 Skill，也未計算秒數。下一階段應固定這批標註，換用新題材比較原流程、只借判準與交接完整中間產物，分別驗收可編輯性與內容價值。
