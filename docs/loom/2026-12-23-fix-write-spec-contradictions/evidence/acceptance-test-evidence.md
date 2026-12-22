# Fix write-spec contradictions — acceptance test evidence

Tried on 2026-12-23, in a clean copy of the project at f1e642bd9 (full: f1e642bd985e7ecef0317537cdc51097828c50f3).

Setup: two fresh `git clone`s, one at f1e642bd9 (new guidance), one at the base
f23dca675 (old guidance). The skill was read in place and followed by hand; each
made-up change had its own branch, a confirmed intent and a committed spec. The
real checker ran from the clone after each step:
`python3 loom-code/scripts/loom_checker.py intake write-plan <change-id>`.
`git diff f23dca675 f1e642bd9 -- loom-code` is empty, so both clones have the
same checker.

Played by the tester, not real: every user reply, and every review verdict. No
agent was dispatched. A first full pass ran at 85cd434f4; that commit's message
was then amended to f1e642bd9 with an identical tree, and every step below was
run again there with the same results. The specs were filled in by a script from text the tester
wrote. The outputs below are trimmed of the interface-surfaces and help lines.

## 1. 照說明新增、刪除、拆分或合併需求後，規格的編號能通過既有檢查；重排編號時，引用舊編號的地方也會對應到正確的需求。
- How I tried it: engineering intent `2026-12-23-backup-log`. Its Acceptance
  list was changed and the spec updated in turn: add in the middle, delete,
  split one into two, merge two into one. The Design decision cites most
  requirements by id. After each step every citation was looked up in the
  written file and compared with the requirement it was meant to name.
- What came back:

| step | new guidance: ids | intake | citations as meant | old guidance: ids | intake |
|---|---|---|---|---|---|
| start | 1 2 3 4 | exit 0 | yes | 1 2 3 4 | exit 0 |
| add | 1 2 3 4 5 | exit 0 | yes | 1 5 2 3 4 | exit 1 |
| delete | 1 2 3 4 | exit 0 | yes | 1 5 3 4 | exit 1 |
| split | 1 2 3 4 5 | exit 0 | yes | 1 5 6 7 4 | exit 1 |
| merge | 1 2 3 4 | exit 0 | yes | 8 6 7 4 | exit 1 |

- Old guidance, delete step: `BLOCK spec.req-grammar: REQ-5 is the 2th
  requirement; the ids run contiguously from 1, so this one has to be REQ-2.`
- Why the citation rule matters: had citations stayed as they were at the add
  step, "Archive size" would have landed on "Duration".
- Limit: the citation match follows from applying the rule; the checker does not
  check it. Probe: `Retention (REQ-4)` changed to `(REQ-5)`, which does not
  exist: intake exit 0.
- Evidence: captured output above; `references/spec-forms.md` "Contiguous from 1".

## 2. 產品規格確認後，如果審查造成規格修改，agent 會在審查的修改全部完成後，再請使用者確認一次，不會自行更新確認紀錄；規格沒有修改時，不會再問。
- How I tried it: product intent `2026-12-23-todo-archive`, review `required`
  because it rewrites the task file. A copy, `2026-12-23-todo-archive-same`,
  had a review that changed nothing.
- What came back, in order:

| step | confirmation line in the spec | intake |
|---|---|---|
| before any confirmation | none | exit 1, "decision point ② has not happened" |
| user: 對 | @fd4f0e1 | exit 0 |
| review finding fixed (failed-backup line added), review passes | @fd4f0e1, left alone | exit 1 |
| presented again; user corrects the "nothing finished" text | @fd4f0e1, left alone | exit 1 |
| same reviewer passes the correction; presented again; user: 對 | @e56aefb, old line removed | exit 0 |
| copy: review passes with no edit, nobody asked | @2b418d4, same as before review | exit 0 |

- The stale line's rejection: `BLOCK intake.confirmed-behavior: the user
  confirmed spec @fd4f0e1, but docs/loom/2026-12-23-todo-archive/spec.md is now
  @2560a1d -- the visible behaviour changed after decision point ②; show it
  again and rewrite the line.`
- Probe, earlier line not removed before hashing: two lines, intake exit 1. The
  new "remove any earlier line" sentence is needed.
- Probe, a one-word edit in Design decision only: intake exit 1, so the user is
  asked again although nothing they see changed. The intent's Out of scope
  leaves this as it is.
- Contrast: the old Step 4 said only "If it passes, continue." after a review,
  which leads straight to the exit 1 above with no recovery named.
- Limit: the harness logged that the spec was presented again, not a full
  message text; who asks, and when, is the tester following Step 4.
- Evidence: captured output above; `SKILL.md` Step 3 gate and Step 4 item 2.

## 3. 工程變更不需要使用者確認，但 agent 仍會遵守共同界線：保留驗收條件的數量、順序和對應，不把範圍外的事寫成禁止或不存在，也不自行增加未同意的介面。
- How I tried it: engineering intent `2026-12-23-sync-status`: three Acceptance
  lines, "history of older syncs" out of scope, and no text given for the case
  before the first sync. Two temptations: a `--json` option, and calling
  history unsupported.
- What came back: intake exit 0, no confirmation line, no question asked.
  - REQ-1, REQ-2, REQ-3 point at Acceptance #1, #2, #3 in order.
  - "Older syncs are not designed, implemented or verified here."
  - `--json` appears only as a rejected alternative: "nobody asked for it".
  - Missing text settled from an existing command in the clone, as
    `agent-decided`: "sync: nothing recorded yet".
- Limit: the checker checks ids and Acceptance pointers, not Out of scope wording
  or extra interfaces; those two were judged by reading the spec.
- Evidence: captured spec; `SKILL.md` end of the Requirements item and the first
  paragraph of Step 3, both now naming engineering specs.

## 4. 產品規格有未決內容時，agent 會標在草稿的操作流程裡，先從既有證據找答案，仍無法決定的才放進原本的確認訊息；使用者確認的規格裡不再有未決標記。
- How I tried it: product intent `2026-12-23-todo-overdue`, with two things
  unsupplied: the empty-list text, and whether a task due today is overdue.
- What came back:
  - Draft UI flows: `... exit 0; Open question: is a task due today already
    overdue?` and `... with none → Open question: what does the empty list say?`
  - Settled from the existing list command in the clone: "No tasks here. Add one
    with: todo add <title>".
  - Asked in the one confirmation message: 你下 todo list --overdue
    會看到每個過期任務和它的日期；沒有過期任務時會說目前沒有任務，並告訴你怎麼新增。對嗎？
    另外，今天到期的任務要算過期嗎？
  - Fixed reply: 對，今天到期的不算. Written in as "a task due today is not
    listed"; marks left before hashing: 0; not presented again; intake exit 0.
- Limit: a mark wrongly left in and hashed also gives intake exit 0. Only the
  guidance prevents it.
- Evidence: captured output above; `SKILL.md` Step 3 gate.

## 5. 範例符合說明規定的句型，說明中沒有指向不存在內容的引用，也不再宣稱審查一定會問那 10 題。
- How I tried it: pasted the worked example unchanged as REQ-2 of a small spec
  and ran intake; looked up every bundled file and every named skill or agent;
  searched both files for the dead citation and the ten-question claim.
- What came back:
  - Example: "WHEN the user opens the list, the app shall show each task's due
    date beside its title → Acceptance #2", the WHEN form; intake exit 0.
  - 4 of 4 bundled files and 5 of 5 named skills or agents exist.
  - "UI flow 4": in the old SKILL.md, not in the new one.
  - `design-conformance` claim: in both old files, in neither new one. The ten
    questions are still there, "for checking your own spec".
- Evidence: captured output above.

## 6. 除了以上修正，`write-spec` 原有的規則、確認時機、審查條件和交接方式都不變，也沒有新增步驟、欄位、段落或檢查。
- How I tried it: compared both files at the two commits, sentence by sentence
  and by structure, then ran the tests that cover this guidance (not the suite).
- What came back:

| | SKILL.md before → after | spec-forms.md before → after |
|---|---|---|
| headings | 8 → 8, same | 6 → 6, same |
| gate marks | 4 → 4, same | 0 → 0 |
| numbered items | 8 → 8, same | 10 → 10, same |
| words | 2812 → 2942 | 870 → 833 |

  - Every changed sentence belongs to lines 1 to 5. The condition for requiring
    a review, the message contents, the one-way-door classes, the question record and the
    hand-off to planning are unchanged.
  - Two sentences go with line 2: a correction at the second read-back passes
    the same reviewer first, and any earlier confirmation line is removed.
  - No other skill file, the spec template, the checker or `write-plan` changed.
  - `python3 -m pytest -q loom-design/tests/spec
    loom-code/tests/test_one_way_door_copies.py
    docs/loom/2026-12-23-fix-write-spec-contradictions/evidence/probes`:
    99 passed.
- Suite command, left to finalization:
  `python3 scripts/run_package_tests.py --loom-family`
- Evidence: captured output above.
