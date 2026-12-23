# 檔案預覽捲動時，上方的切換選項固定不動
originator: kouko
kind: product
needs-design: yes — 改變預覽面板的捲動畫面；既有 spec 沒有涵蓋捲動時哪些部分固定
evidence: [docs/loom/2026-12-23-fix-file-preview-text-and-paths/spec.md, docs/loom/2026-12-04-file-preview-pane-mod/spec.md]
status: confirmed 2026-12-23
intent_confirmed_sha: c86e82b2eab70793d818ef61ad43515d302e9ef1
publication: automatic — authorized 2026-12-23 by kouko

## Problem
在 Claude Code 裡用檔案預覽讀長檔案的人，一往下捲，面板最上方切換內容與差異的選項就跟著捲走。想換一種畫面看，得先捲回最上方。

## Proposed outcome
在終端機版裡，不管捲到哪裡，切換選項都看得到，也都能直接點。

## Acceptance
1. 終端機版裡，檔案內容或差異比面板長時，捲到任何位置，三個切換選項都留在面板最上方，而且可以點。
2. 點有行號的路徑時，面板仍然停在那一行，那一行看得到，沒有被切換選項蓋住。
3. 桌面版的預覽，以及不支援固定顯示的舊版 Claude Code，仍然可以照原本的方式打開和捲動預覽。

## Constraints
- 桌面版的 Claude Code 目前不支援只捲動面板的一部分，所以固定顯示只在終端機版生效。
- 只讀取檔案與 git 資訊，不修改使用者的檔案，也不改變 git 的狀態。
- 不新增按鈕或設定。

## Value case
- 受益者：在 Claude Code 終端機版裡預覽檔案的使用者（目前是 kouko 本人）。
- 為何現在：使用者剛更新後實際使用時遇到，每次讀長檔案都會發生。
- 既有替代：先捲回最上方再切換。
- 排擠：目前沒有其他進行中的工作。
- GO — 每次讀長檔案都會遇到，改動範圍小。

## Out of scope
- 桌面版的固定顯示。
- 切換選項的文字、樣式與數量。

## Open questions
- none
