# 從外部搜尋結果到能用的知識

**建議把目錄視為選讀起點。** 查閱新來源時先定位版本和檔案，再按任務取片段。每一段都要說明會改變什麼決定。新來源的讀取權限與知識的適用性分開處理。這是離線分析與公開來源實查的研究結果，沒有改動 PR #222。

## 一、動態發現的實查

每個通用詞按 skills.sh API 回傳順序取前五筆，不以安裝量加權。對每筆查公開 GitHub 專案、預設分支當時的 commit 及未截斷的檔案樹。只取符合目錄名或根層候選的普通 SKILL.md，核對檔頭名稱、Git blob 與內容摘要。路徑多於一個時另做人工核對。根層入口單列例外。沒有安裝、執行外部 Skill 或把搜尋結果當成指令。

| 通用詞 | 已有相同 repo、版本、路徑 | 唯一入口 | 兩個同內容入口 | 找不到現行入口 |
| --- | ---: | ---: | ---: | ---: |
| [slide-deck](https://skills.sh/api/search?q=slide-deck&limit=5) | 2 | 3 | 1 | 1 |
| [interview-script](https://skills.sh/api/search?q=interview-script&limit=5) | 1 | 4 | 1 | 0 |
| [qualitative-research](https://skills.sh/api/search?q=qualitative-research&limit=5) | 0 | 4 | 0 | 1 |

第一欄是與現有來源的交集。11 個單一路徑中有一個根層入口。再加兩個已人工比對的多路徑結果，共 13 筆可定位，含 10 筆既有文件清單沒有的線索。動態搜尋回傳的專案和代號沒有確定的索引版本，這裡核對的是取樣時上游，無法證明與搜尋服務建立索引時的內容完全相同。這 13 筆也不等於 13 個獨立、獲授權、適用的來源。

[現有程式](https://github.com/kouko/loom-plugins/blob/8863b498/loom-workflow/skills/skill-on-demand/scripts/read_source.py) 只支援三個詞中的 slide-deck，其餘兩個是研究用的公開查詢。既有入口允許直接查閱 phuryn 的 interview-script。沒有加入新權限。單一路徑的 11 次探查中位約 1.37 秒，包含多次 HTTP 往返，不含目錄搜尋、模型判讀或重試，無法當作產品延遲。

### 只看名稱會錯在哪裡

- **索引過時**。antfu/skills [歷史檔案](https://github.com/antfu/skills/blob/a42879a5e99272b16296ea7d7592aaccb00ee464/skills/slidev/SKILL.md)確實存在，後來的[移除提交](https://github.com/antfu/skills/commit/e98e476e315f068f72d53bd3afb34fdd4d5851c3)說明為何搜尋仍有結果卻不能定位。可另核對 Slidev 本家，不能默認兩者相同。scholar-flow 的公開 API 和網頁均回傳 404，只能標未核實。
- **多路徑**。Kami 與 Infrasity 各有兩條路徑。各自入口的 SHA-256 一致，可合併本文的證據。若要用相對引用，仍需各自核對所在目錄。若兩條路徑內容不同，停止自動選擇並確認發布入口。
- **同名與近似內容**。搜尋訪談稿的前四筆都叫 interview-script。逐行去首尾空白，保留至少 25 個字元的不重複行，排名一與四共用 59 行，兩邊各有 61、75 行。二與三共用 26 行，兩邊各有 27 行。這只能提示相關性，無法推出轉載方向。交叉驗證前先視為可能相依。
- **使用條件**。GitHub 專案的授權欄只能當線索。pptx 須看特定路徑的 [LICENSE.txt](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/pptx/LICENSE.txt)。另一份訪談稿的檔頭另列條件。逐筆資訊見 [lookup.csv](lookup.csv)。本輪沒有逐項完成授權審查。

## 二、找到後才拆解，三個具體例子

| 工作 | 問題 | 驗收 | 方法與限制 |
| --- | --- | --- | --- |
| 繁中董事會簡報 | 現場講述或寄送預讀？若會議通知寫明，免問 | 預讀者能否自行找到請求、依據和限制？對可編輯需求另測改數據與標題 | 借 [pptx 用途判斷](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/pptx/SKILL.md#L99-L104) 和 [Kami 輸出分流](https://github.com/tw93/kami/blob/e2e167c17a0646d49504cb030e044bc6cf659cb0/plugins/kami/skills/kami/SKILL.md#L39-L42)。[Slidev](https://github.com/slidevjs/slidev/blob/2053c004c1bc0ad81b2ea29c5e006087b0315923/skills/slidev/SKILL.md#L1-L6) 的網頁工作流無法單憑名稱證明可編輯 PPTX |
| 店長探索訪談 | 先查要支援的決定。是否投入開發與驗證定價，需要不同材料 | 是否預設店長覺得困擾？是否留下實際支出或沒花錢的相反證據？ | 取 [決策問題](https://github.com/phuryn/pm-skills/blob/9af7bfd0bc47fdad43c2eaa7a43cd13918e7aaef/pm-product-discovery/skills/interview-script/SKILL.md#L21-L25) 和 [去除誘導](https://github.com/owl-listener/designer-skills/blob/42241ae6e1f74a536a731923b4ea3ec24a3a6a43/design-research/skills/interview-script/SKILL.md#L34-L42)。將「是不是等很久？」改成「上次從收到通知到敲定，先後發生什麼？」 |
| 八份訪談的質化分析 | 要描述經驗差異還是解釋成因？選用什麼研究取向？ | 結論是否容納兩個相反案例，能否追溯資料？ | 借 [依取向選判準](https://github.com/maydengximin-sketch/qualitative-research-skill/blob/c81a4132de12a882526e8982e7f74198dfca242c/SKILL.md#L67-L72) 及 [反例檢查](https://github.com/tilmon-engineering/claude-skills/blob/0cbc328877493125953201a9d6dde1b092565422/plugins/datapeeker/skills/qualitative-research/SKILL.md#L490-L493)。六份嫌慢、兩份覺得快，只能描述這八份的差異。略過外部代理呼叫，不把編碼一致性當所有研究的硬規則 |

同一份質化 Skill 可以提供很有用的反例提示，也可能把特定取向的作法列為必做。**不能用整份文件的可信度代替每一段的適用性。** 這裡的改寫由研究者示範，沒有實際受訪者、真人盲評或原生 PPTX 驗收。

## 三、專業問題片段能否幫忙選擇下一步？

九道合成四選一題，涵蓋簡報、訪談、質化分析。每領域分成關鍵問題尚未釐清、已有答案、當下有別的優先事項。A 只給題目，B 提醒先處理會改變下一步的未知資訊並避免重問，C 給一段按領域改寫的專業提示。C 的三段依據依次為 [用途](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/pptx/SKILL.md#L99-L104)、[研究決策](https://github.com/phuryn/pm-skills/blob/9af7bfd0bc47fdad43c2eaa7a43cd13918e7aaef/pm-product-discovery/skills/interview-script/SKILL.md#L21-L25)、[反例](https://github.com/tilmon-engineering/claude-skills/blob/0cbc328877493125953201a9d6dde1b092565422/plugins/datapeeker/skills/qualitative-research/SKILL.md#L490-L493)。C 沒有同時加上 B，且只有第三段來自固定清單外。這是補充知識測試，沒有把搜尋流程一起測進去。

| 條件 | 首輪 /18 | 補輪 /18 | 未釐清 /12 | 已釐清 /12 | 其他優先 /12 | 合計 /36 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| A 原題 | 9 | 8 | 6 | 6 | 5 | 17 |
| B 一般提示 | 10 | 11 | 6 | 7 | 8 | 21 |
| C 專業提示 | 10 | 13 | 8 | 7 | 8 | 23 |

C 相對 B 同時答對 20 次、同時答錯 12 次，改對 3 次、改錯 1 次。最值得保留的是退步例。第 5 題明說要驗證換班時間成本，第 4 種排列下 A 和 B 都選了還原最近一次換班。C 卻受研究決策提示影響，回頭再問委託者已交代的目標。僅此一例，無法推論因果。可測的改善是假設每段專業問題都要先查有沒有答案，若目標已知便跳到蒐證。

使用雲端 CPU Qwen3-1.7B Q4_K_M、無長思考、單字母約束、各次新上下文。首輪 54 次有 34 次選 D，因而追加 54 次，讓每題正解在每組四個位置各一次。全部 108 次仍有 61 次選 D。兩種子與排列交錯，不能分離兩者。僅 9 個題目，不能把 108 次當成 108 個獨立任務。題目、提示與答案由同一研究流程擬定，沒有獨立專家標註，也沒有自由提問、返工或最終成果品質的證據。此處僅能提出待驗證的方向。

## 建議的下一步

- 維持精簡的領域與動作目錄。查無適合入口時，以通用詞找候選。對新來源先核對身分、適用範圍與使用條件，取樣時的版本和路徑只作為可追溯憑據。參考 [Agent Skills 規格](https://agentskills.io/specification) 和 [GitHub 目錄樹文件](https://docs.github.com/en/rest/git/trees)。未核實就列線索，不能透過搜尋自動取得執行權限。
- 把問題片段寫成附條件的建議。先查現有資料，再問「兩種答案是否改變下一步、誰能回答、何時跳過」。若沒有新增決策價值就不打擾使用者。驗收與方法也要保留適用前提，外部技巧不能自行升格為使用者要求。
- 下一次比較 B、C 與「B 加上符合情境的 C」。換用未公開的新委託，讓模型自由提出一問或直接工作，由獨立評審看是否解決真正分歧、避免重問並降低返工。這輪還不足以推薦擴大自動外查或合併。
