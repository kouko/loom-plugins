# 如何解讀來源與證據

[回到目錄](README.md) · 2026-12-15 · 定向抽樣，無全 GitHub 排名

六組平行調查，各負責四個領域。以領域詞、產品與作者尋找公開集合，納入專業人士、組織及社群專案。再集中回查 GitHub API。每筆領域對應至少抽到兩個不同父目錄名的 SKILL.md，文件含 name 及 description 行。只驗入口，未對每個套件做完整規格與宿主驗證。官方表示該發布方自己的集合，匯入內容仍按個別作者查證。

## 欄位與取樣

| 欄位 | 解讀 |
| --- | --- |
| 星數 | GitHub repo 的 stargazers_count。整套產品和大型單體庫會放大數字。CLI 安裝量未納入。 |
| 入口名 | Git Trees API 遞迴列出 SKILL.md，排除常見的測試、範例、模板、vendor 及 node_modules 目錄，按父目錄名去重。可能含內嵌副本、維護工具，或合併不同的同名入口。加號表示樹被截斷。 |
| 推送日 · 活躍日 | pushed_at 的 UTC 日期，及預設分支最近最多 20 個 commit 的不同 committer 日期數。這是活動分布線索，不能直接換算每月更新率。 |
| 貢獻者 | contributors 第一頁最多 30 筆中 type 為 User 的帳號數。包括維護者，未確認組織隸屬。 |
| PR | closed PR 按建立時間倒序取最多 30 筆，計有 merged_at 且作者為 User 的筆數。 |
| 議題 | closed issues 第一頁最多 50 筆，去掉 PR 後，計有留言、作者為 User、state_reason 為 completed 的議題。包含提案與一般討論。 |
| 測試線索 | 測試或 eval 目錄內的程式或資料檔範例，另補查 K12 的 CSV 規準。可能只測 repo 工具。破折號表示此次未找到，問號表示查詢失敗。 |

每個 repo 的取樣時間窗不同。原文連結固定 commit，星數和互動只代表採樣當下。入口總量、提交與社群活動均按整庫統計。目錄中的方法與限制是研究摘要，應回查完整上下文、相依資源及授權後再評估採用。

## 為什麼設四種標記

依下列順序套用，各 repo 只計一次。這是研究用分流規則，100 星是觀察線，不是品質門檻。

1. **修正（5）**。人工查看回報與回覆，找到明確修正或發布線索。這次只深入抽查部分案例。
2. **觀察（10）**。9 個低於 100 星，另 1 個檔案樹截斷。留作領域對照。
3. **互動（39）**。本次 PR 樣本中至少兩個合併作者，另有符合上述條件的議題。這兩項未必相互關聯。
4. **待核（41）**。其餘候選。himself65/finance-skills 的 PR 查詢缺值，未當成零。

## 社群回報是否真的獲得處理

| 原始回報 | 查到的後續 |
| --- | --- |
| [Expo #320](https://github.com/expo/skills/issues/320) | 預覽交接中的公開連結問題，討論提及兩次調整，另見 [#322](https://github.com/expo/skills/pull/322)。 |
| [Google #235](https://github.com/google/skills/issues/235) | YAML 相容性欄位解析錯誤，維護回覆連到修正提交。 |
| [寶玉 #216](https://github.com/JimLiu/baoyu-skills/issues/216) | 內嵌副本缺少上游變更，回報含可重現差異，維護者回覆已同步並新增同步工具。 |
| [Obsidian #163](https://github.com/obsidianmd/obsidian-skills/issues/163) | Cursor manifest 路徑建議獲採用，回覆指出發布版本 1.2.1。 |
| [Marketing #1171](https://github.com/coreyhaines31/marketingskills/issues/1171) | 重複版本欄位導致安裝問題，回覆指向 [#1174](https://github.com/coreyhaines31/marketingskills/pull/1174)。 |
| [反例：Supabase #168](https://github.com/supabase/agent-skills/issues/168) | 回報者釐清真正需要更新的是自行維護的版本，因而結案。不能把 closed 直接視為上游修復。 |

若要升級為可推薦的特定工作流，還需明確任務、輸入、環境、可檢查的交付物與獨立驗收結果。上述分類只決定優先查哪一份文件。
