# loom-memory 改以 AGENTS.md 為索引，並自動觸發本機記憶盤點與升格提案
originator: kouko
kind: engineering
needs-design: no — 只改 loom-workflow 的 loom-memory skill、腳本、hook 與測試，沒有使用者直接操作的畫面或 CLI 介面
evidence: [docs/loom/intent/2026-12-03-whats-next-authorized-continuation.md]
status: confirmed 2026-12-25
intent_confirmed_sha: 2fa2f186f88a5f5a1e302244407dd7885ff6a434
publication: automatic — authorized 2026-12-25 by kouko

## Problem
現行 `loom-memory` 的實際使用成本與效益失衡：

- `docs/loom/memory/` 已累積 320 個檔案，光 `index.md` 就達 165 KB，規則要求「先讀 `index.md`」反而讓讀取成本過高、實際很少被觸發。
- 本機 Claude Code 私有 memory 累積了 37 個檔案（其中約 1/3 為跨宿主共用 repo 陷阱、1/3 為個人偏好／單機環境、1/3 已過時），Codex 混用內部 SQLite v1/v2，agy 與 OpenCode 無 per-repo memory 目錄。
- 過去的 `memory-mirror-reminder` 只做單次提醒，不會自動盤點、去重並提出可拍板的升格清單，導致 repo 層級教訓持續卡在單一宿主私有目錄。

## Proposed outcome
`loom-memory` 改以 repo 的 `AGENTS.md` 為精簡索引入口、`docs/loom/memory/` 為按主題引用的細節檔案庫，不再強制讀入整份 165 KB `index.md`；並透過輕量 hook 在偵測到未盤點的新增／更新宿主記憶時自動觸發唯讀盤點與升格提案（先支援 Claude Code），經使用者確認後才脫敏寫入 `docs/loom/memory/` 並掛上 `AGENTS.md` 一行連結。

## Acceptance
1. 新增唯讀盤點腳本，能找出本 repo 對應的 Claude Code memory 目錄（`~/.claude/projects/<slug>/memory/*.md`），抽取檔名、首行／frontmatter 摘要與更新時間，並與 `docs/loom/memory/` 及 `AGENTS.md` 比對去重。
2. 透過輕量 hook（不消耗 LLM token 做空轉掃描）在偵測到有未盤點的新增或更新本機記憶檔時（支援數量門檻或冷卻機制避免每回合重複打擾），自動觸發盤點並提示進入「三分類提案（建議進 repo／留在個人本機／疑似過時）」。
3. 未經使用者明確確認勾選前，自動觸發流程**不會**修改或寫入 `docs/loom/memory/`、`AGENTS.md` 或任何 Git 檔案，也不會刪除本機私有 memory；經確認後才會脫敏移除本機路徑與個人資訊並寫入對應 `.md` 與 `AGENTS.md` 連結行。
4. `loom-memory` 指引改以 `AGENTS.md` 精簡索引與按需搜尋（如 `grep` / 單檔讀取）取代強制整份讀取 165 KB `index.md`。
5. `loom-workflow` 既有與新增測試（含盤點腳本、去重、門檻／冷卻、不未確認寫入）全部通過，並依規範同步 patch 版號與發佈中繼資料。

## Constraints
- 第一版盤點腳本支援 **Claude Code**（唯一有穩定 per-repo Markdown 目錄的宿主）；Codex 內部 SQLite v1/v2 與無目錄之 agy / OpenCode 明確列為不強制解析，只誠實揭露限制。
- 單向升格（私有 memory → 人工篩選 → `docs/loom/memory/` + `AGENTS.md`），不做雙向同步。
- 維持 `functional_content_digest` 與 `attestation.json` 保護規則不變，僅修改 `loom-workflow` plugin。

## Out of scope
- 解析 Codex 內部 SQLite `memories_1.sqlite` / `memories_v2_1.sqlite`
- 未經確認自動 commit 私人記憶到 Git repo
- 在本次變更直接搬移既有的 37 個本機檔案（可在功能合併後實際試跑一次驗收）
- 修改 `loom-code` 或 `loom-design`

## Open questions
- none
