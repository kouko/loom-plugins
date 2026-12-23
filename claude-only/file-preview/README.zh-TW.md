# file-preview

[Loom](https://github.com/kouko/loom-plugins/blob/main/README.md)

Read this in: [English](README.md) | [日本語](README.ja.md) | **繁體中文**

> Claude Code 的 mod：Claude 回覆內文與檔案工具列中的檔案路徑可以點擊，點一下就在對話旁邊預覽該檔案。

**Version**：0.2.5 ・ **Repository**：[kouko/loom-plugins](https://github.com/kouko/loom-plugins) ・ **License**：MIT

## 功能

- 回覆內文中寫到且實際存在的檔案路徑，會在原處變成連結（回覆下方不再另列連結）：Markdown 連結、帶行號的路徑（`a.ts:12`、`a.ts#L12-L20`）、反引號裡只有路徑的寫法、句子中直接寫的路徑，絕對路徑、相對路徑與 `~/` 開頭的路徑都適用。連結的路徑含空格（用角括號包住或寫成 `%20`）或以 `file://` 開頭時也能打開。不存在的路徑不會出現連結。
- 指令、行內程式碼與程式碼區塊會和 Claude 寫的完全相同，所以裡面的路徑不能點擊；行內程式碼只有一個路徑時例外，可以點擊。寫在 `<details>` 或 `<div>` 等 HTML 標籤內、沒有加反引號的指令，仍可能被插入連結文字。
- 已完成的 Read、Write、Edit、MultiEdit、NotebookEdit 工具列（例如 `Write(src/a.ts)`）中的路徑也是連結，會打開這個預覽，而不是 Claude Code 內建的檢視器。
- 點擊連結會在對話旁邊以主機允許的最大寬度打開預覽；有行號時預覽停在那一行。預覽中的文字為英文。
- Markdown 檔以排版後的樣式呈現（標題、清單、表格、程式碼區塊）；其他文字檔以程式碼呈現。
- 程式碼檔可切換成左右並排的差異檢視，比對基準可選「尚未 commit 的改動」或「目前 branch 相對 `main` 的改動」（也包含尚未 commit 的改動）；沒有差異時會清楚顯示。還沒加入 git 的檔案，在兩種差異檢視中每一行都顯示為新增。面板放不下的長差異會顯示開頭和 `File truncated`。
- 在終端機中，切換內容與兩種差異的按鈕在捲動時會一直顯示在面板最上方；按下按鈕會從該畫面的開頭顯示。在桌面版，以及不支援只捲動面板一部分的 Claude Code 版本中，按鈕會跟著內容一起捲動。
- 不是文字檔的檔案（例如圖片、PDF）顯示無法預覽的說明，而不是亂碼。

只讀取檔案與 git 資訊；不修改任何檔案，也不把內容送出本機。

## 需求

- Claude Code 2.1.337 以上。
- 終端機全螢幕模式，或 Claude Code 桌面版。一般終端模式下不處理點擊。
- 只支援 Claude Code；沒有 Codex、OpenCode、Antigravity CLI 版本。

### Claude Code 不認得的終端機（herdr）

Claude Code 只在它認得的終端機中啟用可點擊的連結。在 herdr 或其他它不認得的終端機裡，回覆中的路徑會顯示成 `path (url)`，點擊路徑不會打開預覽。請在啟動 Claude Code 之前設定 `FORCE_HYPERLINK=1`（建議只在該終端機設定），路徑就會變成一般可點擊的連結並打開預覽。zsh 寫法：

```zsh
if [[ ${TERM_PROGRAM:-} == herdr ]]; then
  export FORCE_HYPERLINK=1
fi
```

## 安裝

```sh
claude plugin marketplace add https://github.com/kouko/loom-plugins.git
claude plugin install file-preview@loom
```

## 致謝

參考了 [data-goblin/claude-code-filetree](https://github.com/data-goblin/claude-code-filetree)（MIT）。
