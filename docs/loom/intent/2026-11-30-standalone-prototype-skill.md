# 新增獨立的 Prototype Skill
originator: kouko
kind: engineering
needs-design: no — 新增自包含 Skill 的工程指引，不變更現有站序、正式使用者介面或品質閘門
status: confirmed 2026-11-30
intent_confirmed_sha: e47ec6764008aaee21604f5e7d426352537e7dfd
publication: automatic — authorized 2026-11-30 by kouko

## Problem

現有 Loom 設計能力可透過訪談、來源查證、文字比較與規格釐清需求，但缺少專門判斷何時值得先操作不同設計方案、以及製作可丟棄原型的能力。使用者希望代理不必等到明確要求製作原型，便能辨認有價值的探索機會，同時不使一般需求增加步驟。先前受控比較及 Codex、Claude Code 的隔離 CLI 測試已提供初步正向證據，但尚未證明 description 單獨造成觸發或正式 Plugin 的穩定觸發能力。

## Proposed outcome

以已驗證的第二版候選為基礎，將原型判斷與可操作的設計探索能力，以獨立 loom-design Skill 正式交付。讓代理在有重要未決行為且操作比較能提供有用證據時主動建議原型；不需要時沿用更簡單的方法。保留現有設計流程及確認權責，不要求其他 Skill 明確呼叫它。

## Acceptance

1. loom-design 提供可被發現、獨立使用的 Prototype Skill，包含可操作的邏輯與介面探索指引，並維持自包含的檔案結構。
2. Skill 能辨認值得原型驗證的未決設計選擇，提出具體可比較的操作與觀察結果；對已確定的需求、靜態比較、單純查證、技術可行性或尚未明確的問題不把原型當成必要步驟。
3. 依使用者要求或選擇，可提供隔離、可操作、能驗證關鍵互動的原型，清楚說明如何試用、限制與尚未決定的行為；不把原型當成正式實作、已確認規格或驗收證據。
4. 保留現有設計 Skill 呼叫規則、站序、決策與品質閘門。以實際 CLI 隔離驗證及獨立行為測試覆蓋值得探索與不需要原型的案例，保留實際選用、未選用及限制，不把單次觀察當成穩定性證明。
5. 相關回歸、完整套件測試、獨立審查與驗收完成，loom-design 發行資料及使用文件一致。

## Constraints

- 初版直接參照 Matt Pocock 的 Prototype Skill，沿用已驗證的第二版候選及其邏輯、介面參考指引，保留來源與授權說明；採獨立 description 導引，不新增其他設計 Skill 的明確呼叫規則。
- 原型為選擇性探索，不增加強制站或確認關卡；不修改真實資料，不直接提升為正式程式。
- 以先前測試結果為比較基礎，另以隔離的假資料專案或適用已提交來源驗證，不修改測試專案或存取不必要私人資料。正式平台與模擬證據分開報告。
- 遵循既有 Plugin 版本、文件、跨平台檢查及發行規則。

## Out of scope

- 修改 capture-intent、design-research、write-spec 的呼叫規則或新增工作流程站。
- 新增強制原型、通用原型框架、正式產品介面、持續實驗服務或自動將原型程式轉入正式實作。
- 未經另行授權合併 PR 或更新已安裝 Plugin。

## Open questions

- none
