# 對話中的檔案連結點擊後在側邊預覽
originator: kouko
kind: product
needs-design: yes — 新增使用者看得到、會點擊的側邊預覽面板與回覆下方連結列，沒有 DESIGN.md 或 ui-flows 涵蓋這個介面
status: confirmed 2026-12-04
intent_confirmed_sha: 2915f192dbde18b8c8a819dd94e5c10df2d3df2c
publication: automatic — authorized 2026-12-04 by kouko

## Problem
在 Claude Code 對話裡，Claude 的回覆常常提到檔案（交付的文件、改過的程式、帶行號的引用）。使用者想看內容時，只能離開對話去別的編輯器或檔案總管找到那個檔案再打開，或請 Claude 把內容貼出來。這打斷閱讀、也看不到與回覆並排的內容；想看某個檔案改了什麼，也得另外下 git 指令。

## Proposed outcome
在 Claude Code（終端全螢幕模式與桌面版）裡，回覆中提到的檔案可以直接點開，在對話旁邊預覽內容：Markdown 以易讀的排版呈現，程式碼可以看內容，也可以切換成左右並排的差異檢視，比對基準可在兩種之間切換（尚未 commit 的改動、目前 branch 相對 main 的改動）。

## Acceptance
1. Claude 回覆中以下四種寫法提到、且實際存在的檔案，都會在該則回覆下方出現可點的連結：Markdown 連結、帶行號的路徑（`a.ts:12`、`a.ts#L12-L20`）、反引號標起來的路徑、句子中直接寫的路徑；絕對路徑與相對路徑都適用。
2. 在終端全螢幕模式下單擊其中一個連結，對話旁邊會出現該檔案的預覽；有行號時預覽停在那一行。
3. 在桌面版點擊同樣的連結，也會打開該檔案的預覽；兩者來自同一份 mod。
4. Markdown 檔的預覽以排版後的樣式呈現（標題、清單、表格、程式碼區塊），不是原始文字。
5. 程式碼檔的預覽可切換成左右並排的差異檢視，比對基準可在兩種之間切換：（A）尚未 commit 的改動、（B）目前 branch 相對 main 的改動；沒有差異時清楚顯示「沒有改動」。
6. 回覆中提到但不存在的路徑，不會出現連結。
7. 不是文字檔的檔案（例如圖片、PDF）點開時，預覽顯示無法預覽的說明，而不是亂碼。

## Constraints
- user-decided — 只做 Claude Code；Codex、OpenCode、Antigravity 不在這次範圍（2026-12-04）。
- user-decided — 終端機只支援全螢幕模式下單擊；一般模式不另外提供開啟方式（2026-12-04）。
- user-decided — 開發與發佈都在 loom-plugins repo，做成獨立的第四個 plugin，不放進 loom-workflow；PRINCIPLES.md 的固定選擇同步修改（2026-12-04）。
- 只讀取檔案與 git 資訊；不修改使用者的檔案，不把內容送出本機（PRINCIPLES.md non-negotiable 5）。

## Value case
- 受益者：在 Claude Code 全螢幕模式下閱讀 Claude 交付成果的使用者（目前是 kouko 本人）。
- 為何現在：loom 每次交付都附文件路徑，閱讀時切換視窗的成本每天都在發生。
- 既有替代：data-goblin/claude-code-filetree 已有類似功能，但只認帶行號的路徑、附帶檔案樹與每次送出訊息自動附加選取檔案等不需要的行為，且沒有差異檢視。
- 排擠：這段時間不做其他 loom 改善。
- GO — 痛點每天發生、替代方案不符需求；弱項是目前只有一位使用者。

## Out of scope
- Codex、OpenCode、Antigravity 的版本。
- 終端一般模式（非全螢幕）的預覽開啟方式。
- 圖片、PDF、Word 等非文字檔的內容預覽。
- 檔案樹、在預覽中編輯檔案、自動把檔案內容附加到送出的訊息。
- VS Code 擴充與手機版介面。
- 「本次對話中 Claude 改過的部分」這種比對基準（使用後若常分不出哪些是 Claude 改的再考慮）。

## Open questions
- none
