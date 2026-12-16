# 06　硬體與實體工程

[總目錄](../README.md) · [統計口徑](../evaluation-criteria.md) · 2026-12-15

電路板、機械 CAD 和韌體各有專門入口。確認開發板與工具鏈後再選。

| 集合與發行者 | 用途 | 可借用的方法或限制 |
| --- | --- | --- |
| 1 [aklofas/kicad-happy](https://github.com/aklofas/kicad-happy) · 個人 | KiCad 電路圖、PCB 審查與物料清單 | 借用從資料表到選料的證據鏈，供應商資訊需更新 |
| 2 [zhinkgit/embeddedskills](https://github.com/zhinkgit/embeddedskills) · 社群 | 嵌入式韌體建置與工具鏈 | 可參考編譯器分流，實機操作需指定硬體與開發工具 |
| 3 [BaratiLab/mechanical-engineering-skills](https://github.com/BaratiLab/mechanical-engineering-skills) · 官方 | 機械設計、CAD 與製造分析 | 保留論文方法的假設及適用材料，排除模板目錄 |
| 4 [BackplaneWorks/kistack](https://github.com/BackplaneWorks/kistack) · 社群 | KiCad 佈局、封裝與製造檔輸出 | 可借用輸出前的檢查順序，與 kicad-happy 同領域 |
| 5 [beriberikix/zephyr-agent-skills](https://github.com/beriberikix/zephyr-agent-skills) · 個人 | Zephyr 開發板初始化與連線 | 區分開發板設定與通訊模組，整合驗證需對應板卡 |

## 維護與社群紀錄

PR、議題欄的數字為樣本計數，連結開啟其中一例。每列使用同一個集合編號。

| 編號 | 星數 | 入口名 | 推送日 · 活躍日 | 貢獻者 | PR | 議題 | 測試線索 | 證據 |
| --- | ---: | ---: | --- | ---: | ---: | ---: | --- | --- |
| 1 | 2,063 | 11 | 2026-12-14 · 3 | 17 | [18](https://github.com/aklofas/kicad-happy/pull/59) | [18](https://github.com/aklofas/kicad-happy/issues/70) | [檔案](https://github.com/aklofas/kicad-happy/blob/6b9767e19979cdef91631573753b1547efdbeab9/tools/tests/__init__.py) | 互動 |
| 2 | 848 | 11 | 2026-12-09 · 4 | 9 | [20](https://github.com/zhinkgit/embeddedskills/pull/29) | [2](https://github.com/zhinkgit/embeddedskills/issues/17) | [檔案](https://github.com/zhinkgit/embeddedskills/blob/1f3566d33654f8a10b3467da78a11d1b04143fac/.github/maintenance/tests/test_repo_tools.py) | 互動 |
| 3 | 467 | 34 | 2026-11-03 · 3 | 1 | 0 | 0 | [檔案](https://github.com/BaratiLab/mechanical-engineering-skills/blob/119b1a946e2ea43784f5d045057b59757a1a7dd1/skills/agentscad-fdm-dfam/tests/test_dfam.py) | 待核 |
| 4 | 439 | 11 | 2026-12-02 · 8 | 3 | [13](https://github.com/BackplaneWorks/kistack/pull/18) | 0 | [檔案](https://github.com/BackplaneWorks/kistack/blob/c42eda61158cc935b06098b94a542763be0ef804/tests/layout-placement/make_fixture.py) | 待核 |
| 5 | 79 | 22 | 2026-05-18 · 5 | 2 | [3](https://github.com/beriberikix/zephyr-agent-skills/pull/4) | 0 | — | 觀察 |

## 固定版本文件抽查

每庫兩份文件，確認入口格式。大型 repo 的抽樣只代表其中部分用途。

1. [kicad](https://github.com/aklofas/kicad-happy/blob/6b9767e19979cdef91631573753b1547efdbeab9/skills/kicad/SKILL.md)、[jlcpcb](https://github.com/aklofas/kicad-happy/blob/6b9767e19979cdef91631573753b1547efdbeab9/skills/jlcpcb/SKILL.md)
2. [can](https://github.com/zhinkgit/embeddedskills/blob/1f3566d33654f8a10b3467da78a11d1b04143fac/can/SKILL.md)、[gcc](https://github.com/zhinkgit/embeddedskills/blob/1f3566d33654f8a10b3467da78a11d1b04143fac/gcc/SKILL.md)
3. [sketch-to-cad](https://github.com/BaratiLab/mechanical-engineering-skills/blob/119b1a946e2ea43784f5d045057b59757a1a7dd1/skills/sketch-to-cad/SKILL.md)、[query2cad-freecad](https://github.com/BaratiLab/mechanical-engineering-skills/blob/119b1a946e2ea43784f5d045057b59757a1a7dd1/skills/query2cad-freecad/SKILL.md)
4. [pcb](https://github.com/BackplaneWorks/kistack/blob/c42eda61158cc935b06098b94a542763be0ef804/skills/pcb/SKILL.md)、[pcb-product-render](https://github.com/BackplaneWorks/kistack/blob/c42eda61158cc935b06098b94a542763be0ef804/skills/pcb-product-render/SKILL.md)
5. [zephyr-index](https://github.com/beriberikix/zephyr-agent-skills/blob/ed63cdfb8cdfbeb5946ea39c33f4aa6bcf3a5cce/skills/zephyr-index/SKILL.md)、[zephyr-module](https://github.com/beriberikix/zephyr-agent-skills/blob/ed63cdfb8cdfbeb5946ea39c33f4aa6bcf3a5cce/skills/zephyr-module/SKILL.md)
