# 審查已經發現的問題必須處理完才能合併
originator: kouko
kind: engineering
needs-design: no — changes internal review rules, their checker and one report template; no command, screen or external interface changes
status: confirmed 2026-12-29
intent_confirmed_sha: 327b127f8134dcf060198f44db5533c0504a536b
publication: automatic — authorized 2026-12-29 by kouko

## Problem
審查已經發現的缺陷，常常沒有處理就合併。2026-12-29 對本機記錄的評估：loom-plugins 的 33 個漏網缺陷中，有 17 個在修正前就已被發現；PR #197 和 #233 都帶著 `important` 合併，隔天才修。原因是單一 `important` 會得到 `PASS_WITH_NOTES`，之後沒有任何規則要求處理它；能重現的功能損壞若被標成 `nit`，同樣沒有人處理。

另一方面，變更前就存在的缺陷有時會擋下不相關的變更。`lenses.md` 已寫明它們不擋，但沒說該記在哪裡，使用者也沒有固定的地方看到。

受影響的是使用者：合併後才自己發現問題，再花一次變更去修。

## Proposed outcome
審查發現的每個問題都有明確去向：修掉、寫明不修的理由，或以舊缺陷列給使用者看。

| 審查發現的問題 | 結果 |
| --- | --- |
| `fatal`，或同一位 reviewer 提出兩個以上 `important` | 退回，與現行相同 |
| 這次變更引入的單一 `important` | 合併前修掉，或把不修的理由寫進驗收報告；兩者都沒有就不能完成結案 |
| 已重現的功能損壞，不論等級 | 同上 |
| 變更前就存在的缺陷 | 不擋，列進驗收報告 |
| 其他 `nit` | 不在修正回合修，留在審查記錄 |

同一回合的問題收齊後一次修完，再由全部 reviewer 同時確認一次。

預計的檔案清單（依 `cdbb3f979` 的現況推估）：

| 動作 | 檔案 | 這次的內容 |
| --- | --- | --- |
| 新增 | `docs/loom/intent/2026-12-29-handle-known-review-findings.md`、`docs/loom/2026-12-29-handle-known-review-findings/` | 變更紀錄 |
| 修改 | `loom-code/skills/closing-review/references/` 的 `lenses.md`、`convergence.md`、`acceptance.md`、`acceptance-test-report.md`，`loom-code/agents/reviewer.md` | 每種問題的去向、一次修完、報告新增的內容 |
| 修改 | `loom-code/scripts/loom_checker/` 的審查與結案檢查 | 沒有去向的 `important` 會被拒絕 |
| 修改 | `loom-code/tests/` 的對應測試 | 驗證上述規則 |
| 修改 | `loom-code` 的版號、`CHANGELOG.md`、各語言 README、根目錄 `README.md` | 升 minor 版 |
| 刪除 | 無 | — |

## Acceptance
1. 帶有單一 `important`、既沒修也沒寫理由的審查結果，無法完成結案；寫明理由後可以完成。
2. 審查規則寫明：已重現的功能損壞，不論等級都必須修掉或寫明理由。
3. 審查規則寫明：變更前就存在的缺陷不造成退回，並且必須列進驗收報告；報告範本有放它們的位置。
4. 審查規則寫明：同一回合的問題收齊後一次修完，且不順手修 `nit`。
5. 一個 `fatal`，或同一位 reviewer 的兩個 `important`，仍然會退回。

## Constraints
- 不新增需要使用者回答的停頓點。
- user-decided — 修正後由全部 reviewer 同時確認，不放寬檢查程式對最新內容的要求。
- 依 `AGENTS.md` 同步版號、CHANGELOG、衍生 manifest 與 README。

## Out of scope
- 修正後再派對抗 agent、驗收「可運作」的判定條件、測試範圍不足的提醒（第二次變更）。
- 審查人數政策。

## Open questions
- none
