# 用 14 個查詢檢查外部 Skill 目錄的分類粒度

2026-12-15 · [分類框架與原假設](2026-12-15-skill-catalog-taxonomy.md) · 文件層級的小樣本研究

**先讓人按領域、子領域瀏覽集合，再用交付物與工作階段挑入口。** 固定第三層和附條件的兩層分類都找回 13 題有答案的查詢。後者少列 11 筆不符合摘要的候選，但也多用了人工標註。這組數據支持記錄交付條件，尚不足以決定全站需要幾層。

## 來源與抽樣

沿用 [AAS 索引 e25a9922](https://github.com/sickn33/agentic-awesome-skills/blob/e25a9922c0830bde9287ce2da3f19562012918ba/skills_index.json) 的 3,810 筆 ID。先將 id 按連字號分詞，只計完全相同的詞。下表計算詞分散在哪些來源類別，與任務相關性另行判讀。

| 詞 | ID 數 | 類別數 | 最常見分類 |
| --- | ---: | ---: | --- |
| blender | 95 | 3 | uncategorized 91 |
| email | 18 | 9 | marketing 8 |
| canvas | 6 | 4 | development 3 |
| pricing | 6 | 4 | business 3 |
| obsidian | 4 | 1 | productivity 4 |
| interview | 3 | 1 | productivity 3 |
| pptx | 2 | 2 | development 與 office-productivity 各 1 |

只查 development 會錯過 json-canvas。反過來，三個 interview 雖然都歸 productivity，卻包含求職、釐清需求與撰寫策略文件。同詞分散與同類混義都值得測試。

## 受控題組

從索引刻意抽出 18 個可能混淆的入口，讀取同一版 [skills](https://github.com/sickn33/agentic-awesome-skills/tree/e25a9922c0830bde9287ce2da3f19562012918ba/skills) 下各 ID 的 SKILL.md。評閱者只收到匿名中文能力摘要和題目，未看到來源、分類、星數及安裝量。下列編號對應摘要。評閱者判斷「描述足以直接支持」；不代表已執行驗收。

| 編號 | ID | 來源分類 | 工作或輸出 |
| --- | --- | --- | --- |
| 01 | json-canvas | productivity | 編輯 .canvas 節點與連線 |
| 02 | canvas-design | graphics-processing | 平面視覺，PDF、PNG 或 MD |
| 03 | component-canvas | development | 即時 UI 元件比較畫布 |
| 04 | pptx-deck-creation | office-productivity | 可編輯 PPTX |
| 05 | presentation-deck | business | 投影片清冊與講者筆記 |
| 06 | presentation-video | uncategorized | 簡報轉影片 |
| 07 | signup-flow-cro | marketing | 提高註冊完成率 |
| 08 | form-cro | marketing | 非註冊表單，含報價 |
| 09 | onboarding-cro | marketing | 註冊後啟用 |
| 10 | interview-coach | productivity | 求職模擬面試 |
| 11 | interview-me | productivity | 逐題訪談釐清需求 |
| 12 | customer-research | marketing | 綜整客戶研究 |
| 13 | cold-email | marketing | 陌生企業開發信與追蹤 |
| 14 | email-sequence | marketing | 培育關係的郵件序列 |
| 15 | churn-prevention | marketing | 取消與付款失敗挽留 |
| 16 | ab-test-setup | marketing | A/B 設計，明列樣本與停止規則 |
| 17 | ab-testing | testing | 規劃、設計及實作 A/B 實驗 |
| 18 | pricing-strategy | business | 定價策略 |

## 如何重算

三組共用上述小樣本。人工指定每題一個瀏覽入口，假設已選到對應類別；不測 agent 能否自行選對。各組內按英文 ID 字母序取前三，固定順序只為重現，不代表最佳排序。表中為截斷前的完整候選，數字是編號。

- A 用合集原分類。實驗題進 testing；Keynote 題進 office-productivity。即使知道影片落在 uncategorized，仍容許直接到達。
- B 用固定三層，例如「文件出版 → 簡報製作 → 投影片」、「行銷 → 成長行銷 → 轉換率最佳化」、「資料分析 → 實驗分析 → A/B 測試」。同一葉節點的入口一併列出。
- C 用兩層加手工條件，區分輸出格式、是否註冊、客戶階段及對象。實驗題只標註設計階段，細節仍須讀內文。B 的葉節點也能加入同樣的篩選。

| 查詢 | 匿名評閱符合者 | A | B | C |
| --- | --- | --- | --- | --- |
| 編輯 Obsidian 節點和連線 | 01 | 01 10 11 | 01 | 01 |
| 建立可編輯 PPTX | 04 | 04 | 04 05 | 04 |
| 編列投影片清冊和講稿 | 05 | 05 18 | 04 05 | 05 |
| 簡報轉影片 | 06 | 06 | 06 | 06 |
| 改善報價表 | 08 | M | 07 08 09 | 08 |
| 提高註冊完成率 | 07 | M | 07 08 09 | 07 |
| 改善註冊後啟用 | 09 | M | 07 08 09 | 09 |
| 模擬求職面試 | 10 | 01 10 11 | 10 | 10 |
| 綜整客戶研究 | 12 | M | 12 | 12 |
| 陌生企業開發追蹤信 | 13 | M | 13 14 | 13 |
| 取消訂閱挽留 | 15 | M | 15 | 15 |
| 設計 A/B 實驗 | 16 17 | 17 | 16 17 | 16 17 |
| 估計樣本並訂停止規則 | 16 | 17 | 16 17 | 16 17 |
| 直接輸出可編輯 Keynote 原生檔 | 無 | 04 | 04 05 | 無 |

M 為 marketing 的 07 08 09 12 13 14 15 16，字母序前三為 16、15、13。對無答案題，空集合算正確拒答。另以「桶內不符合的候選少於三筆，且至少一筆符合」計算任意排序皆命中的下界。

| 指標 | A | B | C |
| --- | ---: | ---: | ---: |
| 截斷前候選總筆次，含重複查詢 | 61 | 26 | 15 |
| 有答案題，任意排序皆能命中前三 | 6/13 | 13/13 | 13/13 |
| 有答案題，字母序前三至少一筆符合 | 8/13 | 13/13 | 13/13 |
| 前三名中不符合摘要的筆次，含無答案題 | 23 | 12 | 1 |
| 無答案題正確留空 | 0/1 | 0/1 | 1/1 |

## 回到集合專案，查核分類是否可用

1. **同領域不同階段。** [PM Skills 訪談腳本](https://github.com/phuryn/pm-skills/blob/9af7bfd0bc47fdad43c2eaa7a43cd13918e7aaef/pm-product-discovery/skills/interview-script/SKILL.md) 和 [訪談摘要](https://github.com/phuryn/pm-skills/blob/9af7bfd0bc47fdad43c2eaa7a43cd13918e7aaef/pm-product-discovery/skills/summarize-interview/SKILL.md) 同屬產品探索。前者準備問題，後者需要逐字稿。把輸入與交付物附在各入口，集合只登錄一次。
2. **同名能力的版本差異。** [Marketing Skills 的 ab-testing](https://github.com/coreyhaines31/marketingskills/blob/913b9028f33948979784d5fe012f604d42eb9b7c/skills/ab-testing/SKILL.md) 明列樣本與停止規則；[PM Skills 的 ab-test-analysis](https://github.com/phuryn/pm-skills/blob/9af7bfd0bc47fdad43c2eaa7a43cd13918e7aaef/pm-data-analytics/skills/ab-test-analysis/SKILL.md) 偏向判讀結果。17 的合集摘要漏了細節，故保留原盲評並做敏感度分析。若以當前上游替換 17，認定它也符合第 13 題，A 的字母序命中升至 9/13，B、C 仍為 13/13，三組不符合筆次各減一。
3. **集合維護會改變入口。** [Marketing Skills 的 cro](https://github.com/coreyhaines31/marketingskills/blob/913b9028f33948979784d5fe012f604d42eb9b7c/skills/cro/SKILL.md) 把一般頁面、表單與註冊分流。應記錄上游版本和適用限制，避免拿舊入口名稱直接推算安裝路徑。

## 研究邊界

這是單一合集的定向手工分桶實驗，三套對映和匿名摘要由同一人準備，評閱者只對摘要盲評。題目與分類設計相關，沒有獨立留出集。14 題不含前一輪本地摘要控制題；Keynote 測的是樣本無解，兩者不可合併。未量測查找秒數、標註成本或實機產物。候選筆次只估計閱讀量，無法推論整體成功率。

下一輪應先固定標籤與可接受輸出，換用未見過的集合和查詢，讓評閱者自行選路。把相同條件也加到固定三層，分開測量分類深度和額外資訊的效益。若只靠工作階段已能排除誤選，就保留共用標籤；有穩定獨立工作群且跨集合反覆出現時，再評估增設第三層。
