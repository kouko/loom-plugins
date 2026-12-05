# file-preview

[Loom](https://github.com/kouko/loom-plugins/blob/main/README.md)

Read this in: [English](README.md) | [日本語](README.ja.md) | **繁體中文**

> Claude Code 的 mod：Claude 回覆中提到的檔案會在回覆下方列成連結，點一下就在對話旁邊預覽該檔案。

**Version**：0.1.0 ・ **Repository**：[kouko/loom-plugins](https://github.com/kouko/loom-plugins) ・ **License**：MIT

## 功能

- 每則回覆下方會列出一行連結，對應回覆中提到且實際存在的檔案：Markdown 連結、帶行號的路徑（`a.ts:12`、`a.ts#L12-L20`）、反引號標起來的路徑、句子中直接寫的路徑，絕對路徑與相對路徑都適用。不存在的路徑不會出現連結。
- 點擊連結會在對話旁邊打開預覽；有行號時預覽停在那一行。
- Markdown 檔以排版後的樣式呈現（標題、清單、表格、程式碼區塊）；其他文字檔以程式碼呈現。
- 程式碼檔可切換成左右並排的差異檢視，比對基準可選「尚未 commit 的改動」或「目前 branch 相對 `main` 的改動」（也包含尚未 commit 的改動）；沒有差異時會清楚顯示。
- 不是文字檔的檔案（例如圖片、PDF）顯示無法預覽的說明，而不是亂碼。

只讀取檔案與 git 資訊；不修改任何檔案，也不把內容送出本機。

## 需求

- Claude Code 2.1.336 以上。
- 終端機全螢幕模式，或 Claude Code 桌面版。一般終端模式下不處理點擊。
- 只支援 Claude Code；沒有 Codex、OpenCode、Antigravity CLI 版本。

## 安裝

```sh
claude plugin marketplace add https://github.com/kouko/loom-plugins.git
claude plugin install file-preview@loom
```

## 致謝

參考了 [data-goblin/claude-code-filetree](https://github.com/data-goblin/claude-code-filetree)（MIT）。
