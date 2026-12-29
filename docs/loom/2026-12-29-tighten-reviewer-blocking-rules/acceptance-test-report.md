# 收斂 Reviewer 阻塞判定與提供鎖定測試環境前綴 — 試跑結果

Tried on 2026-12-29, in a clean copy of the project at ce21e91b6. 怎麼試每一條以及實際結果，見 `docs/loom/2026-12-29-tighten-reviewer-blocking-rules/evidence/acceptance-test-evidence.md`。

## 你要求的項目，一條一條看

| # | 你要求的項目 | Verdict | 實際結果 | Re-run |
|---|---|---|---|---|
| 1 | `loom-code/skills/closing-review/references/lenses.md` 不再將缺 anchor 或 fix 的模糊 finding 翻成 `NEEDS_REVISION` 退回 Build，而是明訂走既有的 `malformed-response` 同 reviewer 重試政策；且第 75 行附近保留 `"at least \`important\`"` 並移除矛盾的 `"so the round sends it back"`。 | works | 缺 anchor 或具體修法的 finding 已改為走既有的 `malformed-response` 同 reviewer 重試流程，架構違規也只保留「至少 `important`」而移除矛盾的退回說法；相關自動化測試全部通過（完整測試套件將在接受前執行並攔截失敗）。 | — |
| 2 | `lenses.md` 明確依後果區分 `fatal` 與 `important`、規定同根因（單一修法可關閉者）於單一 reviewer 內合併並保留最高嚴重度，且明訂初次 diff 型審查只阻塞本次改動引入、惡化、暴露或依賴（或 Acceptance 涵蓋）的缺陷（保留 `plan` 與 fix round 原規則）。 | works | 已按後果切分 `fatal` 與 `important`，加入單一 reviewer 內同根因合併並保留最高嚴重度的規則，並將初次 diff 型審查的阻塞範圍限制在本次改動相關或 Acceptance 涵蓋的缺陷（同時保留 `plan` 與 fix round 的原規則）；相關自動化測試全部通過（完整測試套件將在接受前執行並攔截失敗）。 | — |
| 3 | `loom-code/scripts/loom_checker/reviewers.py` 與 `loom-code/agents/reviewer.md` 拒絕「維度分數為 `NEEDS_REVISION` 但該維度沒有任何非 `nit` finding」以及「總結論為 `NEEDS_REVISION` 但 `findings` 沒有任何非 `nit` finding」的審查結果，同時維持 `PASS_WITH_NOTES` 可無 finding 的既有行為。 | works | 結構檢查與 reviewer 說明都已拒絕缺乏非 `nit` finding 的 `NEEDS_REVISION` 維度分數與總結論，並保留 `PASS_WITH_NOTES` 在未獨立驗證項目上可無 finding 的既有行為；相關自動化測試全部通過（完整測試套件將在接受前執行並攔截失敗）。 | — |
| 4 | `loom-code/skills/closing-review/references/reviewer-dispatch.md` 指示於派發 packet 附上專案鎖定環境測試前綴以執行改動測試檔（不含完整套件），並說明無法執行測試的唯讀環境記 `PASS_WITH_NOTES` 且不降級已確立的阻塞缺陷，同時保留 `controlled_role_dogfood.py` 抽取所需的既定標題與短語。 | works | 派發說明已加入於 packet 附上鎖定環境測試前綴、只跑改動測試檔不跑完整套件、唯讀環境記 `PASS_WITH_NOTES` 且不降級阻塞缺陷的指示，並保留抽取所需的既有標題與短語；相關自動化測試全部通過（完整測試套件將在接受前執行並攔截失敗）。 | — |

## 對你既有的資料做了什麼

Nothing — it only touched files this change created and the repository's own rule, checker, and test files; it does not migrate or alter any user data.

## I decided for you

Nothing — every choice was either yours or forced.

## Steps you told me to skip

Nothing — no step was skipped.

## Things I am not sure you want

Nothing.
