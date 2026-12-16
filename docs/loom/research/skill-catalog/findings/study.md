# 先找到 Skill，再按問題、驗收、方法拆解

2026-12-15 · 研究分支 · [可複查的 40 筆片段摘要](sample.csv)

**建議保留領域與具體工作作為查找入口，將三要素放在選讀階段。** 三者描述此時想借哪一部分。一個片段可以有兩個用途，也可以沒有適合本次工作的用途。這是 Loom 的研究提案，尚未寫進 PR #222。

## 實際比較

在讀取本輪資料前指定 [固定版本目錄](https://github.com/kouko/loom-plugins/blob/8863b498/loom-workflow/skills/skill-on-demand/references/catalog.md) 第 01、07、09、12 至 20 領域，取每列一個入口。涵蓋創作、分析、教學、研究及結構化文件，部分入口上輪已見。僅查該版本 SKILL.md，12/12 可讀。以段落為單位人工判讀，句型不決定分類。每個入口每種用途最多記一筆例證。單人編碼，未檢查所有子文件或實際執行品質。

| 用途 | 納入條件 | 不計入 | 有例證的入口 |
| --- | --- | --- | ---: |
| 問題 Q | 釐清會影響目標、範圍、證據或方向的未知 | 單純詢問輸出檔名、請求許可 | 10/12 |
| 驗收 A | 可觀察的成品、證據或過程要求 | 只有章節名稱或好看、專業等形容詞 | 12/12 |
| 方法 M | 可轉述的具體操作或技法 | 只叫人執行黑箱工具 | 12/12 |

10/12 同時有三種用途。只用「有驗收」或「有方法」在這批候選中都排除零項。「有問題」排除兩項。若不接受從 pptx 使用情境推導的問題，三者皆有降至 9/12。這是特定樣本中二元標籤的區分能力，不代表整個生態，更不代表這些建議同樣有用。例如簡報流程檢查的是每頁提示檔是否存在，對要求可編輯圖表的使用者沒有驗收價值。

## 目錄需要讀到什麼程度？

1. 專案索引記原始 repo、來源版本、領域、工作敘述和可用入口。Plugin 可選，名稱與宣告從清單取得，未讀正文就標「僅索引」。沒有獨立說明時，可先由路徑定位候選，不假設一定適用。
2. 找到候選後核對實際入口、工具、授權與限制，只讀必要的靜態文件。原文只有 frontmatter 提供描述時，可能要取得檔案才能解析，不能把省下全文判讀等同零下載。可借鏡 [Agent Skills 的漸進揭露](https://agentskills.io/specification#progressive-disclosure)，外部專案索引屬於 Loom 自行延伸。
3. 依眼前目的摘出必要片段。用過才考慮快取摘要、來源路徑、commit、適用情境及失敗例。未整理不等於沒有，版本改變不沿用舊的驗證結論。沒有理由先讀完全部入口。

實例。Anthropic [marketplace](https://github.com/anthropics/knowledge-work-plugins/blob/f25a35d97b8f776bae5361a19172c4d23b7694d6/.claude-plugin/marketplace.json#L52-L54) 指到 [data Plugin 1.1.0](https://github.com/anthropics/knowledge-work-plugins/blob/f25a35d97b8f776bae5361a19172c4d23b7694d6/data/.claude-plugin/plugin.json)。該版完整 Git tree 有 256 個以 /SKILL.md 結尾的路徑，並不表示全部對外發布。[data/skills](https://github.com/anthropics/knowledge-work-plugins/tree/f25a35d97b8f776bae5361a19172c4d23b7694d6/data/skills) 下有 10 個。主樣本讀 analyze，另抽查 validate-data 與 write-query，後兩者不納入 12 個入口統計。三個正文合計 24,101 bytes，十個正文合計 106,618 bytes，未算索引及網路成本。僅說明可選讀，沒有測量檢索召回率。

## 真正需要拆解的單位

先問「哪個決定缺知識」，再取最小可獨立使用的段落。保留前提、出處、反例和限制，不能拆掉必要上下文。以下是研究者轉述和應用，不是原文指令。

| 待解決的事 | 可借片段 | 如何用，何時略過 |
| --- | --- | --- |
| 店長訪談不知道要服務哪項決定 | [Q 研究決策與假設](https://github.com/phuryn/pm-skills/blob/9af7bfd0bc47fdad43c2eaa7a43cd13918e7aaef/pm-product-discovery/skills/interview-script/SKILL.md#L21-L25) | 先查委託書。是否做產品和如何定價會改變提問，若仍未定才問委託者。目的已知即可跳過。 |
| 受訪者口頭稱讚，想判定需求 | [A 回查行為證據](https://github.com/phuryn/pm-skills/blob/9af7bfd0bc47fdad43c2eaa7a43cd13918e7aaef/pm-product-discovery/skills/interview-script/SKILL.md#L69-L75) | 排除把稱讚直接當購買證據的結論。缺證據就縮小主張，不推斷完全沒需求。 |
| 受訪者只說很麻煩 | [M 還原最近一次事件](https://github.com/phuryn/pm-skills/blob/9af7bfd0bc47fdad43c2eaa7a43cd13918e7aaef/pm-product-discovery/skills/interview-script/SKILL.md#L43-L50) | 問通知、處理與敲定各花多久。沒有此經驗就停止追問，別要求虛構。這段也能當 Q。 |
| 畫師照搬參考圖 | [M＋A 逐一分出取用與避用](https://github.com/Donchitos/Claude-Code-Game-Studios/blob/abc0de79d6ceb0b5d7aa693945849b3937afbe6a/.claude/skills/art-bible/SKILL.md#L302-L304) | 創作時取雨線技法、另構街景。審稿時檢查是否只換顏色。不能用這條規定玩家應該喜歡哪種風格。 |

### 開放型任務的選用規則

- 問題可先於查找存在，也可在查閱候選後才浮現。找不到具體缺口時，按使用者正在做的工作，例如「規劃訪談」，先看該階段常忽略的問題。兩種答案不會改變下一步就不打擾使用者。問句的價值取決於回答所增加的資訊，可參考 [Rao 與 Daumé 的澄清問題研究](https://aclanthology.org/P18-1255/)。該研究沒有驗證此處分類。
- 創作先保留相異方向，再用受眾回饋檢查效果。審稿問題不能自動變成風格限制。[Design Council 的 Double Diamond](https://www.designcouncil.org.uk/resources/the-double-diamond/) 與 [IDEO 的原型回饋方法](https://www.designkit.org/methods/get-feedback.html) 提供參照。
- 質化研究的取樣或訪談若無法輕易重做，提早一起看問題、判準和方法。[COREQ](https://equator-network.org/reporting-guidelines/coreq/) 針對訪談與焦點團體的報告透明度，不能只因填齊條目就判定分析成立。按[研究取向](https://www.thematicanalysis.net/resources-for-ta/)核對適用性。
- 先有專業判準並不能保證完備。原要求與外部建議分列，檢查反例並保留未涵蓋項目。若判準缺少獨立依據，模型可以提出問題，不能自行升格為必須遵守的規則。

## 目前搜尋能力與限制

[PR 版本的讀取器](https://github.com/kouko/loom-plugins/blob/8863b498/loom-workflow/skills/skill-on-demand/scripts/read_source.py#L158-L193) 有 9 個搜尋詞、33 個固定文件入口。已知上游優先，需要時才查 skills.sh。以公共詞 slide-deck [實查](https://skills.sh/api/search?q=slide-deck&limit=5) 的五筆中，JimLiu 的 baoyu-slide-deck 和 Anthropic 的 pptx 有對應固定入口。另三筆為 slidevjs/slidev 的 slidev、antfu/skills 的 slidev 及 tw93/kami 的 kami。直接指定 slidev 讀取遭拒，結束碼 2。目錄搜尋結果會變，名稱相同不能推論同一來源。搜尋本身不會擴大讀取權限。

這表示目前有動態發現，仍無法即時讀取任意新候選。尤其 interview-script 雖有固定入口，現行搜尋詞未涵蓋訪談。研究時額外查閱的公開文件也不會自動成為產品可讀來源。下一個獨立設計問題是如何核准新來源與版本，不必以全面預讀作為前提。

## 研究邊界

本輪檢驗標籤區分度、選讀可行性與讀取邊界。沒有實測提問造成的返工差異。下一步可固定方法和判準，只改是否提供外部問題片段，使用表面相同但目標相反的兩份委託，再加一份已寫明答案的反例，計算是否辨認方向以及不必要追問數。
