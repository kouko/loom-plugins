# 兩種研究筆記先寫結論，並列出資料來源
originator: kouko
kind: engineering
needs-design: no — 只改 agent 寫研究筆記時用的範本與說明；筆記的段落順序和來源寫法已完整寫在 Proposed outcome，沒有新的指令或畫面
evidence: [loom-design/skills/design-research/templates/research.md, loom-design/skills/design-research/SKILL.md, loom-code/skills/engineering-research/templates/research.md, loom-code/skills/engineering-research/SKILL.md]
status: confirmed 2027-01-01
intent_confirmed_sha: cbfee00652f5d75dc97b2a420f822279e8a6ea4b
publication: automatic, then merge — authorized 2027-01-01 by kouko

## Problem
使用者讀 `design-research` 的研究筆記時，找不到資料來源。`engineering-research` 的筆記有相同問題。兩份現行範本都有 `Evidence` 段落，也要求附網址或檔案連結，但段落名稱不叫來源，沒有規定用清單逐條列出，也沒有要求 `Findings` 的說法標出對應的來源。repo 內 51 份同格式的研究筆記（`design-research` 和 `engineering-research` 共用格式，無法從檔案分辨是哪一個寫的）中，5 份沒有名稱含證據或來源的段落，沒有一份在內文使用 `[1]` 這種來源編號。讀者要自己比對哪個說法來自哪個來源。

兩份範本也都沒有結論段落，讀者要讀完研究方法和發現，才知道結果。

`engineering-research` 規定查外部資料時預設用英文和日文分開查，`design-research` 沒有語言規則，由 agent 自己決定，所以設計研究可能只查到一種語言的資料。

## Proposed outcome
`design-research` 和 `engineering-research` 的新筆記使用同一個格式，參照 `obsidian-research` 的筆記格式：先寫結論，內文的說法標來源編號，最後一段是編號的來源清單。

段落順序：Conclusion → Question and scope → Method and rationale → Findings → Decision impact → Limitations and open questions → Sources。`engineering-research` 保留它現有的選用段落 Structural relationships，放在 Findings 之後。

`Evidence` 段落移除，它原本要求的內容併入 `Sources`，不重複寫兩次。`engineering-research` 現有較細的要求全部保留：原始碼附路徑和位置、外部程式碼固定 commit、只讀 README 不足以證明實作、保留實際指令與結果、區分實測／讀原始碼／文件／他人回報／推論。每一條來源寫：標題、發布者、網址或檔案連結、版本或日期（查不到就寫未知）、讀取日期，以及實際讀了什麼和適用限制。

來源同時考慮外部資料和 repo 內的資料。agent 先查 repo 內和問題有關的過去筆記、原始碼與既有實作，再查外部資料。查過但沒有相關內容，或判斷不需要查，就在該組寫明原因，不為了湊數加入無關的來源。來源清單分三組，編號從頭到尾連續，不重複：

| 組別 | 包含什麼 | 每條另外要寫的資料 |
|---|---|---|
| 外部資料 | 網頁、官方文件、論文、其他專案的公開實作 | 網址；其他專案的程式碼依下表寫 git 版本 |
| repo 內的資料 | 過去的研究筆記、需求和規格、原始碼、既有實作、這次實際執行的檢查 | 相對連結；原始碼寫到行號或函式名稱，並依下表寫 git 版本；過去的筆記寫它的日期；執行的檢查寫指令、條件和實際結果 |
| 使用者的說明 | 使用者在對話中的回答 | 日期；沒有時省略這一組 |

原始碼來源必須寫 git 版本，讀者才能找到當時讀的內容：

| 讀到的原始碼 | 必須寫什麼 |
|---|---|
| repo 內已提交的檔案 | 讀取時的 commit、路徑、行號或函式名稱；結論和某個發布版本有關時，另外寫 tag 或版本號 |
| repo 內有尚未提交修改的檔案 | 當時的 commit，標明「含未提交的修改」，並附上結論依據的那幾行內容，因為之後無法從 git 找回 |
| 其他專案的 git repo | repo 名稱、commit 和固定在該 commit 的連結；不用會變動的 main 連結代替 |
| 已安裝的套件，或不是從 git 取得的程式碼 | 套件名稱和版本號；查不到 commit 就寫「commit 未知」 |

| 情況 | 筆記怎麼寫 |
|---|---|
| 過去的筆記引用了外部來源，而這次的結論依賴它 | 重新打開原始來源，兩者都列；打不開就寫明只依據過去的筆記 |
| repo 內的資料和外部資料說法不同 | 兩邊都寫出來，並說明各自的條件，不只留一邊 |
| 設計研究遇到「程式實際上能不能做到」的問題 | 維持現行分工，交給 `engineering-research` |
| 說法是 agent 的推論 | 標明是推論，並標出推論依據的來源編號 |
| 只找到搜尋結果，或網頁打不開 | 不列入來源，在限制段落說明 |
| 完全沒有可用的來源 | 來源段落寫「沒有」和原因，結論寫明問題尚未解決 |
| 更新舊格式的筆記 | 只有那一份改用新格式，原有的內容和來源保留 |

`design-research` 查外部資料時的語言規則和 `engineering-research` 現有規則相同，但預設多一種法文：

| 情況 | 用什麼語言查 |
|---|---|
| 需要查外部資料 | 英文、日文、法文分開查，用各語言自然的說法，不直接翻譯英文關鍵字 |
| 主題、地區或產品的主要資料用其他語言，或查完仍有重要缺口 | 另外加該語言 |
| repo 內的資料、已知的官方文件或現有證據已足夠 | 不為了湊語言再查 |
| 某個預設語言查了沒有可用資料 | 在限制段落寫明 |
| 同一份資料的翻譯或轉載 | 不算另一個獨立來源 |

`engineering-research` 的預設語言維持英文和日文。兩個 skill 的每筆外部資料都標明語言。

預計檔案：

| 檔案 | 動作 | 用途 |
|---|---|---|
| `loom-design/skills/design-research/templates/research.md` | 修改 | 新的段落順序與來源寫法 |
| `loom-design/skills/design-research/SKILL.md` | 修改 | 說明配合新格式；回覆前核對編號與來源清單；先查 repo 內的資料，再查外部資料；查外部資料的語言規則 |
| `loom-code/skills/engineering-research/templates/research.md` | 修改 | 相同的段落順序與來源寫法，保留較細的要求 |
| `loom-code/skills/engineering-research/SKILL.md`、`references/evaluation-selection.md` | 修改 | 說明配合新格式；移除對舊 `Evidence` 段落的引用 |
| 兩個 plugin 現有的研究 skill 測試檔 | 修改 | 檢查範本的段落與來源欄位，以及兩份範本的來源分組一致 |
| loom-design 和 loom-code 的版本檔、CHANGELOG、README 版號 | 修改 | 發布 |
| 本變更的需求、計畫、審查紀錄 | 新增 | 紀錄 |

## Acceptance
1. 兩份範本的第一個段落是結論，最後一個段落是來源清單，而且沒有 `Evidence` 段落；來源清單分成外部資料、repo 內的資料、使用者的說明三組，並寫明每一條要有的資料。兩份範本的來源分組和欄位一致。
2. 新的 agent 照修改後的說明完成六份研究，兩個 skill 各三份：一份同時需要外部資料和 repo 內的資料（包含過去的筆記和原始碼），一份只依據 repo 內的資料和使用者的回答，一份找不到足夠證據。六份都先寫結論，最後列出分組的來源清單；外部或 repo 內的資料有一組沒有來源時，寫明原因。
3. 程式檢查這六份筆記的每一個來源編號：內文的每個編號都能在清單找到，清單的每一條都在內文被引用。
4. 每份筆記抽查三個有引用的說法（不足三個就全部檢查），打開來源後，內容確實支持該說法。
5. 兩個 skill 各更新一份舊格式的筆記後，該筆記改用新格式，原有的來源都還在；其他舊筆記沒有改變。
6. 程式檢查六份筆記的每一條 git 原始碼來源：都寫了 commit，commit 確實存在，而且該版本裡有寫出的路徑。六份之中至少一份讀到含未提交修改的檔案，該筆記標明這件事並附上依據的內容。
7. `engineering-research` 修改前已有的每一項來源要求，修改後都還在；逐項全部檢查。
8. 新的 agent 照 `design-research` 做需要外部資料的研究時，查詢紀錄裡有英文、日文和法文各自的查詢；只需要 repo 內資料的研究沒有為了湊語言而上網查。
9. 程式檢查六份筆記的每一筆外部資料都標明語言。

## Constraints
- 依 PRINCIPLES.md 第 4 條，不增加機制總數。
- 筆記開頭的屬性欄位不變。

## Out of scope
- 兩個 skill 的分工、何時啟動，以及語言規則以外的研究方法。
- `engineering-research` 的預設查詢語言。
- 回頭改寫既有的研究筆記。
- obsidian 格式的其他部分：目錄、信心度標示、來源數量欄位、vault 內部連結、每個角度派一個 agent。
- 筆記的語言；維持現行做法。

## Open questions
- none
