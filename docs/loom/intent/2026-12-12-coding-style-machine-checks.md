# coding-style：自我檢查寫出要跑的機器檢查
originator: kouko
kind: engineering
needs-design: no — changes the coding-style SKILL.md self-check text only; no user-facing CLI, API or UI surface
evidence: [loom-code/skills/coding-style/SKILL.md, loom-code/skills/coding-style/scripts/checker_minimal.py]
status: confirmed 2026-12-12
intent_confirmed_sha: 3e87fe7d2e60ab38724162d9ee7ac462baaacc25
publication: automatic — authorized 2026-12-12 by kouko

## Problem
2026-12-12 實測 coding-style skill（全新 agent 照 skill 寫一段 Python）時發現：SKILL.md 的 Self-check 只要求「讀一遍」，沒有寫出要實際跑哪些指令——既沒寫要跑該語言 formatter 的檢查模式，也沒寫要跑 skill 自帶的註解檢查。照 skill 做的 agent 因此不一定會用現有的機器檢查驗證自己的輸出，只能靠自律。

## Proposed outcome
SKILL.md 的 Self-check 明確寫出要跑的機器檢查步驟：先跑該語言 formatter 的檢查模式，再跑 skill 自帶的註解檢查；需要判斷語意的部分（例如 docstring 有沒有說到意義）仍由文字規則和 reviewer 負責。

## Acceptance
1. SKILL.md 的 Self-check 段落寫出具體的機器檢查指令：先跑 formatter 的檢查模式，再跑 skill 自帶的註解檢查。
2. 一個只讀 SKILL.md、沒有其他提示的全新 agent，寫完一段 Python 後會照 Self-check 實際跑出這兩步，並回報結果。

## Constraints
- 不新增任何檢查腳本或檢查規則；只改 Self-check 文字。
- skill 資料夾維持扁平（subfolder 內不可再開 subfolder）。

## Out of scope
- docstring 字詞檢查（判斷 docstring 是否只重述函式名稱與參數）：業界沒有主流工具做換句話說的重述判斷，字詞比對會漏抓，被誤擋時 agent 傾向換字繞過而非寫得更好；docstring 品質維持由文字規則與 reviewer 判斷。
- 行內註解「是否重述程式碼」的判斷改良：實測查證含 because／since／to avoid 的理由註解不會被誤判，此漏洞不成立。
- 把現有註解檢查改成「只提示、不擋」。
- 把檢查接進 CI 或 hook 強制執行。

## Open questions
- none
