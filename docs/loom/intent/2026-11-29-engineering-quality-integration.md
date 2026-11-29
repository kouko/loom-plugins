# 將工程品質標準與獨立健檢整合成正式 Skill
originator: kouko
kind: engineering
needs-design: no — 依專案既定分類，Skill、Agent 及內部參考規約屬工程變更，不新增 CLI/API/UI 介面
status: confirmed 2026-11-29
intent_confirmed_sha: d6e25b5d43d4c6f8718bf20a7ccc3d622cda8245
publication: automatic — authorized 2026-11-29 by kouko
evidence: [docs/loom/2026-11-29-engineering-quality-prototype/acceptance-test-report.md, docs/loom/2026-11-29-engineering-quality-prototype/evidence/host-pilot.md, docs/loom/2026-11-29-engineering-quality-prototype/evidence/application-comparison.md, docs/loom/research/2026-11-29-engineering-quality-skill.md]

## Problem

Loom 已有共用工程品質標準與實作紀律，但沒有讓其他 Skill 按公開名稱取得標準及讓使用者主動健檢既有程式碼的正式入口。已驗收的原型證明此方式在部分平台可用，卻尚未確認正式 Plugin 裡所有既有品質標準讀取者、所有支援平台及獨立 Agent 的相容性。若直接釋出，可能讓實作者或審查者無法取得原有品質義務。

## Proposed outcome

一次完成正式 `engineering-quality` Skill 與既有品質標準讀取者的整合，使品質標準由同一個 Skill 管理，可透過名稱取得，也可供使用者進行獨立、唯讀的工程品質健檢。正式釋出前，驗證所有現有支援平台的實際相容性，維持原有的開發流程及獨立驗證責任。

## Acceptance

1. 正式 Skill 管理測試、程式碼設計、文件品質三份標準，以及工程基準（測試驅動開發、除錯及實作紀律）；每條規則仍有唯一權威來源，原有內容、義務及適用條件不丟失或改義，不長期維護平行副本。
2. 所有原有品質標準讀取者（包含規劃、實作、獨立審查及對抗檢查）透過公開 Skill 名稱取得原有適用標準及工程基準，不指定另一個 Skill 的私有參考檔路徑。讀取標準不會啟動健檢、改變任務或修改程式碼。
3. 使用者可直接呼叫正式 Skill 對既有程式專案進行唯讀健檢；回報有實際程式碼、維護歷史和測試證據支持的候選問題、較小改善方式及限制，不將結果冒充正式變更審查或直接執行改善。
4. 正式釋出前，在 Codex、Claude Code、OpenCode、Antigravity 的隔離實際 Plugin 環境中，驗證公開名稱解析、適用標準讀取、實作者與獨立審查子 Agent 的各自取得能力，以及使用者直接呼叫健檢；每項結果有實際工具事件或等效證據，未執行或無法確認不得算通過。
5. 品質 Skill 不可用、缺少標準或讀取失敗時，呼叫端不得宣稱已取得完整標準、已完成品質審查或已通過驗證；現有獨立性、驗收證明與品質閘門的義務不被削弱。
6. 所有現有回歸保護、完整 Loom package suite、發布文件與受影響 plugin 版本資訊一致；正式釋出前完成獨立驗收並如實呈現跨平台相容性結果。

## Constraints

- 一次完成完整架構整合，不長期保留兩套正式讀取方式。
- 沿用已驗收原型的名稱呼叫方向；各平台可使用自身支援的公開 Skill 入口解析方式，不能依賴偶然自動觸發或直接開啟別的 Skill 的私有文件。
- 不新增必經開發階段、品質閘門或額外使用者決策點；不合併實作者與審查者的責任。
- 健檢保持唯讀，不傳送私有專案資料到其他服務；未驗證平台不視為已相容。

## Out of scope

- 其他四份 Plugin 共用執行資源（平台工具、CLI 結果、Agent 調度）的 Skill 化，另行研究。
- 自動執行健檢發現的重構、定期排程、自動建立問題單或自動修復。
- 重設 TDD 循環或除錯紀律、改變 review 的角色分工與判分標準、改寫原有工程品質原則。
- 未經另行授權合併 PR 或更新已安裝 Plugin。

## Open questions
- none
