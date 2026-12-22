# Accept Chinese and Japanese principles — acceptance test evidence

Tried on 2026-12-22, in a clean copy of the project at fa77c2e3e11322e2f604207c883701409ba85446.
The first run was at 840d3f7259e1eb26e8468901f12ae38ae3d5a29d; the re-run is described in the last section.

## Setup
- Two fresh clones: `new` at the commit above, `base` at 8b9f4e31a. `git status --porcelain` in `new` was empty after all runs.
- Each case is a throwaway git repository with a confirmed `kind: product` intent and a `PRINCIPLES.md` with all five sections, signed `ratified-by: 林小滿 2026-12-20` unless stated. The items were written for this test.
- Gate: `<clone>/loom-code/scripts/loom-python --repair standing docs/loom/intent/2026-12-22-export.md`
- Author: `python3 <clone>/loom-design/scripts/principles/validate_principles_output.py PRINCIPLES.md`
- Below, "reject" is exit 1 and "pass" is exit 0. Where one verdict is given for a version, gate and author returned the same one.

## 1. 產品原則有三條以上完整、彼此不同的中文句子，並且已經簽名確認時，產品變更可以通過產品原則檢查。
- How I tried it: `就算手機斷線，帳目也要先存下來`, `刪除帳目之前一定讓人反悔`, `使用者隨時能把全部帳目帶走`; then only the first two; then all three unsigned; then all three with `ratified-by: 待確認`.
- What came back: three items: base reject `(found 0)`, new pass. Two items: reject on both. Unsigned: new gate reject, `PRINCIPLES.md carries no ratified-by: <name> <date> line`; new author pass, because an unsigned draft is valid there by design. Placeholder signature: new reject on both sides.
- Evidence: captured gate output, base then new:
  - `BLOCK standing.product-principles-reject: PRINCIPLES.md has no ## Non-negotiables section carrying at least 3 list items that are each at least 3 words long and distinct from one another (found 0), so it was never ratified.`
  - exit 0, only the DESIGN.md/ARCHITECTURE.md warnings.

## 2. 同樣的情況用日文寫，也可以通過。
- How I tried it: `通信が切れても入力した内容を失わない`, `削除した記録は三十日間もとに戻せる`, `利用者の記録を広告に使わない`; then only the first two; then the three as `-` bullets.
- What came back: three items: base reject, new pass, numbered or bulleted. Two items: reject.
- Evidence: cases `ja-three`, `ja-two-only`, `x-dash-bullets`.

## 3. 一條原則混用中文或日文與英文、數字時，也能正確判斷內容是否足夠。
| Items | base | new |
|---|---|---|
| `2 秒內顯示 Dashboard 首頁`, `匯出 PDF 時保留原本欄位`, `登入支援 Google 與 Apple 帳號` | pass | pass |
| `起動は 2 秒以内に終える`, `CSV でいつでも書き出せる`, `Slack 連携がなくても使える` | reject | pass |
| one Chinese, one Japanese, one English sentence | reject | pass |
| two valid Chinese sentences and `支援PDF` | reject | reject |
| two valid Japanese sentences and `API対応` | reject | reject |
| `超快 App`, `UI 好看`, `AI 優先` | reject | reject |

## 4. 四個字以內的中文或日文口號（例如「快速」、「簡單好用」）不算一條原則；只有這類口號時仍然會被退回。
| Items | base | new |
|---|---|---|
| `帳目不遺失`, `刪除可復原`, `資料可帶走` (five characters) | reject | pass |
| `広告は不要`, `必ず戻せる`, `記録を守る` (five characters) | reject | pass |
| `帳目安全`, `刪除可逆`, `資料自主` (four characters) | reject | reject |
| `すぐ使う`, `広告なし`, `いつでも` (four characters) | reject | reject |
| `快速`, `簡單好用`, `安心` | reject | reject |
| two valid sentences and `簡單好用` | reject | reject |
| `「帳目」，安全！`, `**刪除可逆**。`, `資料…自主？` | reject | reject |

New rejection text, gate: `... at least 3 list items that are each at least 3 words long (at least 5 characters in Chinese or Japanese) and distinct from one another (found 0), so it was never ratified.` The author command states the same minimum and also lists the accepted list markers. Neither names the items that were not counted.

## 5. 重複的中文或日文原則只算一條，只差標點符號也算重複。
| Items | base | new |
|---|---|---|
| one Chinese sentence three times | reject | reject |
| `刪除帳目之前，一定讓人反悔`, `刪除帳目之前一定讓人反悔。`, `「刪除帳目之前」一定讓人反悔！` | reject | reject |
| `記録は、いつでも書き出せる`, `記録はいつでも書き出せる。`, `記録は・いつでも書き出せる！` | reject, found 0 | reject, found 1 |
| `匯出 PDF 時保留原本欄位` with different spacing, punctuation and full-width letters | reject | reject |
| a sentence, the same with `。`, and one other | reject | reject |
| a sentence, the same with `。`, and two others | reject | pass |

## 6. 用英文寫的產品原則，通過或退回的結果和修改前相同。
- How I tried it: 11 English files through both commands on both versions: three sentences, two sentences, two-word slogans, exactly three words, duplicates by punctuation and case, hyphens, underscores, accents, numbers, curly quotes, no items.
- What came back: the same verdict on base and new for all 11: five pass, six reject.
- Also: 20,000 random English files (words, numbers, accents, underscores, symbols, emoji; seed 20261222) through the counting function of the base and new author command: `{'same': 20000, 'pass': 9027, 'reject': 10973, 'different': 0}`. The gate's copy was not part of this random run.

## 7. loom-design 和 loom-code 對同一份產品原則的內容是否足夠，判斷結果一致。
- How I tried it: compared the new gate with the new author command on all 34 signed cases of lines 1 to 6.
- What came back: 34 of 34 agree.
- Named tests: `loom-design/tests/principles`, run alone in the clean copy: `71 passed` on both runs. The complete package suite was not run here; its command is `python scripts/run_package_tests.py --loom-family -q`.

## Notes, not failures
- `intake write-plan` does not check the principles. In a repository with an origin it exits 0 on base and new alike, also for four-character slogans and for an unsigned file. The `standing` command is the one that blocks. At the first run the plan said the check also serves write-plan intake; fa77c2e3e corrected that sentence, and it now matches what was observed.
- Hand-spaced short items: `要 快 速`, `不 要 註冊`, `可 帶 走` and `帳目 很 安全`, `刪除 可 逆`, `資料 自 主` passed on base and are rejected on new. Hand-spaced items of five or more characters pass on both, for example `帳 目 不 遺 失`, `通信 なしで 使える`.
- `3.5秒` as the third item: rejected on base, passes on new.
- `好用™` as the third item: rejected on both.
- Same before and after: a heading with full-width parentheses, `## Non-negotiables（依重要性排序）`, is accepted by the gate but reported as a missing section by the author command. This concerns the heading, not whether the content is sufficient.
- Same before and after: items marked `1、` or `・` are not list items for either command. The author message names the accepted markers; the gate message does not.

## Re-run on 2026-12-22, at fa77c2e3e11322e2f604207c883701409ba85446
- Why: the plan sentence above was corrected after the first run. Apart from this report and its evidence, `git diff 840d3f725 fa77c2e3e` shows only that one line of the plan.
- How: fresh clones of the new commit and of base 8b9f4e31a, new throwaway repositories, and every case, command and note above run again.
- 1 to 6: re-tested — all 34 signed cases gave the same verdicts as in the first run, on gate and author command, base and new. The random English comparison again returned `{'same': 20000, 'pass': 9027, 'reject': 10973, 'different': 0}`.
- 7: re-tested — gate and author command agree on 34 of 34; `loom-design/tests/principles` alone: `71 passed in 3.98s`.
- Notes: the intake, hand-spaced, `3.5秒`, `好用™`, heading and list-marker cases came back unchanged. The new clone was still clean afterwards.
