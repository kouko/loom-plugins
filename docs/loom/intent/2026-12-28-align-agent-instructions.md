# 修正與現況不符的 agent 說明
originator: kouko
kind: engineering
needs-design: no — 只修正給 agent 看的既有說明、對應的 README 敘述與內部估算，不改使用者輸入或閱讀的介面
status: confirmed 2026-12-28
intent_confirmed_sha: 48d90f75a3fe2485eff87b0e589b4a032ee869aa
publication: automatic — authorized 2026-12-28 by kouko

## Problem
loom 給 agent 看的說明有一部分沒有跟上後來的改動，照著做會做錯。受影響的是用 loom 開發的人：

- 開場說明寫「剛好問使用者三次」，但後面的步驟又要求缺少決定或授權時要問。條件已改變時，只守三次的 agent 可能不問就沿用或更換舊決定。
- 四個角色引用的 plugin 檔案沒有說明從哪裡算起。2026-12-28 在 Claude Code 實際派出審查角色，它不知道 plugin 裝在哪裡，在其他目錄也找不到檔案。
- 部分說明寫著舊的模型版本，或提到已不存在的 skill、角色與文件。skill-retro 估算 token 數的方法也不符合目前模型，會低估長度，可能放行超過模型上限的內容。
- 部分句子互相矛盾、不完整或彼此不一致，例如審查角色不准改檔案，卻又被要求用編輯工具；兩處平行派工規則列出的例外不同。

## Proposed outcome
agent 讀到的說明彼此一致，引用的檔案找得到，內容符合目前的狀況。

三個預定決定點維持不變。在它們之外，agent 依情況處理：

| 情況 | agent 的做法 | 理由 |
|---|---|---|
| 會改變使用者要的結果、看得到的行為或已確認需求的選擇還沒決定 | 問使用者 | 這是使用者的決定 |
| 新的事實會讓上述已做的決定被更換 | 問使用者，即使以前確認過 | 舊的確認是依當時的條件做的 |
| 需要沒有拿到的授權，包括削弱防護 | 問使用者 | agent 不能自行給自己權限 |
| 該步驟的程序明文要求詢問 | 問使用者 | 保留現有規定 |
| 其他 | 自己決定並記下理由 | 不拿技術細節打擾使用者 |

提問一律說明後果，不要求使用者讀程式碼。

預計變動的檔案（依 repo 目前狀況估計）：

- 提問規則：`loom-code/hooks/session-start`、root 與 loom-code 的 README、loom-design 的 README
- 角色與路徑：`loom-code/agents/` 四個檔案、`lenses.md`、`recovery.md`、`absence-recovery.md`、`scripts/check-skill-crossrefs.py`
- loom-code 其他說明：`implementation.md`、`no-intent-interview.md`、`scripts/check_contract_citations.py`
- skill-retro：`SKILL.md`、三個 prompt、`runtime-protocol.md`、`claude-code-tools.md`、`scripts/main.py`、`scripts/report.py`
- loom-workflow 其他說明：`privacy-judge-spec.md`、`privacy-scan.py`、`compose-commit.md`、`seven-block-schema.md`、`fidelity-check.md`、`loom-interactive-diagram/SKILL.md`
- 與上述內容有關的既有測試
- 版號檔、CHANGELOG 與本變更自己的紀錄

不刪除任何檔案。

## Acceptance
1. 開場說明與 README 不再說只問三次、最多三次或只問三件事；寫明三個預定決定點，以及在它們之外什麼情況才問。
2. 全新的 agent 只看新的開場說明處理三種情況各 3 次：使用者以前確認過的決定因前提改變而需要更換時，3 次都先問；缺少會影響結果的選擇時，3 次都先問；純技術選擇時，3 次都自己決定並記下理由。
3. 在沒有 loom 原始碼的專案裡用 Claude Code 派出四個角色，每個都能開啟自己說明中引用的 plugin 檔案；其他平台沒有實測的要在報告中寫明。
4. 角色說明引用的 plugin 檔案若不存在，既有的死連結檢查仍會回報。
5. skill-retro 的說明與程式使用同一個目前的 Sonnet 版本與價格，而且同樣長度的內容估出的 token 數符合官方公布的比例，超過模型上限的內容會被擋下。
6. 本次列出的說明與程式不再引用不存在的 skill、角色，或只存在於本 repo 的文件與測試。
7. 審查角色的說明只允許讀取和搜尋；撰寫 intent 的說明不再同時主張手寫與不可手寫；提交說明中隱私判斷的句子完整可懂；兩處平行派工規則列出相同的例外。
8. 以下規則仍然存在：其他三個角色使用編輯工具的規定、獨立工作預設平行派出、隱私檢查失敗時一律停止。

## Constraints
- 三個預定決定點的內容不變。

## Out of scope
- 檢查結果中的 F16 至 F23，包括每回合的語言提醒、強制派工的規定、loom-memory 的索引規則
- 更改哪些步驟的程序要求詢問使用者

## Open questions
- none
