# 修正 shell 驗證程式的測試清單辨識
originator: kouko
kind: engineering
needs-design: no — 修正既有內部測試清單辨識，不新增介面或多狀態流程
status: confirmed 2026-12-05
publication: automatic — authorized 2026-12-05 by kouko
intent_confirmed_sha: 2d5f3afe1f0bbaba7dfe9bce8a1cde86f128177b

## Problem
維護者完成已納入正式測試的 shell 驗證程式後，結案檢查仍可能認定該程式不在測試清單中，阻止產生驗證證明。file-preview 合併時曾遇到此問題，最終以缺少驗證證明的狀態交付。

## Proposed outcome
檢查器能一致辨識正式測試清單中同一支 shell 驗證程式，不因清單使用相對或絕對路徑而誤拒。

## Acceptance
1. 正式測試清單以 repository 內的相對路徑或絕對路徑列出同一支 shell 驗證程式時，檢查器均能認定該程式已納入測試。
2. 未被正式測試清單列出的程式，仍不會因這項修正被認定已納入測試。
3. 結案檢查能接受以絕對路徑列入正式測試的 shell 驗證程式，既有程式來源與範圍限制仍有效。

## Constraints
- 使用目前 fix-tool-issue worktree。
- 保留既有品質檢查與驗證要求。
- 不修改、提交或清理另一工作流的未追蹤研究檔案、備份 stash 或待清理分支。

## Out of scope
- file-preview 的功能與差異預覽行為。
- 任意解析 shell 內容以追蹤其間接執行的所有程式。
- 回溯修改已合併 PR #201 的驗證紀錄。

## Open questions
- none
