# 用同一個工程品質 Skill 提供標準與獨立健檢的原型
originator: kouko
kind: engineering
needs-design: no — 本輪只建立並驗證隔離的 Skill 原型及研究證據，不變更正式 plugin 的使用者介面或開發流程
evidence: [docs/loom/research/2026-11-28-mattpocock-follow-up.md, docs/loom/research/2026-11-28-mattpocock-architecture-pilot.md, docs/loom/research/2026-11-29-engineering-quality-skill.md, docs/loom/research/2026-11-29-engineering-quality-skill-invocation-pilot.md]
status: confirmed 2026-11-29
intent_confirmed_sha: 9bde8d3695d1356cfb710744d6374b37eae0b19b
publication: automatic — authorized 2026-11-29 by kouko

## Problem

Loom 的實作者與審查者已共用三份工程品質標準，但仍沒有專門入口在沒有新變更需求時主動檢查既有程式碼。將標準放進獨立 Skill 又直接依賴其內部檔案會降低封裝性；先前合成試驗已確認部分平台能透過名稱取得標準，但尚未用實際標準和獨立工作角色驗證正式整合是否可靠。

## Proposed outcome

建立一個可獨立試用的工程品質 Skill 原型，讓其他 Skill 依名稱取得所需品質標準，也讓使用者在沒有開發變更時進行唯讀工程品質健檢。以實際標準、跨平台呼叫及傳統程式專案的對照結果判斷是否值得正式取代共用檔案的讀取方式。

## Acceptance

1. 原型管理現有測試、程式碼設計及文件三份標準，各有唯一來源；與現行標準比較，規則內容與義務不丟失、不改義。
2. 實作規劃、實作者、獨立審查者可藉由品質 Skill 的公開名稱取得適用標準；呼叫端不需要指定其內部參考檔路徑，取得標準不會誤啟動健檢或修改程式碼。
3. 實際驗證可用平台及獨立子 Agent 的讀取行為；每個測試結果能從實際工具事件與輸出核對，未執行、失敗或無法確認的情況明確保留。找不到品質 Skill 或標準時，不得宣稱已取得標準或已完成獨立品質驗證。
4. 使用者能以原型針對既有程式專案發現有程式碼與維護歷史證據的工程品質問題；以已知的轉錄應用案例與至少一個未參與原型設計的案例，對照一般品質審查的結果、誤報與成本，提供可追溯的發現及比較結論。
5. 原型實驗不修改正式 plugin 的執行契約或已安裝副本；實作與審查的獨立性、現行測試及品質閘門均保持不變。交付原型及證據，明確交代正式整合所需的剩餘條件。

## Constraints

- 沿用現有工程標準，不再定義另一套品質規則。
- 依名稱使用品質能力，不依賴另一個 Skill 的私有檔案路徑；可使用各平台支援的公開入口解析方式。
- 研究與健檢保持唯讀，不直接修改受評估專案、安裝 plugin 或傳送私有專案資料至外部服務。
- 不增加 Loom 的必經開發階段、品質閘門或使用者確認次數。

## Out of scope

- 原型驗證完成前將正式 Build、Write Plan、Closing Review 的讀取方式替換掉。
- 自動修復、執行重構、定期排程健檢、自動建立問題單或合併變更。
- 合併實作與審查者的角色、改動審查分數及驗收證明規則。
- 正式 plugin 釋出或更新已安裝副本。

## Open questions
- none
