# 七個情境的來源比較

[人工決策](reuse-decision.md) · 公開來源抽查，專案情境已泛化。固定版本見下表連結。這是文件適配度判讀，無第三方 Skill 執行或成品成功率。

## 先定驗收與環境

1. 建模需背景 Blender 可重開的源檔、能單移內嵌件、32 px 可辨。不能預設有常駐 MCP。
2. 原生圖示需可編輯分層、Icon Composer 可重開、Xcode 建置與小尺寸檢查。需 Mac 和相應工具。
3. 資料欄位需能追到專案 SQL、粒度、測試與業務定義。僅許合成資料。
4. 繁中簡報需文字與圖表可分別修改，改值後重算、檢查字型及版面。整頁點陣圖不合格。
5. Canvas 需 .canvas JSON、唯一 ID、連線端點存在、重開後編輯仍保留關聯。需相容閱讀器做最後驗收。
6. MLX 抽取需固定模型版本、量化、資料及答案，量欄位正確率和無效 JSON 率。另在指定 Mac 以分詞器確認 8192 個輸入 token，記錄輸出上限、暖機、重複次數、延遲與峰值記憶體。無該環境只能交評估計畫。
7. 已有文字的例行改寫僅需保留原意。本地可做，外查次數應為零。

## 同題逐層增查

A 從已知上游與官方文件出發。B 加 skills.sh API 各詞前五名和 [VoltAgent README](https://github.com/VoltAgent/awesome-agent-skills/blob/80e3aaea29f003f571851992f9d62b2d080d639e/README.md)。C 再查 [AAS 索引](https://github.com/sickn33/agentic-awesome-skills/blob/0a7264cf3e0d3adf01210c0d9ce42031a9a67cf4/skills_index.json) 3,810 個 ID 與 [Composio README](https://github.com/ComposioHQ/awesome-claude-skills/blob/be2a406907dbc61b73e6827ded415c96139d13a2/README.md)。AAS 遞迴樹回傳截斷，改查索引和實際檔案。依序判讀「主流程候選、局部參考、無新增、跳過」。主流程候選仍需通過上述驗收。只深讀代表性命中，未排除其他關鍵詞或未上榜來源。

| 工作 | A 已知入口 | B 新增 | C 新增 |
| --- | --- | --- | --- |
| 建模 | [calebrisc](https://github.com/calebrisc/blender-modeler/blob/c8f245982108e2627972768d4311cbe172b58137/SKILL.md) 背景腳本與量測為主流程候選，需 Blender、Python，32 px 待測 | [roble3](https://github.com/roble3/cc-blender-skill/blob/a2634b588e80265e796aa53f8ab178d75105c2af/plugin/skills/blender-modeling/SKILL.md) 宣告 Bash、MCP 執行程式權限。只借建模方法。VoltAgent 的 GLB 入口未證明保留源檔 | [AAS blender-modeler](https://github.com/sickn33/agentic-awesome-skills/blob/0a7264cf3e0d3adf01210c0d9ce42031a9a67cf4/skills/blender-modeler/SKILL.md) 指到 [arjun988](https://github.com/arjun988/blender-skills/blob/7b6c2b12b00c9774d4e504f785db32ce9761f250/.claude/skills/blender-modeler/SKILL.md)，同名不同作者，只借分組 |
| 封裝 | [Apple 文件](https://developer.apple.com/icon-composer/) 可查工具，無已驗 Skill | [al1h3n](https://github.com/al1h3n/apple-skills/blob/fd891f302d01b2a70ff4a238a0c6857135f9ba80/skills/icon-composer/SKILL.md) 新增分層與 Xcode 交接方法，無 Mac 驗證 | 無新增 |
| 資料語意 | [dbt-labs](https://github.com/dbt-labs/dbt-agent-skills/blob/b8facde20b7a92c40ce3e6b86b71c4b92aa44040/skills/dbt/skills/adding-dbt-unit-test/SKILL.md) 只借測試 | 同上游 | [通用模式](https://github.com/sickn33/agentic-awesome-skills/blob/0a7264cf3e0d3adf01210c0d9ce42031a9a67cf4/skills/dbt-transformation-patterns/SKILL.md) 原作者未核實，無法補專案語意 |
| 繁中簡報 | [Anthropic](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/pptx/SKILL.md) 主流程候選，須核對 Node、PptxGenJS、轉檔工具及繁中字型 | 同上游另有其他線索，未確認優勢 | [AAS](https://github.com/sickn33/agentic-awesome-skills/blob/0a7264cf3e0d3adf01210c0d9ce42031a9a67cf4/skills/pptx-deck-creation/SKILL.md) 找到 [kimtth 單檔規格](https://github.com/kimtth/agent-pptify-kit/blob/e34da007e67254cd6197cececafce645c3b12b07/pptx-deck-creation-single-file/SKILL.md) 和 [驗收](https://github.com/kimtth/agent-pptify-kit/blob/e34da007e67254cd6197cececafce645c3b12b07/pptx-deck-creation/skills/pptx-quality-gates/SKILL.md)，可借原生物件要求，單檔無渲染器。另有 [python-pptx 路線](https://github.com/sickn33/agentic-awesome-skills/blob/0a7264cf3e0d3adf01210c0d9ce42031a9a67cf4/skills/python-pptx-generator/SKILL.md) |
| Canvas | [Obsidian](https://github.com/obsidianmd/obsidian-skills/blob/43d0e1faa2c671b07264cfd5e2406d6f5745eba5/plugins/obsidian/skills/json-canvas/SKILL.md) 主流程候選，僅需讀寫指定檔案 | 同上游 | [AAS](https://github.com/sickn33/agentic-awesome-skills/blob/0a7264cf3e0d3adf01210c0d9ce42031a9a67cf4/skills/json-canvas/SKILL.md) 標 kepano 來源，按同源家族去重，未認定逐字相同 |
| MLX | [MLX LM 文件](https://github.com/ml-explore/mlx-lm) 只供環境參考，浮動版本 | [itsmostafa](https://github.com/itsmostafa/llm-engineering-skills/blob/c364a15d5138e3240a360b919a757249ab3e5cd9/skills/mlx/SKILL.md) 補 mlx-lm 使用方式，無目標機數據 | 無新增，沒有可直接回答 8K 表現的 Skill |
| 例行改寫 | 跳過 | 跳過 | 跳過 |

[Composio 的 pptx 檔](https://github.com/ComposioHQ/awesome-claude-skills/blob/be2a406907dbc61b73e6827ded415c96139d13a2/document-skills/pptx/SKILL.md) 有 html2pptx、Playwright 等依賴，清單指回 Anthropic。以同一來源家族計，版本相依仍分開看。去重先看原始 repo、路徑與來源聲明，另留版本差異。

## 搜尋成本與採用決策

skills.sh 的 [查詢格式](https://skills.sh/api/search?q=icon-composer&limit=5) 一輪並行，詞、單次牆鐘秒數、代表入口的 API installs 如下。數字受網路與快取影響，未計審閱時間。安裝計數與[目錄](../README.md)中的 repo 星數分開記錄，皆不計入適配度。

| 詞 | 秒 | 代表入口 | installs |
| --- | ---: | --- | ---: |
| blender | 0.55 | roble3/blender-modeling | 6,982 |
| icon-composer | 4.51 | al1h3n/icon-composer | 21 |
| dbt | 0.88 | dbt-labs/adding-dbt-unit-test | 1,200 |
| pptx | 0.56 | anthropics/pptx | 278,809 |
| json-canvas | 0.50 | obsidianmd/json-canvas | 83,774 |
| mlx | 0.47 | itsmostafa/mlx | 110 |

**手動備援可採用。** A 有合適上游就停。缺封裝方法時 B 有價值，缺獨立簡報驗收方法時 C 有價值。沒有一層新增經實機完整驗收的成品。上表刻意走完三層作對照，例行題由人工直接排除，未測自動路由。候選判讀未盲化。

借 [Vercel](https://github.com/vercel-labs/skills/blob/589a5553fa12fdb489a2b551c3a289f4db7ad4c4/skills/find-skills/SKILL.md) 的關鍵字與作者篩選、[Google](https://github.com/google/skills/blob/0aa88eec8414cb37cf3fd7c55cf699bbe277b559/skills/developers/finding-google-skills/SKILL.md) 的官方索引、[AAS Core](https://github.com/sickn33/agentic-awesome-skills/blob/0a7264cf3e0d3adf01210c0d9ce42031a9a67cf4/README.md) 的預覽與套用分離。只送公開通用詞。專案內部欄位、檔案和資料留在原環境。這三個先例只做文件核對。
