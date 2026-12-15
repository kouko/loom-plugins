# 五個集合能否共用 24 個領域？

2026-12-15 · [分類基線](2026-12-15-skill-catalog-taxonomy.md) · [上一輪 14 題對照](2026-12-15-skill-catalog-comparison.md)

**保留領域和子領域兩級供瀏覽。先記錄工作目標、交付物與載入條件，允許業務領域待定。** 本輪證據支持修正標籤，無法證明 24 類已經完整。五個集合共 5,420 個入口，40 筆等額抽樣中，兩位 agent 對 32 筆主領域判讀一致，其中 7 筆雙方都留空。這是判讀一致率，沒有量測完成任務的成功率。

## 一、抽樣框與維護證據

每列連到固定版本。前三個 repo 取 skills/ 下所有 SKILL.md，略過 template、plugins 和 .github。Composio 取全樹的 SKILL.md，AAS 取 skills_index.json 每筆 path。用路徑代表入口，可能包含維護工具；AAS 與前四者有 28 個父目錄同名，尚未逐一確認來源，總數含重複收錄。星數與 PR 另於研究日取樣。

| 集合 | 入口 | GitHub 星數 | 合併筆數／不同帳號 | 可複查的活動 |
| --- | ---: | ---: | ---: | --- |
| [anthropics/skills](https://github.com/anthropics/skills/tree/c82f95bc9d46711013adb11f692bcd915f559ce0) | 19 | 208,172 | 16／7 | [Claude API 文件更新 #2335](https://github.com/anthropics/skills/pull/2335) |
| [google/skills](https://github.com/google/skills/tree/1bf529fd23fc06d88de3e12fba66a9dc5afea3b8) | 237 | 26,089 | 7／3 | [SRE 子模組 #271](https://github.com/google/skills/pull/271) |
| [github/awesome-copilot](https://github.com/github/awesome-copilot/tree/ecb02268b515947916b88e818aa253de7cab48e0) | 490 | 42,134 | 47／26 | [新增資料模型工具 #7127](https://github.com/github/awesome-copilot/pull/7127) |
| [ComposioHQ/awesome-claude-skills](https://github.com/ComposioHQ/awesome-claude-skills/tree/be2a406907dbc61b73e6827ded415c96139d13a2) | 864 | 81,660 | 0／0 | [提案已關閉，未合併 #2335](https://github.com/ComposioHQ/awesome-claude-skills/pull/2335) |
| [sickn33/agentic-awesome-skills](https://github.com/sickn33/agentic-awesome-skills/tree/e25a9922c0830bde9287ce2da3f19562012918ba) | 3810 | 51,524 | 16／1 | [驗證流程效能 #3166](https://github.com/sickn33/agentic-awesome-skills/pull/3166) |

各 repo 取 GitHub pulls API 的 state=closed、per_page=100 第一頁（按建立時間倒序），只計 merged_at 有值且 user.type 為 User 的 PR，作者按 login 去重。此口徑包括內部維護者，與前期排除部分作者身分的數字不可直接比較。各頁涵蓋期間不同，零筆無法推論專案停更。CLI 安裝量本輪未採集。

建議目錄把「人氣」「可追查的維護」「使用者回報獲修」「獨立產物驗收」分欄。例：AAS 和 Anthropic 同為 16 筆合併，作者集中程度不同。GitHub 的作者較分散，仍須確認問題與修正相關，才標記為社群回饋獲處理。這五筆示例都不足以授予整包品質認證。

## 二、24 領域的名稱線索

按父目錄名轉小寫、底線改連字號，詞組前後須是字串邊界或連字號。只要匹配任一詞即計一筆，同一入口可跨列。這是檢查詞表缺口的探針。各欄依上表順序，最後一欄是 AAS。

| 領域 | 探針詞 | Anthropic | Google | GitHub | Composio | AAS |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 01 軟體工程 | code-review、commit、refactor、unit-test | 0 | 1 | 10 | 0 | 22 |
| 02 Web | frontend、react、nextjs、web-development | 1 | 1 | 4 | 0 | 44 |
| 03 應用程式 | android、ios、macos、swiftui | 0 | 2 | 1 | 0 | 28 |
| 04 雲端 | azure、gke、kubernetes、cloud-run | 0 | 50 | 15 | 0 | 142 |
| 05 安全與隱私 | security、privacy、iam、rbac | 0 | 9 | 5 | 0 | 55 |
| 06 硬體 | arduino、firmware、embedded、pcb | 0 | 0 | 1 | 0 | 5 |
| 07 遊戲 | game、unity、godot、unreal | 0 | 0 | 1 | 0 | 52 |
| 08 資料工程 | dbt、sql、postgres、airflow | 0 | 7 | 12 | 0 | 19 |
| 09 分析 | analytics、dashboard、statistics、gis | 0 | 3 | 1 | 2 | 16 |
| 10 AI模型 | llm、ml、fine-tuning、pytorch | 0 | 2 | 0 | 1 | 27 |
| 11 Agent與自動化 | mcp、agent、workflow、automation | 1 | 23 | 38 | 833 | 205 |
| 12 UI與UX | ux、ui、accessibility、design-system | 0 | 0 | 3 | 0 | 82 |
| 13 視覺 | svg、logo、brand、icon | 1 | 0 | 0 | 2 | 20 |
| 14 影音 | blender、animation、video、audio | 0 | 0 | 1 | 1 | 158 |
| 15 文件 | pptx、docx、pdf、writing | 3 | 0 | 2 | 6 | 20 |
| 16 知識管理 | obsidian、wiki、knowledge-base、note-taking | 0 | 0 | 0 | 0 | 16 |
| 17 研究 | literature、research、scientific、physics | 0 | 0 | 0 | 2 | 32 |
| 18 教育 | tutor、education、learning-plan、teaching | 0 | 0 | 0 | 0 | 0 |
| 19 產品專案 | roadmap、prd、product-management、project-management | 0 | 0 | 2 | 0 | 1 |
| 20 行銷銷售 | marketing、seo、sales、cro | 0 | 0 | 0 | 2 | 122 |
| 21 財務 | finance、financial、investment、accounting | 0 | 0 | 0 | 2 | 12 |
| 22 營運 | hr、recruitment、supply-chain、erp | 0 | 0 | 1 | 1 | 10 |
| 23 專業服務 | legal、compliance、medical、sustainability | 0 | 1 | 1 | 0 | 23 |
| 24 生活與生產力 | calendar、travel、personal、todo | 0 | 0 | 0 | 0 | 9 |

至少命中一列的入口依序為 6、96、91、840、1,060，共 2,093/5,420（38.6%）。23 類有名稱線索；其中知識管理與生活只見於 AAS。教育雖為零，抽樣中的 academy-guide 仍可引導學習。不要憑零值刪除領域。

- **拆開工具與用途。** Composio 864 筆中有 832 筆以 -automation 結尾。Rube MCP 描述連接方式；SurveyMonkey 可以收集回覆、分析調查，業務用途要看任務。
- **保留跨域入口。** RAG 管理與評測可同時由模型、Agent 進入。介面截圖可由 Web、UI 驗收進入。主類依主要交付，容許關聯類。
- **補上排除規則。** agent-supply-chain 命中供應鏈，需先排除軟體相依語境。chord-market-calendar 命中行事曆也不能推定為個人排程。

## 三、名稱和描述是否足以初分

每個集合把上面定義的完整相對路徑（含 /SKILL.md）以 UTF-8 算 SHA-256，按十六進位結果升序取前八筆。AAS 對每筆 path 加 /SKILL.md。抽樣未按星數挑選，也沒有排除上輪曾見的入口。

主評 agent 依 name 與 description 做一次主類預測，看到來源順序與部分路徑，描述初讀截取 76 字元，部分另讀較長片段。另一位 agent 只讀去除 frontmatter 後的前 1,600 字元，依同一套編號判斷。0 為業務用途證據不足。評閱者未見預測欄，正文可能包含作者或產品名。這是人工提示的模型判讀實驗，未訓練或部署分類器。

| 樣本 | 原始文件 | 摘要預測 | 正文盲評 |
| ---: | --- | ---: | ---: |
| 1 | [docx](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/docx/SKILL.md) | 15 | 15 |
| 2 | [frontend-design](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/frontend-design/SKILL.md) | 12 | 12 |
| 3 | [brand-guidelines](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/brand-guidelines/SKILL.md) | 13 | 13 |
| 4 | [academy-guide](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/academy-guide/SKILL.md) | 18 | 18 |
| 5 | [claude-api](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/claude-api/SKILL.md) | 10 | 10 |
| 6 | [pptx](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/pptx/SKILL.md) | 15 | 15 |
| 7 | [theme-factory](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/theme-factory/SKILL.md) | 13 | 13 |
| 8 | [slack-gif-creator](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/slack-gif-creator/SKILL.md) | 14 | 14 |
| 9 | [managed-airflow-dag-authoring](https://github.com/google/skills/blob/1bf529fd23fc06d88de3e12fba66a9dc5afea3b8/skills/cloud/managed-airflow-dag-authoring/SKILL.md) | 8 | 8 |
| 10 | [gke-workload-scaling-troubleshooting](https://github.com/google/skills/blob/1bf529fd23fc06d88de3e12fba66a9dc5afea3b8/skills/cloud/gke-workload-scaling-troubleshooting/SKILL.md) | 4 | 4 |
| 11 | [cloud-run-alert-configuration](https://github.com/google/skills/blob/1bf529fd23fc06d88de3e12fba66a9dc5afea3b8/skills/cloud/cloud-run-alert-configuration/SKILL.md) | 4 | 4 |
| 12 | [gke-ai-troubleshooting-tpu-reservation-stockout](https://github.com/google/skills/blob/1bf529fd23fc06d88de3e12fba66a9dc5afea3b8/skills/cloud/gke-ai-troubleshooting-tpu-reservation-stockout/SKILL.md) | 4 | 4 |
| 13 | [agent-platform-eval-flywheel](https://github.com/google/skills/blob/1bf529fd23fc06d88de3e12fba66a9dc5afea3b8/skills/cloud/agent-platform-eval-flywheel/SKILL.md) | 11 | 10 |
| 14 | [agent-platform-tuning](https://github.com/google/skills/blob/1bf529fd23fc06d88de3e12fba66a9dc5afea3b8/skills/cloud/agent-platform-tuning/SKILL.md) | 10 | 10 |
| 15 | [ios-app-growth-developer](https://github.com/google/skills/blob/1bf529fd23fc06d88de3e12fba66a9dc5afea3b8/skills/ads/ios-app-growth-developer/SKILL.md) | 3 | 3 |
| 16 | [agent-platform-rag-engine-management](https://github.com/google/skills/blob/1bf529fd23fc06d88de3e12fba66a9dc5afea3b8/skills/cloud/agent-platform-rag-engine-management/SKILL.md) | 11 | 10 |
| 17 | [roundup](https://github.com/github/awesome-copilot/blob/ecb02268b515947916b88e818aa253de7cab48e0/skills/roundup/SKILL.md) | 24 | 19 |
| 18 | [issue-fields-migration](https://github.com/github/awesome-copilot/blob/ecb02268b515947916b88e818aa253de7cab48e0/skills/issue-fields-migration/SKILL.md) | 19 | 19 |
| 19 | [conventional-commit](https://github.com/github/awesome-copilot/blob/ecb02268b515947916b88e818aa253de7cab48e0/skills/conventional-commit/SKILL.md) | 1 | 1 |
| 20 | [azure-role-selector](https://github.com/github/awesome-copilot/blob/ecb02268b515947916b88e818aa253de7cab48e0/skills/azure-role-selector/SKILL.md) | 5 | 5 |
| 21 | [flowstudio-power-automate-debug](https://github.com/github/awesome-copilot/blob/ecb02268b515947916b88e818aa253de7cab48e0/skills/flowstudio-power-automate-debug/SKILL.md) | 11 | 11 |
| 22 | [flowstudio-power-apps-canvas-ship](https://github.com/github/awesome-copilot/blob/ecb02268b515947916b88e818aa253de7cab48e0/skills/flowstudio-power-apps-canvas-ship/SKILL.md) | 3 | 3 |
| 23 | [ui-screenshots](https://github.com/github/awesome-copilot/blob/ecb02268b515947916b88e818aa253de7cab48e0/skills/ui-screenshots/SKILL.md) | 2 | 12 |
| 24 | [azure-container-registry-cli](https://github.com/github/awesome-copilot/blob/ecb02268b515947916b88e818aa253de7cab48e0/skills/azure-container-registry-cli/SKILL.md) | 4 | 4 |
| 25 | [coinmarketcal-automation](https://github.com/ComposioHQ/awesome-claude-skills/blob/be2a406907dbc61b73e6827ded415c96139d13a2/composio-skills/coinmarketcal-automation/SKILL.md) | 0 | 0 |
| 26 | [zoho-automation](https://github.com/ComposioHQ/awesome-claude-skills/blob/be2a406907dbc61b73e6827ded415c96139d13a2/composio-skills/zoho-automation/SKILL.md) | 0 | 0 |
| 27 | [platerecognizer-automation](https://github.com/ComposioHQ/awesome-claude-skills/blob/be2a406907dbc61b73e6827ded415c96139d13a2/composio-skills/platerecognizer-automation/SKILL.md) | 0 | 0 |
| 28 | [leiga-automation](https://github.com/ComposioHQ/awesome-claude-skills/blob/be2a406907dbc61b73e6827ded415c96139d13a2/composio-skills/leiga-automation/SKILL.md) | 0 | 0 |
| 29 | [flexisign-automation](https://github.com/ComposioHQ/awesome-claude-skills/blob/be2a406907dbc61b73e6827ded415c96139d13a2/composio-skills/flexisign-automation/SKILL.md) | 0 | 0 |
| 30 | [survey_monkey-automation](https://github.com/ComposioHQ/awesome-claude-skills/blob/be2a406907dbc61b73e6827ded415c96139d13a2/composio-skills/survey_monkey-automation/SKILL.md) | 17 | 0 |
| 31 | [yousearch-automation](https://github.com/ComposioHQ/awesome-claude-skills/blob/be2a406907dbc61b73e6827ded415c96139d13a2/composio-skills/yousearch-automation/SKILL.md) | 0 | 0 |
| 32 | [esputnik-automation](https://github.com/ComposioHQ/awesome-claude-skills/blob/be2a406907dbc61b73e6827ded415c96139d13a2/composio-skills/esputnik-automation/SKILL.md) | 0 | 0 |
| 33 | [developer-sandbox](https://github.com/sickn33/agentic-awesome-skills/blob/e25a9922c0830bde9287ce2da3f19562012918ba/skills/developer-sandbox/SKILL.md) | 20 | 20 |
| 34 | [geopackage-geometry-envelope-audit](https://github.com/sickn33/agentic-awesome-skills/blob/e25a9922c0830bde9287ce2da3f19562012918ba/skills/geopackage-geometry-envelope-audit/SKILL.md) | 9 | 8 |
| 35 | [gsap-web](https://github.com/sickn33/agentic-awesome-skills/blob/e25a9922c0830bde9287ce2da3f19562012918ba/skills/gsap-web/SKILL.md) | 14 | 2 |
| 36 | [code-review-and-quality](https://github.com/sickn33/agentic-awesome-skills/blob/e25a9922c0830bde9287ce2da3f19562012918ba/skills/code-review-and-quality/SKILL.md) | 1 | 1 |
| 37 | [ai-agent-security](https://github.com/sickn33/agentic-awesome-skills/blob/e25a9922c0830bde9287ce2da3f19562012918ba/skills/ai-agent-security/SKILL.md) | 5 | 5 |
| 38 | [constraint-driven-development](https://github.com/sickn33/agentic-awesome-skills/blob/e25a9922c0830bde9287ce2da3f19562012918ba/skills/constraint-driven-development/SKILL.md) | 1 | 1 |
| 39 | [optim-agent](https://github.com/sickn33/agentic-awesome-skills/blob/e25a9922c0830bde9287ce2da3f19562012918ba/skills/optim-agent/SKILL.md) | 11 | 9 |
| 40 | [traderspy-position-check](https://github.com/sickn33/agentic-awesome-skills/blob/e25a9922c0830bde9287ce2da3f19562012918ba/skills/traderspy-position-check/SKILL.md) | 21 | 21 |

依集合順序分別一致 8、6、6、7、5 筆。正文有明確歸類的 32 筆中，摘要判讀符合 25 筆（78.1%）。分歧在 13、16（模型或 Agent）、17（個人摘要或專案報告）、23（Web 或 UI）、30（調查研究或僅知道連接方式）、34（資料驗證或分析）、35（Web 或動畫）、39（Agent 或量測分析）。第 30 筆顯示正文片段也可能比描述缺乏業務資訊。兩位判讀者都可能出錯。

### 同批資料的自動分類基準

沿用第二節詞表，這次輸入改為原始 frontmatter 的 name，另跑一次 name 加完整 description。將英文轉小寫，連續非英數字取代為單一連字號，再套用相同邊界。保留所有命中類。以正文盲評為比較基準，觀察涵蓋與誤派的取捨。

| 輸入 | 無命中 | 單類 | 多類 | 含正文主類（32 筆） | 唯一且相符 | 正文待定卻被分派（8 筆） |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 名稱 | 13 | 26 | 1 | 13 | 12 | 8 |
| 名稱與描述 | 6 | 22 | 12 | 18 | 9 | 8 |

描述能補五筆主類，卻讓多類命中增加十一筆。只要單一命中就自動寫入目錄，在這次的名稱加描述組只會有 9/22 與正文主類相符。建議詞表只產生待核對的候選，先標出連接器、交付物和階段，再判讀能力。抽樣每家八筆，結果不能依入口總數外推，也不能直接用多標籤召回率跟單類判讀一致率排名。

## 四、按需讀取與實際使用的界線

| 樣本 | 可先讀取 | 完成任務另需 |
| --- | --- | --- |
| 04 Academy | 指南與課程連結 | 若要確認課程仍存在，須能查閱目標網站 |
| 33 developer-sandbox | SKILL.md | 同一版本的 references/detailed-guide.md，否則缺完整步驟 |
| 01 DOCX | 文件結構和修改方法 | 新建路線用 docx-js；編輯既有檔另走解封與 XML 修改，需可寫的工作副本 |
| 21、22 FlowStudio | 流程與適用條件 | FlowStudio MCP 訂閱和服務連線；發布應用有寫入副作用 |
| 30 SurveyMonkey | 工具探索配方 | Rube MCP 與服務授權，還須核對操作對象與權限 |

[Vercel CLI v1.11.0 文件](https://github.com/vercel-labs/skills/blob/v1.11.0/docs/commands.md#skills-use)及[原始碼](https://github.com/vercel-labs/skills/blob/v1.11.0/src/commands/use.ts)顯示 skills use 可把選定資料夾寫到暫存位置並輸出 prompt；附加 --agent 會啟動 agent。需另外確認相對路徑是否齊全、外部程式與帳號是否可用、暫存檔的清理責任。[uvx](https://docs.astral.sh/uv/guides/tools/) 可供 Python CLI 使用隔離的套件環境，檔案和服務操作仍受宿主權限控制。這一輪只查看公開資料，未安裝或執行外部 Skill。

## 決策與剩餘缺口

先讓集合頁提供領域、用途、版本與可查驗的社群證據。單一 Skill 另記輸入、交付條件、相依資源及未確認事項。查詢先找專業目的，再篩選是否具有必要的執行環境。尤其是服務自動化，應容許「已知服務，業務待定」。

下一個有辨識力的樣本應取自教育、知識管理與日常生活的專域集合，加入不同語言描述，先固定詞表，再讓評閱者核對全文及配套資源。若新增層級能在相同標籤下減少誤選，才有理由把它固定成第三層。這次沒有測量使用者查找時間或安裝成本。
