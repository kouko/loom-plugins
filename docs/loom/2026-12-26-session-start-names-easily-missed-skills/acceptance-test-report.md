# 開場提示提醒三個容易漏用的 skill — 我試了什麼、結果如何

Tried on 2026-12-26, in a clean copy of the project at e3188c5d0.
每一條怎麼試、得到什麼：`docs/loom/2026-12-26-session-start-names-easily-missed-skills/evidence/acceptance-test-evidence.md`。

六條全部成立。這次只重測第 2 條，Claude Code 和 Codex 都有有效結果；其他五條沿用同一天稍早的結果，因為之後只新增了測試報告和紀錄。

## 你要求的，逐條結果

| # | 你要求的 | Verdict | 實際發生什麼 | 重測 |
|---|---|---|---|---|
| 1 | 新 session 的開場提示說明三個 skill 各自的使用時機，並說明一般查詢和小修改不需要它們。 | works | 新 session 的開場提示有這三個 skill 各自的使用時機，也寫明一般查詢和小修改不需要它們。相關的自動測試通過；接受變更前還會跑完整的自動測試，失敗就會擋下。 | carried over — 開場提示的內容沒有改變 |
| 2 | 只安裝 `loom-code` 時，agent 不會因開場提示而嘗試使用 `design-research` 或 `architecture-design`。 | works | 只裝 `loom-code` 時，我在兩個工具各試 16 題（12 題研究使用者或規劃架構、4 題新功能或修 bug），沒有一題開啟或呼叫 `loom-design` 的 skill，每題都正常跑完。4 題新功能或修 bug 都改用 `write-plan`。Codex 有 2 題曾用這兩個 skill 的名字搜尋自己的記憶檔，之後沒有再找它們，照常回答；這 2 題各再試 2 次都沒有再出現。 | re-tested |
| 3 | 還沒有需求文件的新功能或修 bug 請求，開場提示和 `using-loom-code` 指向同一個起點，包含沒安裝 `loom-design` 的情況。 | works | 兩處都寫先用 `capture-intent`，沒安裝 `loom-design` 時用 `write-plan`。在 Claude Code 用同一則修 bug 請求試，兩種安裝情況都選對。相關的自動測試通過；接受變更前還會跑完整的自動測試，失敗就會擋下。 | carried over — 兩處說明的內容沒有改變 |
| 4 | 用一組撰寫提醒時沒看過的新題目，在 Claude Code 實際執行：該用這三個 skill 的題目選對次數高於修改前；新功能、修 bug 和不該用 loom 的題目沒有變差。 | works | 我另寫 10 題：該用這三個 skill 的 6 題，從選對 4 題變成 6 題；其他 4 題修改前後都對。增加的 2 題都是 `engineering-research`，另外兩個 skill 原本就選對。 | carried over — 開場提示和 skill 都沒有改變 |
| 5 | 在 Codex 執行同一組題目並記錄結果；新功能、修 bug 和不該用 loom 的題目沒有變差。 | works | 同一組 10 題的結果和 Claude Code 相同：4 題變成 6 題，其他 4 題都對。開發時的 Codex 結果也有記錄，我重算後數字相符。 | carried over — 開場提示和 skill 都沒有改變 |
| 6 | 完整 package 測試通過，有改動的 plugin 版號、CHANGELOG 和 README 一致。 | works | `loom-code` 的版號、CHANGELOG 和各語言 README 都是 3.129.0。我只跑相關測試：92 項通過，3 項因為要用到真的 Antigravity CLI 而略過。完整的自動測試會在接受變更前執行，失敗就會擋下。 | carried over — 程式、版號和說明文件都沒有改變 |

看第 2 條時請留意：

- 測試時擋下了 Claude Code 的 skill 和指令，Codex 則只能讀取，所以看到的是 agent 想用什麼，不是完整做完工作的結果。
- Codex 是把提示文字直接交給它，並在每次執行時關掉其他 loom plugin，沒有改你的設定。關掉後，Codex 列出的 skill 沒有任何 `loom-design` 的；不關時 8 個都會列出。

看第 4、5 條時請留意：

- 我的題目很少，每題只跑一次，而且我寫題目前已經看過提醒的內容。
- 開發時的 32 題由另一個沒看過提醒的 agent 撰寫，前三類共 18 題，每題跑兩次。36 次中選對的次數，Claude Code 從 19 變成 34，Codex 從 22 變成 34；其他題目都沒有變差。我從它的明細重算，總數相符。
- Codex 的比較是把提示文字直接交給 Codex，不是由安裝後的 plugin 自動送出。我另外確認：在全新的 Codex 設定中，允許這個 plugin 的 hook 執行後，提示會自動送出；沒有允許時不會送出，畫面也沒有說明。

## 對你既有的資料做了什麼

沒有。這次只改 plugin 的文字、版號和測試，不會讀寫你的專案或設定。更新後，每個新 session 的開場提示會從 648 字變成 777 字（英文字數），上限是 2639。

## 我替你決定的事

- **沒安裝 `loom-design` 時怎麼處理** — 選擇在提示中寫明「有安裝才用」，不偵測安裝狀態，因為開場提示看不到還裝了哪些 plugin。之後要改成偵測，得為每個支援的工具各做一套。
- **研究提醒的範圍** — 只提醒「查到的結果可能改變決定」的情況，讓一般研究和筆記照舊直接處理。之後要放寬或縮小，改提示文字並重新測試即可。
- **版號** — 選擇 3.129.0，不是 3.128.1，因為流程說明有變。發布後不能改回。
- 沒有任何重要的審查意見被駁回。

## 你要求略過的步驟

沒有，所有步驟都沒有略過。

## 我不確定你是否想要的地方

- 提醒中有三句話沒有自動測試保護，以後被改掉不會有警告。你能接受嗎？
