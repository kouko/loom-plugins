# 第四版實作規格
intent: 2026-12-16-skill-on-demand-v4@0e4d7bb92a0022d3cf86c271a8662fe7f264d298

## Current state evidence

84cb3898 已要求重驗與撤回。六題新題的反例檢查有無外部摘要都過五題。固定範本可核對三項規則和一項能力界線。改良項目限判斷指引。

## Design decision

- REQ-1 → Acceptance 1（agent-decided）。在既有決策指南與入口加入一個可能失敗的情境，放在不可逆蒐集之前。
- REQ-2 → Acceptance 2（agent-decided）。以任務要求及已有片段作比較，保留可驗證的改善，證據不足時沿用仍有根據的部分。
- REQ-3 → Acceptance 3（agent-decided）。區分結果、必要機制與可選方法。
- REQ-4 → Acceptance 4（user-decided）。不擴大第三版外查與動態試用。

## UI flows

只需成果一致時，重開副本核對。使用者指定無人介入更新時，測試期間不手動改標題。只補來源時保留原句。
