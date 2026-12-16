# 第三版實作規格
intent: 2026-12-15-skill-on-demand-v3@066acd18a756a335df2ad70bf8b7cd93ee22eef6

[需求](../intent/2026-12-15-skill-on-demand-v3.md) · [研究交接](https://github.com/kouko/loom-plugins/blob/67430563/docs/loom/research/skill-catalog/findings/readiness/implementation.md)

## Current state evidence

基準 a769dfb5。第六輪原版有三題未先釐清目的。第九輪兩組首步皆 16/16，尚未證明普遍提升。以小範圍、可回退的指引修改為限。

## Design decision

- REQ-1 → Acceptance 1（agent-decided）。在既有入口的例行工作與自動查找之間核對用途。比照研究候選，明列可引用委託中已有的選項。只在問題本身不清楚時允許先補提問方法。
- REQ-2 → Acceptance 2（user-decided）。明確比較與例行工作保留原分流。有共用可逆步驟時先完成，再於分歧處釐清。衝突意見本身不足以觸發查詢。
- REQ-3 → Acceptance 3（agent-decided）。在已有決策指引補充版本、適用環境、可接受替代與反例。比對候選能支持的操作，未驗證的部分不得宣稱通過。
- REQ-4 → Acceptance 4（user-decided）。讀取器、領域目錄、路由、固定鍵與網路邊界保持第二版內容。只改本 Skill 的入口與指引。套件版本依現有修訂規則同步。

## UI flows

- 「只能交比較表或調查計畫」先確認要交哪一份。選比較表後按原資料整理。
- 「先並列兩種看法」直接寫共同段落。缺少專業反例方法且允許外查時，先說明用途及通用詞。
- 「只知道檔案能匯出」僅報匯出結果。辨識率留待取得受眾資料。
