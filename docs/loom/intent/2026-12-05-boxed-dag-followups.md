# 框內 DAG 收尾：修正 4 個審查 nit 並持久記錄框寬裁量的延後決定
originator: kouko
kind: engineering
needs-design: no — 只修 memory 條目、skill reference 文字與版本 metadata，不改 CLI／API／commands／tsx／templates 任何介面表面
evidence: [docs/loom/2026-12-04-visualization-boxed-dag-nodes/attestation.json]
status: confirmed 2026-12-05
intent_confirmed_sha: 3567bf1a3c2e60c06776b578f671a9cc8cf74b38
publication: automatic — authorized 2026-12-05 by kouko

## Problem

PR #199（change 2026-12-04-visualization-boxed-dag-nodes，已合併進 main）的收尾審查留下 4 個 non-blocking nit，其中一個延後決定沒有持久記錄：

- repo memory 條目「word-context-for-v-glyphs-lives-in-one-shared-predicate」的差異比對計數寫成「(14 here)」，但任何有記錄的 run 都不是 14 個形狀；同一條目的 sources 引用只列修正 commit（0a193d635），而判定其後已窄化（1caee2aa7），引用與本文描述的判定不一致。
- loom-visualization 的 `references/node-structure.md` 把 40-cell 寬度預算寫成未加範圍限定的規則，而 template 12 已明說該預算只屬於產生器 payload——兩個檔案對「40 cell 是否管 template 12 的框內節點」說法矛盾。
- 使用者延後處置的框寬裁量（框內樣式的選擇結果依賴起草者選的框寬，同一輸入兩個起草者可能選不同樣式）只記錄在該 change 的 store 內，合併之後，下一個碰到樣式選擇條件的人找不到這個決定。

影響：未來讀 memory store 與 skill reference 的貢獻者或 agent 會被錯誤計數與引用誤導，或掉進兩個檔案的寬度規則矛盾；延後決定等於遺失。

## Proposed outcome

持久記錄與 skill reference 文字和已合併程式碼的最終行為一致：memory 條目的計數與引用有出處、與證據相符；node-structure.md 的寬度預算段落不再與 template 12 矛盾；框寬裁量的延後決定在 repo 裡有 change store 之外找得到的記錄。

## Acceptance

1. `docs/loom/memory/word-context-for-v-glyphs-lives-in-one-shared-predicate.md` 的差異比對計數敘述與 change 2026-12-04-visualization-boxed-dag-nodes 證據檔記錄的輸入計數一致（或移除該括號計數）；sources 線同時記錄修正 commit（0a193d635）與窄化 commit（1caee2aa7）。
2. `loom-workflow/skills/loom-visualization/references/node-structure.md` 的 width budget 段落加上範圍限定，與 template 12 不再矛盾：40-cell 預設屬於產生器 payload，template 12 的框內樣式在寬度上限內換行到框寬；現有 pin（`test_references.py` 要求該檔含字串 "40" 與 "width budget"）仍通過。
3. `docs/loom/memory/` 新增一條目記錄框寬裁量與使用者 2026-12-05 的延後決定，`index.md` 有對應行；該條目在 change store 之外可被檢索到。
4. 完整 package suite 通過；loom-workflow 版號依 repo 規則 bump（patch）、CHANGELOG 加區段、三份 loom-workflow README 與 root README 的版本字串同步。

## Constraints

- user-decided（2026-12-05）：180 欄仍是預設寬度上限，只有對話或專案指示中明確指定的寬度取代它；全域 ≲72 欄指示不自動取代。template 12 現行文字已符合，本 change 不改它。
- docs/loom/memory 內部文件用英文（repo 語言政策）。
- memory 檔與 skill reference 是功能內容：本 change 的持久記錄必須在 finalize-review 產生 attestation 之前 committed，事後補會讓 attestation 失效。
- 不改動 2026-12-04 change 的 store 與其已完成的驗證結論。
- loom-workflow 版號走 AGENTS.md 的 Versioning 規則：`.claude-plugin/plugin.json` 是 SSOT，其他 manifest 經 sync script 衍生，不手改。

## Out of scope

- 框寬裁量本身的修正（讓樣式選擇變確定、或補寬度／分組規則）——只記錄，不修。
- template 12 的寬度文字變更（現行文字已符合使用者決定）。
- 任何檢查腳本或其他程式行為的變更。
- 重新開啟 2026-12-04 change 的審查或驗收流程。

## Open questions

- none
