# 用 agy 審查時依風險選 Gemini 模型 — 我試了什麼、結果如何

Tried on 2026-12-23, in a clean copy of the project at ce59f90dc6161f98c23e5d7360657dd0bb983045. 每一條怎麼試、得到什麼：`docs/loom/2026-12-23-agy-gemini-model-choice/evidence/acceptance-test-evidence.md`。

這次沒有真的執行任何 agy 審查，因為那會花錢並把內容送到外部。我請三個沒看過這次變更的 agent 只讀說明，再各自決定要用哪個模型。模型清單是 2026-12-23 取得的 `agy models` 結果。

## 你要求的，一條一條看

| # | 你要求的 | 結果 | 發生了什麼 | 重測 |
|---|---|---|---|---|
| 1 | agy 的說明列出 Carbon、Neon、Helium 為預設選用範圍，並說明各自適用的審查。 | works | 說明寫明高風險用 Carbon、一般用 Neon、小型且低風險用 Helium；涵蓋這段文字的測試通過，它屬於自動測試套件，會在變更被接受前執行，失敗就擋下。 | — |
| 2 | 只讀這份說明的 agent，面對目前的 `agy models` 清單，在高風險、一般、小型審查三種情況下，分別選出 Carbon、Neon、Helium 的名稱。 | works | 三種情況各由一個 agent 試一次，分別選出 `gemini-4-carbon-high`、`gemini-4-neon-high`、`gemini-helium-high`。 | — |
| 3 | 同一個 agent 指定的 effort 與所選名稱內含的 effort 相同。 | works | 所有名稱內含 effort 的選擇都與指定的 effort 相同；只准用 xhigh 的高風險審查沒有對應的 Carbon，agent 停下來回報，沒有亂選。 | — |
| 4 | 使用者明確指定清單上的其他模型時，仍依使用者的指定。 | works | 指定 `gemini-4-hydrogen-high` 和 `gemini-pro-orchestrator` 時都照用；指定與目前 host 同家族的 Claude 模型時，agent 依既有的獨立審查規則拒絕。 | — |

## 對你既有的資料做了什麼 (what this did to data you already had)

Nothing — 沒有動到你既有的資料。這次只改了給 agent 讀的說明、對應的測試，以及版本與更新紀錄。

## I decided for you（替你決定的事）

- **說明只寫系列名稱，不寫完整模型名稱** — 選這個是因為清單更新時不必跟著改說明。若系列改名，說明會過時，要再改一次文字。
- **沒有合適的模型時，回報而不是改用別的系列** — 選這個是為了不讓審查悄悄換成另一個等級。要改的話，調整一句說明即可。
- **以 3.119.0 發布** — 選次版號是因為說明內容有變。改版號只需重新同步版本資訊。
- **說明沒有明講預設排除 Orchestrator** — 主 agent 維持原文，因為測試中沒有 agent 選它。不過三個 agent 都注意到 `gemini-pro-orchestrator-neon` 的名稱也含有 Neon。要明講的話，補一句即可。

沒有被駁回的重要問題。

## 你要我跳過的步驟

Nothing — 沒有跳過任何步驟。

## 我不確定你是否想要的

- 名稱和 effort 是否一致，目前只靠 agent 照說明做；執行審查的程式不會比對。我用 `gemini-4-neon-low` 配 effort high 試過，執行前的檢查沒有擋下。修改程式不在這次範圍內，你接受這個限制嗎？
- 目前 host 是 Gemini 時，說明只要求選獲准家族的模型。測試的 agent 選了 `claude-opus-5-5-high`，並說 Sonnet 也同樣符合。這樣可以嗎？
