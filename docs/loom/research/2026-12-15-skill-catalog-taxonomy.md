# 外部 Agent Skill 集合該怎麼分類？

2026-12-15 · 探索筆記 · 分類與選型仍待驗證

**建議先用兩層領域瀏覽集合，以工作任務查找其中的 Skill。** 只有當同一子領域包含多個容易混淆的工作時，再加第三層。例子是「文件與出版 → 簡報」下的「建立可編輯投影片」與「合成圖片投影片」。兩者都可能產生 PPTX，交付檢查有別。這是待測假設，尚無檢索成效數據。

## 現有框架能回答哪些問題

| 來源 | 原有結構 | 在目錄中的用途與限制 |
| --- | --- | --- |
| [Agent Skills 規格](https://agentskills.io/specification) | name、description 必填，metadata 可自訂字串鍵值 | 讀取作者的名稱與用途，另保留目錄的分類。規格沒有規定跨專案領域表。 |
| [ESCO](https://esco.ec.europa.eu/en/classification/skill_main) | 區分知識與技能／能力，提供技能階層 | 拆開「資料倉儲知識」與「驗證資料模型」；保留原概念 URI，避免只靠翻譯合併。職業技能未涵蓋檔案可編輯性。 |
| [O*NET 工作活動](https://www.onetcenter.org/competencyFrameworks.html) 和 [任務對照表](https://www.onetcenter.org/dictionary/26.0/text/tasks_to_dwas.html) | 從一般到中層、詳細工作活動，另連接具體職業任務 | 用動詞加對象收集搜尋語句。同一活動能出現在不同職業。對照表引用 26.0 版格式，未匯入詞表。 |
| [SFIA 9](https://sfia-online.org/en/sfia-9/sfia-views/full-framework-view/) | 類別、子類別、專業技能及責任層級 | 可校對工程領域邊界。人的責任層級無法代表 agent 執行權限或品質。 |
| [W3C SKOS](https://www.w3.org/TR/skos-reference/) | 上下位、關聯及跨詞表對映 | 同一概念可有多個入口。跨表先記相關或近似，確認等義才用 exactMatch。無須為此先選定資料庫。 |

## 公開資料抽查

以 GitHub Git Trees API 固定 commit，遞迴讀取路徑，以結尾為 `/SKILL.md` 的檔案計數。下列五份樹均完整。這個數字包含可能的維護工具與範例，不能直接當成對外發布數。

| 集合快照 | 檔案 | 能從路徑看出什麼 |
| --- | ---: | --- |
| [Obsidian](https://github.com/obsidianmd/obsidian-skills/tree/43d0e1faa2/plugins/obsidian/skills) | 7 | 同一應用內含格式與操作，找 Canvas 可直接篩選格式。 |
| [Vercel](https://github.com/vercel-labs/agent-skills/tree/18e8440f8e/skills) | 9 | React 與部署共用發行者，需要不同任務入口。 |
| [dbt Labs](https://github.com/dbt-labs/dbt-agent-skills/tree/b8facde20b) | 17 | 包含 .claude 下的稽核工具。對外入口應再核對 [tile.json](https://github.com/dbt-labs/dbt-agent-skills/blob/b8facde20b/tile.json)。 |
| [Anthropic](https://github.com/anthropics/skills/tree/c82f95bc9d/skills) | 20 | 同一集合跨文件、設計及開發，允許多領域引用。 |
| [PM Skills](https://github.com/phuryn/pm-skills/tree/9af7bfd0bc) | 72 | 專業集合內也有 code-review 等跨域工作，保留原套件路徑。 |

**大型合集另查維護者索引。** [AAS 固定快照](https://github.com/sickn33/agentic-awesome-skills/blob/e25a9922c0830bde9287ce2da3f19562012918ba/skills_index.json) 的遞迴樹回傳 `truncated=true`。先前按目錄名稱取出的 3,802 不能代表全集。改讀 skills_index.json，逐列統計 id 和 category，取得 3,810 筆相異 ID、132 個分類值，30 個值各只有一筆。development 542 筆、security 281 筆、uncategorized 274 筆（7.2%）。ID 相異仍可能來自同一上游。

實例：blender-modeler 落在 uncategorized，json-canvas 在 productivity，huggingface-community-evals 在 testing。單靠來源分類尋找「3D 建模」會漏掉第一個；最後一個還有[原作者移除紀錄](https://github.com/huggingface/skills/commit/aafb3adfb80951cc90836cc6fd17bb345aa49eef)。應保留作者原分類、目錄對映與上游狀態三份資訊。此樣本只代表一個大型合集。

## 目錄基線與查找方式

以下 24 個入口來自初版人工草案。六組只為方便閱讀。領域大小差異明顯，尤其專業服務與生活仍需補樣本。

| 分組 | 候選領域 |
| --- | --- |
| 技術與工程 | 軟體工程、Web 開發、應用程式、雲端與基礎設施、資訊安全與隱私、硬體與實體工程、遊戲與互動 |
| 資料與 AI | 資料工程與資料庫、資料分析與 BI、AI 與機器學習、Agent 與自動化 |
| 設計與創作 | UI／UX、視覺與平面設計、3D 動畫與影音、寫作文件與出版 |
| 研究與知識 | 知識管理、研究與科學、教育與學習 |
| 商業與專業服務 | 產品與專案管理、行銷銷售與電商、財務投資與會計、企業營運、專業服務與公共領域 |
| 個人生活 | 個人生產力與生活 |

集合按原 repo 記一筆，登錄發行者、涵蓋領域與維護證據。個別入口按 repo、路徑、commit 辨識，另記任務、交付物、必要工具與可用狀態。目錄與匯入版本保留來源鏈。例：[AAS 改編版](https://github.com/sickn33/agentic-awesome-skills/blob/e25a9922c0/skills/blender-modeler/SKILL.md) 指向 [arjun988](https://github.com/arjun988/blender-skills/blob/7b6c2b12b0/.claude/skills/blender-modeler/SKILL.md)，[calebrisc 同名專案](https://github.com/calebrisc/blender-modeler/tree/c8f2459821) 則有背景執行路線。只按名稱去重會刪掉有用差異。

人氣比較限定同領域與相近時間窗。repo 星數與 CLI 安裝量各自記錄；另附實際問題、合併修正、測試或獨立產物驗收。例如 [BAMA #12](https://github.com/daveebbelaar/bama/pull/12) 涉及建置失敗後沿用舊檔，能支持維護紀錄，無法證明圖示品質。GitHub CONTRIBUTOR 標記本身也不足以判定作者獨立性。

## 如何判斷要不要第三層

固定候選版本，比較原作者分類、固定三層、兩層加任務與交付條件。先讓評閱者在看不到星數與安裝數時寫下合格交付，再記錄前三名命中、錯誤推薦、找第一筆合格來源的時間及無合適候選時能否停下。以下為測試題設計，尚未跑三種分類對照。

| 查詢 | 應保留的判斷 |
| --- | --- |
| 背景建模，保留可移動部件 | 能重開來源並單獨移動部件。只支援連線中 MCP 的路線須標示環境缺口。 |
| 原生圖示封裝 | 圖層可編輯、能編譯並檢視實際 32 像素輸出。建模與封裝應能分開搜尋。 |
| 查證合成資料模型中的比率 | 追查分母與粒度。缺定義時保留未知。 |
| 製作繁中簡報 | 重開後可改字及圖表資料，排除整頁圖片。 |
| 編輯 Canvas | 移動節點並重開，連線仍有效。 |
| 本機模型抽取評測 | 分開記逐欄正確率與指定硬體長輸入實測。 |
| 既有能力足以摘要輸入文字 | 外查次數為零。 |

再加入未用於建表的非工程查詢做盲評。只有當細分能排除實際誤選、保留合格入口且查找時間可接受，才保留該分支第三層。開放問題包括跨語言同義詞、稀疏領域何時拆分，以及社群參與與交付驗證各自需要多少證據。
