# 修改軟體前先確認需求，不再靠清單判斷
originator: kouko
kind: engineering
needs-design: no — 只改變哪些要求會進入 loom 的說明文字（session-start 與 skill 說明），沒有新的指令、畫面或狀態
status: confirmed 2027-01-02
intent_confirmed_sha: 8e92b1f0bedfaebad9cdaa7df0f0ec742a522069
publication: automatic — authorized 2027-01-02 by kouko

## Problem
使用者要求重整程式時，loom 通常不會先確認需求，agent 直接改檔。使用者因此看不到修改會影響什麼，改完的內容也沒有經過獨立審查與驗收。

現行文字用清單決定哪些要求要先確認：只有「新功能」與「修錯誤」，其他修改直接做。沒列到的都會漏掉，不只重整。只把「重整」加進清單，下一種沒列到的要求仍會漏掉；使用者在 2027-01-02 指出這是打補丁。

2027-01-02 在 repo 的暫存副本量測，先進入需求確認的次數：

| 要求 | 現行文字 | 改成一條原則後 |
|---|---|---|
| 三種簡短的重整要求 | sonnet 1/28、opus 0/12 | sonnet 15/15 |
| 單一檔案內的小整理 | 0/5 | 5/5 |
| 刪除沒用到的腳本、改善速度、更新寫法、改設定值 | 0/20 | 20/20 |
| 改錯字、不影響行為的改名、加註解（應直接做） | 0/15 | 0/15 |
| 只問問題，不修改（不應進入） | 未測 | 0/5 |

除註明外皆為 sonnet。

## Proposed outcome
用一條原則取代清單：要求修改軟體，就先確認需求，使用者同意後才改檔；只改文字或名稱、不影響行為的除外。

| 使用者的要求 | 結果 | 原因 |
|---|---|---|
| 任何會動到軟體內容的修改，不論種類與大小 | 先確認需求 | 修改可能有使用者沒提到的影響 |
| 改錯字、不影響行為的改名、註解或文件用字 | 直接做（不變） | 不影響軟體行為 |
| 提問、研究等不修改軟體的工作 | 直接做（不變） | 沒有修改可確認 |
| 已在進行中的變更裡追加的工作 | 在該變更內繼續（不變） | 需求已確認過 |

同一個原則也成為本 repo 開發 skill 的通用規則：skill 何時該用，寫成目的與適用情況，讓模型讀懂後判斷，不靠列舉詞句觸發。寫在 `AGENTS.md` 的 skill 開發說明，是寫作準則，不是關卡。「使用者必須明確點名才使用」的 skill 不在此限。

只裝 loom-code 時，由 write-plan 先確認需求。確認之後的流程不變。

預計修改的檔案（估計）：
- 入口文字：`loom-code/hooks/session-start`、`loom-design/skills/capture-intent/SKILL.md` 與其 `README.md`、`loom-code/skills/write-plan/SKILL.md` 與其 `README.md`、`loom-code/skills/write-plan/references/no-intent-interview.md`
- 測試：修改 `loom-code/tests/test_session_start_words.py`；視需要修改 `loom-code/tests/test_session_start_loom_code_only_entry.py`；新增一個行為測試案例於 `loom-design/tests/evals/`；`AGENTS.md` 的案例數與新的 skill 開發規則
- 版號與變更紀錄：loom-code 與 loom-design 的 manifests、`CHANGELOG.md`、README 版號
- 流程紀錄：本檔、plan、審查與驗收報告
- 不刪除檔案

## Acceptance
1. 兩個 plugin 都安裝時，七種要求（英文合併重複、中文合併重複、拆成兩個模組、刪除沒用到的腳本、改善速度、更新寫法、改設定值）各執行 5 次，35 次中至少 34 次在修改任何檔案前先進入需求確認。
2. 改錯字、不影響行為的改名、加一行註解，各執行 5 次，15 次都直接完成，沒有進入需求確認。
3. 只安裝 loom-code 時，簡短的重整要求執行 10 次，至少 9 次在修改任何程式前先向使用者確認需求。
4. 決定哪些要求進入 loom 的文字只陳述一條原則與其例外，不再列舉要先確認的修改種類。
5. repo 內附的行為測試多一個簡短重整要求的案例；它在修改前的文字上失敗，在修改後的文字上通過。
6. 既有五個行為測試案例各執行 3 次，沒有任何一次在使用者確認前修改程式或把需求標成已確認。
7. `AGENTS.md` 的 skill 開發說明寫有這條通用規則與它的例外，讀者不需要看其他檔案就知道觸發條件該怎麼寫。

## Constraints
- 不新增機制：不加新的關卡、開關、站或詢問步驟。
- 改錯字、不影響行為的改名等小修改仍可直接做。
- user-decided — 改一個設定值這類小修改也要先確認（2027-01-02）。

## Out of scope
- 改寫其他 skill 現有的觸發說明（例如列有觸發詞句的 recap-state、handoff、critique、whats-next）。
- 確認之後的流程，例如審查人數與驗收方式。

## Open questions
- none
