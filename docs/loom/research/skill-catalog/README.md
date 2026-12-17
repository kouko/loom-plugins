# Loom 外部 Skill 集合目錄

這份目錄保留 [2026-12-15 的研究快照](https://github.com/kouko/loom-plugins/tree/674305631ec253d35500b6775ae8e555d2f5b295/docs/loom/research/skill-catalog)。若要使用已合併的功能，請從 [skill-on-demand 使用說明](../../../../loom-workflow/skills/skill-on-demand/README.md) 開始。整合版本為 [PR #222](https://github.com/kouko/loom-plugins/pull/222) 的 loom-workflow 5.36.2。

## 研究索引

| 想知道什麼 | 建議閱讀順序 |
| --- | --- |
| 這 24 個領域怎麼來的？ | [分類草案](../2026-12-15-skill-catalog-taxonomy.md) → [分類比較](../2026-12-15-skill-catalog-comparison.md) → [兩層分類決策](taxonomy.md) |
| 哪些集合值得先看？ | [跨集合比較](../2026-12-15-skill-catalog-cross-collection.md) → [評估口徑](evaluation-criteria.md) → [能力索引](capabilities.md) → [重複與缺口](findings/coverage-gaps.md) |
| 格式不符時能借用哪一段？ | [分段重用](../2026-12-15-skill-stage-reuse.md) → [簡報實驗](findings/stage-reuse-pilot.md) → [可借用的方法](findings/reusable-knowledge.md) → [選用決策](findings/reuse-decision.md) |
| 找到來源後如何判斷適用性？ | [七個情境](findings/source-comparison.md) → [方法與驗收](findings/expertise.md) → [四組實驗](findings/four.md) → [問題、驗收、方法](findings/qual.md) → [按需拆解](findings/study.md) |
| 什麼時候先問、先做或查找？ | [雙用途驗證](findings/routing-check.md) → [動態查找](findings/discovery.md) → [第二版試用](findings/dogfood-v2/README.md) → [片段位置](findings/placement/README.md) → [提問時機](findings/gap/README.md) → [候選驗證](findings/readiness/README.md) |

## 第四版採用的做法

- **找來源。** 依領域和工作動作縮小範圍。查到候選後才閱讀需要的片段，同一份文件可以同時提供問題、驗收與方法。研究目錄中的專案沒有因此全部取得讀取權限。[執行時目錄](../../../../loom-workflow/skills/skill-on-demand/references/catalog.md)
- **決定是否外查。** 例行工作留在本地。先做可共用的部分，遇到委託者才能決定的分歧再詢問。缺少專業依據時依原有權限公告缺口與通用主題。離線優先，動態選讀仍須明確要求。[第三版規格](../../2026-12-15-skill-on-demand-v3/spec.md) · [選讀限制](../../../../loom-workflow/skills/skill-on-demand/references/discovery.md)
- **決定是否採用。** 先找一個會讓方案失效的反例。只修改有缺口的部分，再用相同情境重驗並保留原有條件。若交付只要求標題和圖表一致，手動更新也可驗收。若要求自動連動，測試時只能改資料。[第四版規格](../../2026-12-16-skill-on-demand-v4/spec.md) · [決策指南](../../../../loom-workflow/skills/skill-on-demand/references/decisions.md) · [驗收題](../../../../loom-workflow/tests/skill-on-demand/gain.json)

## 如何解讀舊資料

[早期設計](manual-fallback-design.md)、[品質決策](findings/quality-decision.md)及[實作交接](findings/readiness/implementation.md)記錄各階段的假設。文中的「尚未實作」指當時進度。候選差異檔只用來重現實驗，請勿套回目前版本。第二版沿用主線的[規格](../../2026-12-15-skill-on-demand-v2/spec.md)和[驗收案例](../../2026-12-15-skill-on-demand-v2/acceptance.md)。

研究中的排名與覆蓋率只描述該次取樣。離線盲評能比較特定回答，無法證明宿主會自動載入技能，也無法保證外部方法能改善所有任務。

## 依領域瀏覽

24 個領域，98 筆領域對應，95 個不同 repo。先按工作領域開啟子頁，對照用途與限制，再從編號查固定版本原文。各頁按 repo 星數排列。星數反映整個專案的關注度，子套件的使用量需另外查證。

**先看有回報與修正紀錄的五個案例。** [Expo](https://github.com/expo/skills/issues/320) 的預覽網址、[Google](https://github.com/google/skills/issues/235) 的 YAML 解析、[寶玉](https://github.com/JimLiu/baoyu-skills/issues/216) 的內嵌副本、[Obsidian](https://github.com/obsidianmd/obsidian-skills/issues/163) 的宿主設定、[Marketing Skills](https://github.com/coreyhaines31/marketingskills/issues/1171) 的版本欄位。每個案例只支持所述問題曾獲處理。全表均待獨立產物驗收。

| 領域 | 筆數 | 集合 |
| --- | ---: | --- |
| [01 軟體工程](collections/software-engineering.md) | 4 | mattpocock/skills、obra/superpowers、addyosmani/agent-skills、github/awesome-copilot |
| [02 Web 開發](collections/web.md) | 4 | vercel-labs/agent-skills、antfu/skills、vuejs-ai/skills、better-auth/skills |
| [03 應用程式](collections/apps.md) | 4 | android/skills、expo/skills、daveebbelaar/bama、callstackincubator/agent-skills |
| [04 雲端與基礎設施](collections/cloud.md) | 4 | google/skills、aws/agent-toolkit-for-aws、cloudflare/skills、microsoft/azure-skills |
| [05 安全與隱私](collections/privacy.md) | 4 | mjmirza/app-store-compliance、microsoft/skills、mukul975/Privacy-Data-Protection-Skills、goul4rt/lgpd-skills |
| [06 硬體與實體工程](collections/hardware.md) | 5 | aklofas/kicad-happy、zhinkgit/embeddedskills、BaratiLab/mechanical-engineering-skills、BackplaneWorks/kistack、beriberikix/zephyr-agent-skills |
| [07 遊戲與互動](collections/games.md) | 4 | Donchitos/Claude-Code-Game-Studios、gamedev-skills/awesome-gamedev-agent-skills、thedivergentai/Game-Dev-Agentic-Skills、jammyfu/open-game-skills |
| [08 資料工程與資料庫](collections/data-engineering.md) | 5 | supabase/agent-skills、dbt-labs/dbt-agent-skills、astronomer/agents、databricks/databricks-agent-skills、motherduckdb/agent-skills |
| [09 資料分析與商業智慧](collections/analytics.md) | 4 | anthropics/knowledge-work-plugins、openai/plugins、microsoft/skills-for-fabric、nimrodfisher/data-analytics-skills |
| [10 人工智慧與機器學習](collections/ml.md) | 4 | Orchestra-Research/AI-Research-SKILLs、huggingface/skills、NVIDIA/skills、mlflow/skills |
| [11 Agent 與自動化](collections/agents.md) | 4 | muratcankoylan/Agent-Skills-for-Context-Engineering、czlonkowski/n8n-skills、langchain-ai/langchain-skills、n8n-io/skills |
| [12 介面與互動設計](collections/ui.md) | 3 | nextlevelbuilder/ui-ux-pro-max-skill、google-labs-code/stitch-skills、ibelick/skills |
| [13 視覺與平面設計](collections/visual.md) | 4 | JimLiu/baoyu-skills、Owl-Listener/designer-skills、VaneAi888/vane-gpt-image-skills、langchain-ai/design-agent |
| [14 3D、動畫與影音](collections/media.md) | 4 | heygen-com/hyperframes、remotion-dev/skills、arjun988/blender-skills、elevenlabs/skills |
| [15 寫作、文件與出版](collections/documents.md) | 4 | anthropics/skills、WenyuChiou/academic-writing-skills、haowjy/creative-writing-skills、bahayonghang/academic-writing-skills |
| [16 知識管理](collections/knowledge.md) | 4 | obsidianmd/obsidian-skills、openai/plugins、kfchou/wiki-skills、vanillaflava/llm-wiki-skills |
| [17 研究與科學](collections/research.md) | 4 | Imbad0202/academic-research-skills、K-Dense-AI/scientific-agent-skills、zLanqing/codex-claude-academic-skills、brycewang-stanford/Auto-Empirical-Research-Skills |
| [18 教育與學習](collections/education.md) | 4 | GarethManning/education-agent-skills、anthropics/k12-teacher-skills、flysheep-ai/education-skills、kevintsai1202/teaching-site-skills |
| [19 產品與專案管理](collections/product.md) | 4 | phuryn/pm-skills、deanpeters/Product-Manager-Skills、mohitagw15856/pm-claude-skills、RefoundAI/lenny-skills |
| [20 行銷與銷售](collections/marketing.md) | 4 | coreyhaines31/marketingskills、AgriciDaniel/claude-seo、AgriciDaniel/claude-ads、Ryze-AI-Adgent/marketing-engineering-skills |
| [21 財務與投資](collections/finance.md) | 4 | anthropics/financial-services、tradermonty/claude-trading-skills、himself65/finance-skills、JoelLewis/finance_skills |
| [22 企業營運與管理](collections/operations.md) | 4 | anthropics/knowledge-work-plugins、borghei/Claude-Skills、tuanductran/hr-skills、josavicentevw/ai-agent-skills |
| [23 專業服務與公共領域](collections/professional.md) | 4 | anthropics/knowledge-work-plugins、anthropics/claude-for-legal、rohasnagpal/legal-ai-skills、ThomasMoreAI/legal-skills-open |
| [24 個人生產力與生活](collections/personal.md) | 5 | googleworkspace/cli、ballred/obsidian-claude-pkm、davekilleen/Dex、xcrrr/claude-skills、mostafa-drz/claude-skills |
