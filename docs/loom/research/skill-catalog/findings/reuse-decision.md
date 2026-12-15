# 外部 Skill 怎麼借用，何時停止？

[集合目錄](../README.md) · [七題來源比較](source-comparison.md) · [簡報實驗](stage-reuse-pilot.md) · [查找對照](routing-check.md)

**採用人工備援。先寫一項目前做不到的驗收，再找能補這一項的方法。** 一般任務沿用現有能力。可先讀固定版本的文字與必要參照，不需安裝。暫時執行一樣會取得程序權限，這輪不採用。

## 拿到一份 Skill，怎麼決定？

| 選擇 | 成立條件 | 例子與停止點 |
| --- | --- | --- |
| Reference 參考 | 只有概念啟發，沒有可獨立測試的輸出 | 看成品風格。不得因此宣稱通過驗收。 |
| Extract 借一段 | 能說清輸入、操作、輸出與一個會失敗的例子，原工具可省略 | 借鍵盤巡檢項目，用現有瀏覽器操作。 |
| Compose 串接 | 下一段需要上一段的證據或狀態，交接時能保留限制，輸入改動後能重驗 | 從大綱帶入原數值與分母，再生成原生圖表。缺分母就刪去比率結論。 |
| Execute 完整執行 | 無法以既有能力取代必要工具，且版本、授權、相依、可讀寫範圍、網路與隔離方式都確認，另獲執行授權 | 只列待評估。本輪無外部 Skill 進入這一步。 |
| 停止 | 本地已足夠、缺專案事實、沒法驗收、必須越權，或候選僅改了檔案副檔名 | 明列缺哪項資料、機器或檢查，不再擴大搜尋。 |

交付先查同領域的動作。若只缺方法，才跨到相鄰領域找相同動作。16 題手工對照中，這樣比只查同領域多讀 5 筆，找回大綱與物件分組兩項。保留兩層瀏覽，將動作、產物和環境當篩選條件。這是目錄的設計決策，無通用分類標準或樣本外成效的主張。

**每次只記一行**。缺口｜來源與版本｜借用段落及略過步驟｜必要輸入與限制｜接手工具｜正例和反例｜變更後重驗項目。保留來源連結與自己的歸納，散布原文或腳本前另核授權。

## 五個跨領域檢查

只讀上游，用自寫合成案例驗收。先問最小方法能否排除錯誤，再改一項條件，檢查結論是否應撤回。以下測試能否抓到指定缺陷，未比較使用 Skill 前後的生產力。此輪由研究者自行設題與判讀，無獨立盲評。

### 1. 資料模型｜可借測試結構，業務口徑要另證

借 [dbt 的模型、輸入、預期結果](https://github.com/dbt-labs/dbt-agent-skills/blob/b8facde20b7a92c40ce3e6b86b71c4b92aa44040/skills/dbt/skills/adding-dbt-unit-test/SKILL.md#L59)。合成契約明訂每一天一列，期間按總分子除總分母，單日分母零輸出 NULL。SQLite 記憶體實算三天 (1,2)、(9,90)、(0,0)，得到 10/92 約 10.87%，逐日比率平均卻是 30%，第三天為 NULL。重複第一天後，按日分組計數大於一抓到第一天。

決定採 Extract。把粒度、空值、去重及加權規則寫進預期值。專案若缺欄位定義、上下游 SQL 和測試，兩個結果都不能當成真實定義。未跑 dbt、Redshift 或任何業務資料。

### 2. 介面｜能單獨借巡檢動作

借 [Impeccable 的鍵盤與響應式檢查](https://github.com/pbakaus/impeccable/blob/41a6f566f600a2519f80bb26ae4c17b4ce04693e/.agents/skills/impeccable/reference/audit.md#L17)。Chromium 以 Playwright 載入只有一個儲存控制項的 HTML。固定寬 460 px 的可點 div 在 320 與 1280 px 視窗按 Tab、Enter 均觸發 0 次，窄版文件寬 468 px。換原生 button 並限制最大寬 100%，兩種尺寸均觸發 1 次，文件寬分別 320 與 1280 px。

決定採 Extract。驗收焦點、觸發次數與溢出，三者各自判斷。此處同時修了兩處，未估算單一修正的效果，也未涵蓋整體無障礙。

### 3. 3D｜物件名稱不能代替移動驗收

借 [arjun988 的命名與分組](https://github.com/arjun988/blender-skills/blob/7b6c2b12b00c9774d4e504f785db32ce9761f250/.claude/skills/blender-modeler/SKILL.md#L30) 與 [calebrisc 的量測思路](https://github.com/calebrisc/blender-modeler/blob/c8f245982108e2627972768d4311cbe172b58137/SKILL.md)。以 Blender 4.3.2 背景模式建立兩個立方體，分別命名 Frame、Inset，存成 .blend 再重開。將 Inset 沿 X 移 1，讀取更新後世界座標。兩個獨立物件的位移為 (0,1)。只把 Frame 設成 Inset 的子物件，位移即變成 (1,1)。兩檔名稱都正確。

決定採 Compose。把可編輯源檔交給獨立移動測試，之後還須做實際造型的 32 px 辨識和原生封裝檢查。立方體只驗相依關係。未啟用 MCP，未執行作者工具。Blender 有擴充快取唯讀警告，兩檔均能重開。

### 4. 引用｜有效 DOI 仍可能引錯文章

借 [引用管理](https://github.com/K-Dense-AI/scientific-agent-skills/blob/157fc7be3a4b6784821be0b58fa19d69b26990e0/skills/citation-management/SKILL.md#L85) 與 [文獻回顧](https://github.com/K-Dense-AI/scientific-agent-skills/blob/157fc7be3a4b6784821be0b58fa19d69b26990e0/skills/literature-review/SKILL.md)。將裸 DOI 和 doi.org 網址正規化，再加另一個有效 DOI。三筆變兩筆。實查 Crossref，題名 Deep learning 只匹配 [LeCun 等人](https://api.crossref.org/works/10.1038/nature14539)，[Silver 等人](https://api.crossref.org/works/10.1038/nature16961) 是圍棋論文。

決定採 Compose。交接 DOI、題名、作者及支持主張的原文位置。前面三項吻合仍無從證明特定裝置速度。缺段落時只保留書目，撤回效能引述。

### 5. 產品需求｜撤回訪談後，需求也要重算

借 [訪談摘要](https://github.com/phuryn/pm-skills/blob/9af7bfd0bc47fdad43c2eaa7a43cd13918e7aaef/pm-product-discovery/skills/summarize-interview/SKILL.md)、[假設排序](https://github.com/phuryn/pm-skills/blob/9af7bfd0bc47fdad43c2eaa7a43cd13918e7aaef/pm-product-discovery/skills/prioritize-assumptions/SKILL.md) 和 [PRD](https://github.com/phuryn/pm-skills/blob/9af7bfd0bc47fdad43c2eaa7a43cd13918e7aaef/pm-execution/skills/create-prd/SKILL.md#L19)。手工編碼三條合成意見，A 想要草稿，B 偏好手寫，C 反對自動送出。草稿支持 1、自動送出支持 0、反對自動送出 1。撤回 A 後重算為 0、0、1。

決定採 Compose。初版只列「自選產生草稿能否減少編輯時間」為假設，測試時不送出。撤回後移除現有訪談支持的標記，保留反對意見。未測自動摘要品質，不能推估母體偏好。

## 簡報可以直接怎麼用？

使用者要可編輯繁中 PPTX，找到只做圖片的簡報 Skill。保留它的敘事順序和每頁主張，略過繪圖與整頁輸出。交接一列「標題候選、來源、分子分母、單位、限制、原生物件類型」。接手者可以駁回標題。用現有工具建立文字與圖表，重開並改動一個資料點，再核對內嵌表格、圖、標題與正文。

[先前試驗](stage-reuse-pilot.md) 中 40% 到 52% 改為 41% 到 52%，原生物件可改，差值標題仍寫 12 個百分點。應改成 11，並搜尋正文是否還有 40%。因此每一組都要做資料校驗，暫無充分證據要求每次讀完整大綱。

**採用條件**。能交出通過正例、擋下反例且可追來源的最小方法，才列成人工可用。依賴環境、資料或權限未確認時，僅列參考。自動查找、自動拆分和臨時執行均暫緩，直到獨立新題能確認減少漏選與返工，且本地可完成的對照題維持零外查。
