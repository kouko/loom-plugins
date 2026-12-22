# 檔案預覽 plugin 只提供給 Claude Code — 我試了什麼、結果如何

Tried on 2026-12-22, in a clean copy of the project at 8a39d88200aa135f1f2ddf2f8b6cc022a8ab0b21. 每一條怎麼試、得到什麼結果：`docs/loom/2026-12-22-hide-file-preview-from-other-agents/evidence/acceptance-test-evidence.md`。

這是重測：你接受上一份報告後，主線的新內容併了進來，三個共用 plugin 都有新版本，所以五條全部重新試過。結論都和上次相同，沒有任何一條變差。

因為這個變更還沒合併到主線，我用本機的 git repo 代替 GitHub，Claude Code 和 Codex 照 README 的網址加入 marketplace；真正的 GitHub 尚未試過。

## 你要求的事，逐條確認

| # | 你要求的 | 結果 | 實際情況 | 重測 |
|---|---|---|---|---|
| 1 | 在全新的 Codex 設定中加入 loom marketplace，plugin 清單只有 `loom-code`、`loom-design`、`loom-workflow`，且無法從該 marketplace 安裝 `file-preview`。 | works | 清單只有這三個，也都裝得起來；安裝 `file-preview` 時，Codex 回覆找不到這個 plugin。 | re-tested |
| 2 | 在全新的 Antigravity CLI 設定中以整個 repo 安裝，只會裝入上述三個 plugin。 | works | 用本機資料夾和用網址安裝都只裝入這三個；同樣的做法在變更前會裝入四個。 | re-tested |
| 3 | 在全新的 Claude Code 設定中，四個 plugin 都能從 loom marketplace 看到並安裝，`file-preview` 能正常載入。 | works | 四個都看得到、裝得起來，Claude Code 啟動時也成功載入 `file-preview`；測試環境沒有登入，所以點擊開啟預覽只由 plugin 自己的 30 項測試確認（全部通過），我沒有在真實對話中點開。 | re-tested |
| 4 | 已安裝舊版 `file-preview` 的 Claude Code 使用者，以原本的更新方式就能取得新版，不必移除重裝。 | works | 先更新 marketplace、再更新 plugin，就從 0.2.1 升到 0.2.2，重新啟動後生效；只做第一步時，舊版仍保持啟用，也能正常載入。 | re-tested |
| 5 | 日後 Claude Code 清單與 Codex 清單的共用 plugin 不一致，或 Claude Code 專用 plugin 又會被其他 agent 取得時，自動測試會失敗。 | works | 我在副本上故意弄壞 10 種情況，相關測試每次都失敗，沒弄壞時則全部通過；這些測試也包含在完整的自動測試中，變更被接受前會執行，失敗就會擋下。 | re-tested |

## 對你既有的資料做了什麼

這個變更不會刪除或改寫你電腦上的檔案。Claude Code 使用者更新後會換成新版，預覽功能的程式沒有改動。

已經在 Codex 或 Antigravity 裝了 `file-preview` 的人，那一份會留著，不會自動移除。在 Codex 更新 marketplace 後，它會從清單消失，但設定裡仍是啟用；上一次測試時，我試過用 Codex 的移除指令，仍然可以移除；這次沒有重試這一項。

## 我替你決定的事

- **Codex 的清單用手寫** — 我選擇直接寫一份只有三個 plugin 的清單，並用測試檢查它和 Claude Code 的清單一致，因為這份資料很少變動，不值得另外寫產生程式。日後新增共用 plugin 時，兩份清單都要改；想改成自動產生，需要補一小段程式。
- **把 `file-preview` 移到專放 Claude Code 專用 plugin 的資料夾** — 我選擇搬移，而不是只在說明文件請人逐一安裝，因為 Antigravity 以整個 repo 安裝時不看任何清單，文件擋不住。日後要搬回去，得連同清單、測試和文件一起改，Antigravity 也會再次裝入它。
- **`file-preview` 版號升為 0.2.2** — 雖然功能沒變，我仍升了版號，因為 Claude Code 只有在版號改變時才會抓新版。這個版號發布後就不能再拿來用。

沒有任何重要的審查意見被駁回。

## 你要我跳過的步驟

沒有，所有步驟都沒有跳過。

## 我不確定你是否想要的事

沒有待你決定的問題。提醒一件你已決定的事：你自己 Antigravity 裡的 `file-preview` 目前還在，會等這個變更合併後再移除，因為在那之前你的更新程式會把它裝回來。
