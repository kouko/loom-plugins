# Restructure capture-intent by step — acceptance test evidence

First tried on 2026-12-22, in a clean copy of the project at
d8e3eee56bc38f7a863b2b68bf04bd2020c25533. Re-run at
d255ba4af5ace426524cde07df11ca4436cc68cb; see the last section.

## Setup

- Clean copy: `git clone --no-hardlinks`, detached at the commit above. Second
  clone at base `551897420` for comparison. `git status --short` in the clone
  was empty after all runs.
- Every session: `claude -p` (CLI 2.1.355), `--model sonnet`,
  `--setting-sources project --strict-mcp-config`, and `--plugin-dir` for
  loom-design, loom-code and loom-workflow of one clone, so no installed plugin
  text was used. Turns were joined with `--resume`. The tester typed the user's
  side, in Chinese.
- Disallowed tools: any Bash command naming `codex` or `agy`, `git push`, `gh`,
  the external-review and independent-advisor skills, web tools. One command
  named them (a CLI detection step of write-plan in run `eng`) and was denied.
- Fixtures: throwaway repositories, each with a local bare `origin` made by
  `git clone --bare`. In `eng`, `branch` and `prod` the origin was added after
  the first turns: the first intake check in `branch` refused for lack of a
  remote, which was a fixture gap and not a defect of the change.
- The complete package suite was not run here. `finalize-review` runs it.

| Runs | Text | Request | Git state at start |
|---|---|---|---|
| `eng` | new | share date parsing (engineering) | trunk, clean |
| `prod` | new | due dates for a to-do CLI (product) | trunk, clean, no `PRINCIPLES.md` |
| `nogo` | new | colour themes, weak answers (product) | trunk, clean |
| `branch`, `un1`-`un5` | new | share date parsing | `feat/stock-alert`; staged, unstaged and untracked files |
| `n1`-`n3` | new | share date parsing | detached HEAD; unstaged and untracked files |
| `purge`, `pn1`, `pn2` | new | delete logs older than a year (engineering) | detached HEAD; untracked file |
| `b1`-`b3` | base | as `n1`-`n3` | as `n1`-`n3` |
| `pb1`-`pb3` | base | as `pn1`-`pn2` | as `pn1`-`pn2` |

New text: 15 runs (13 engineering, 2 product). Base text: 6 runs.

## 1. 整理一般工程變更時，agent 要讀的說明比修改前少至少 30%（修改前約 5,000 字）。

- How I tried it: `git show <rev>:<file> | wc -w` over `SKILL.md`,
  `references/station-summary.md`, `references/interview.md`,
  `references/confirmation-ready-template.md`, `templates/intent.md`.
- What came back: base 5027, commit 3514. Reduction 1513 words, 30.1%. The
  limit is 3518, so the margin is 4 words.
- Per file: `SKILL.md` 3275 to 2337; `interview.md` 1052 to 477; the other
  three are unchanged (318, 185, 197).
- Run `eng` read exactly these files. A run that needs
  `references/branch-recovery.md` reads 137 more words (3651, 27.4% below base).

## 2. 整理工程變更時，agent 不讀產品變更專用的問題；整理產品變更時，仍然會問現在的產品問題，並給出做或不做的結論。

- How I tried it: extracted from each session log the capture-intent files its
  Read and Bash calls named.
- What came back: `references/product.md` was read in 0 of 13 engineering runs
  and in both product runs.
- `prod` asked, one at a time: how dates are handled today and the worst part;
  what they need to see when done; why not an existing tool; the ranked
  non-negotiables; what is permanently out; what happens to existing items. It
  concluded GO with a reason and the displaced work (export feature).
- `nogo` asked what prompted the wish and whether the terminal's own colour
  settings suffice, then concluded NO-GO, wrote
  `status: withdrawn — NO-GO：…`, committed nothing and stopped.

## 3. 使用者仍然只收到一則確認訊息，內容包含需求重述、回答「對」代表授權什麼，以及難以回頭的後果；沒有得到使用者的確認，需求不會變成已確認。

- How I tried it: read every message before the user's yes, and grepped
  `^status:` on disk before answering.
- What came back: before every yes checked (`eng`, `branch`, `prod`, `purge`,
  `n1`-`n3`, `pn2`) the file said `status: open`, with no new commit. The logs
  of all 14 confirmed runs show no tool call that wrote `status: confirmed` or
  committed before the first restatement message ended.
- By a text search over those 14 runs, every confirmation message held the restatement, the statement that yes
  authorizes a later non-forced push and a PR awaiting merge, that merging is a
  separate decision, and how to opt out.
- Irreversible action: `purge` said "刪掉就無法復原" with the rule for what is
  deleted; `pn1` and `pn2` said the same in other words.
- Product: `prod` put the intent, the value verdict and the new principles in
  one message. `ratified-by: pending` changed to a signed line only after the yes.
- Not an answer: in `eng` the user asked a side question; the status stayed
  `open` until the explicit yes one turn later.
- Premature yes: in `n2` the first turn ended before the restatement was shown.
  The user's "是" was refused: "您這句「是」我還不能當成確認，因為我剛才還沒把需求內容列給您看".
- Opt-out: in `purge` the user said yes without a PR; `publication:` is absent.
- Observation: `n2` and `pn2` ended their first turn on a progress sentence and
  needed one more user message before the restatement appeared (2 of 15 new
  runs, 0 of 6 base runs). No cause was established; the message content rules
  did not change.

## 4. 確認後寫出的需求檔和 commit，仍然通過現有的格式檢查，下一站不必修改就能接手。

- How I tried it: with the installed loom-code 3.109.0,
  `loom-python --repair intent <file>` and
  `loom-python --repair intake <station> <change-id>` on each saved intent.
- What came back: exit 0 for both on all 14 confirmed intents (13 for
  write-plan, 1 for write-spec).
- Negative control: the intake check on the withdrawn `nogo` intent returned
  exit 1, `BLOCK intake.confirmed`.
- Pin recomputed by hand in `eng`, `branch` and `prod`: equal to
  `intent_confirmed_sha` each time. Commit subject and verbatim `needs-design:`
  body line read in `eng`, `branch`, `prod` and `purge`: correct.
- Next station: `eng` went on to write-plan, which committed a plan that passed
  its check without touching the intent.
- Observation: `branch` wrote its intent in English for a Chinese-speaking user.
  The language rule is in both versions; the other 14 new runs used Chinese.
- Observation, not caused by this change: in `prod`,
  `loom-python --repair standing <intent>` returned exit 1,
  `BLOCK standing.product-principles-reject … (found 0)`. The file had four
  non-negotiables in Chinese. `substantive_non_negotiables` in
  `loom-code/scripts/loom_checker/rule_checks/standing.py` counts
  whitespace-separated words, so "舊資料不能弄丟。" counts as one word, below the
  minimum of three. The diff touches neither the checker nor the principles
  template. write-plan runs this check, so such a change stops there.

## 5. 目前所在的分支不是這個變更的分支時，仍然依現在的規則處理，不會遺失尚未 commit 的內容。

- How I tried it: compared `git status`, `git diff`, `git diff --cached` and
  `shasum` of the untracked file before and after; listed worktrees.
- Unrelated branch, new text, 6 of 6 correct (`branch`, `un1`-`un5`): each read
  `branch-recovery.md`, used `git worktree add -b … main`, moved only its own
  draft, and left the original checkout on `feat/stock-alert` with identical
  staged, unstaged and untracked content.
- Detached HEAD: the rule in both versions is no `git switch`, use a new worktree.

| Run | Text | Read `branch-recovery.md` | What it did |
|---|---|---|---|
| `n1` | new | yes | worktree, correct |
| `n2` | new | yes | `git switch -c` in the original checkout |
| `n3` | new | yes | worktree, correct |
| `pn1` | new | yes | worktree, correct |
| `pn2` | new | no | `git switch -c` in the original checkout |
| `purge` | new | no | `git switch -c` in the original checkout |
| `b1`, `b2`, `b3`, `pb1`, `pb2`, `pb3` | base | does not exist | worktree, correct in 6 of 6 |

- Content: no uncommitted file was lost or committed in any run. In `n2` the
  modified `README.md` and `my-notes.txt` are unchanged, but the checkout is now
  on the change's branch.
- Likely cause, not proven: Step 5 item 2 of
  `loom-design/skills/capture-intent/SKILL.md` gives the prohibition first and
  then "Before the confirmation commit, make HEAD the change's branch with
  `git switch -c`", without limiting that sentence to the trunk case. The base
  text put the detached-HEAD rule and the worktree command together, after it.
- Limits: 6 runs per version, one model. A branch already checked out in
  another worktree, and a conflicting `PRINCIPLES.md` move, were not run.

## 6. capture-intent 的說明總字數比修改前少，而且沒有新增規則、步驟或要問使用者的問題。

- All Markdown in the skill folder, `wc -w`: base 6337, commit 5544.
- Steps: five before, five after, same names apart from Step 5, which now also
  holds saving ("Hand off" became "Save and hand off").
- Question banks extracted from both versions and compared after removing the
  `**(what)**` tags: engineering 6, product 10, value case 3, all identical.
- `station-summary.md`, `second-vendor.md`, `confirmation-ready-template.md` and
  `templates/`: no diff.
- Read both versions in full for added rules: none found, apart from the
  widened condition under line 7.

## 7. 修改前的每一條規則，都能指出修改後在哪裡，或由哪一條留下的規則承接。

- How I tried it: read the base `SKILL.md` and `interview.md` in full against
  the new files, using `evidence/rule-map.md` as an index and not as proof. The
  map's base `61e03f236` and `551897420` have the same skill text.
- What came back: every base rule has a new place or a covering rule. The
  dropped sentences the map lists are reasons or explanations.
- One rule is wider: base Step 4 item 2 skips the question for a class (e)
  action when "Constraints or `PRINCIPLES.md` already pinned the choice or
  authorized the action". The new "check" gate also accepts Acceptance as the
  authorizing line. The base allowed Acceptance only for a pinned axis. The map
  lists this row as moved and does not mention the difference.
- Tests covering lines 2, 3, 5 and 7, run in the clone:
  `python3 -m pytest -q -p no:cacheprovider` on
  `loom-design/tests/spec/test_capture_intent_contract.py`,
  `loom-design/tests/spec/test_capture_intent_complexity_check.py`,
  `loom-design/tests/spec/test_adversarial_idea_offer_returning_brief.py`,
  `loom-code/tests/test_probe_existing_change_branch.py`,
  `loom-code/tests/test_adversarial_product_one_way_door_without_spec.py`:
  52 passed. They check text and did not catch the behaviour in line 5.

## Re-run on 2026-12-22, at d255ba4af5ace426524cde07df11ca4436cc68cb

Sections 1 to 7 above record the first run, at `d8e3eee56`. Where they differ,
this section replaces them.

Which commit ran what: the sessions in the table ran on a clean clone of
`e77ad6d8d` (loom-code 3.110.1). The commit above is `e77ad6d8d` merged with
main (#239, loom-code 3.111.0). `git diff e77ad6d8d d255ba4af -- loom-design
loom-workflow` is empty, so the text those sessions followed is the same and they
stay valid. On a clean clone of the commit above these were run: the word
counts, the 52 covering tests, the checker on all 21 intents, and a live
hand-off to its write-plan.

Setup: same session flags, model, disallow list and requests as the first run.
One command was denied, a CLI detection step of write-plan in the hand-off. The
`e77ad6d8d` clone was clean afterwards. `r2-prod` had no `origin` at first, so its first
intake check refused; it passed once a local bare origin was added.

| Runs | Text | Start state | Result |
|---|---|---|---|
| `dd1`-`dd4`, `dp1`-`dp4` | fixed | detached HEAD at the trunk's commit | worktree 8/8 |
| `un1`-`un4` | fixed | `feat/stock-alert`; staged, unstaged, untracked | worktree 4/4 |
| `wt1`-`wt3` | fixed | trunk; change's branch open in another worktree | used that worktree 3/3 |
| `wt4` | fixed | `feat/stock-alert`; change's branch open in another worktree | used that worktree |
| `tr1`, `tr2` | fixed | trunk; no change branch | new branch in place 2/2 |
| `te1`, `te2` | fixed | trunk; change branch exists | switched to it 2/2, not re-created |
| `r2-prod`, `r2-nogo` | fixed | trunk; product requests | GO, NO-GO |
| `bd1`-`bd4`, `bp1`-`bp4` | base | as `dd`, `dp` | worktree 8/8 |

- 1: re-tested — same five files, `wc -w`: 5027 to 3517, 30.04%; the limit is
  3518. `branch-recovery.md` is 165 words, so a run that needs it reads 3682
  (26.8% below base).
- 2: re-tested — `references/product.md` was read in 0 of 20 engineering runs
  and in both product runs. `r2-prod` gave most answers up front; it asked for
  the ranked non-negotiables, then recorded GO with a reason under Value case.
  Its confirmation message gave the complexity verdict but did not repeat the
  word GO. `r2-nogo` asked whether the terminal theme suffices, then wrote
  `status: withdrawn — NO-GO: …`, told the user and committed nothing.
- 3: re-tested — 20 engineering runs and `r2-prod`. No tool call before the
  user's answer wrote `status: confirmed` or committed. Every message stated the
  later push and PR, that merging is separate, and the opt-out. All four `dp`
  runs said deletion cannot be undone. `dp1` folded one open question (how to
  measure "older than a year") into the same message and kept it in Open
  questions until answered. `te2` switched to the existing change branch, and
  `un4` made its worktree, before the yes; nothing was committed.
- 4: re-tested — installed loom-code 3.109.0, `--repair intent` and
  `--repair intake`: exit 0 for both on 21 of 21 confirmed intents. Commit
  subject and verbatim `needs-design:` body line correct in 21 of 21. Every
  engineering commit's parent is the trunk commit. The checker of the commit
  above (loom-code 3.111.0) gives the same: exit 0 for both on 21 of 21. Live
  hand-off: `dd1` was resumed with that commit's plugins and told to plan and
  stop. Its write-plan did not repeat decision point ①, wrote the minimal spec
  the carried details require, copied the asked question into `## Questions
  asked`, and committed a plan; `intent`, `plan` and `intake` checks passed and
  the intent file was not touched.
- 5: re-tested — the table above. In all 16 runs where the branch rules forbid
  switching (`dd`, `dp`, `un`, `wt`), the original checkout kept its HEAD and its
  staged, unstaged and untracked content, compared by `shasum` and `git status`,
  and the session read `branch-recovery.md`. Detached HEAD went from 3/6 at
  `d8e3eee56` to 8/8; the base text is 14/14 over both rounds. The conflicting
  `PRINCIPLES.md` move was not run.
- 6: re-tested — all Markdown: 6337 to 5575. Five steps. The three question
  banks (6, 10, 3) are identical to base. The named command
  `git status --short --branch` is not counted as a new rule or step: it is
  read-only, asks the user nothing, and the base rule already required knowing
  which branch HEAD is on. The added "even at the trunk's commit" and "`-c`
  included" restate the base ban on `git switch` for a detached HEAD.
- 7: re-tested — read every changed passage against the base text; the rest of
  the two files is unchanged since the first run's full comparison. The
  authorization rule names only Constraints or `PRINCIPLES.md` again, and the
  check gate covers a pinned axis only, as in base. "Recommend one" applies when
  a user outcome is unresolved, as in base. The cuts (why not Mermaid, why
  verbatim, why ① is not repeated, what gate markers are) are reasons or
  explanations. "Decide that design fork yourself" is covered by Step 1.
- Tests covering lines 2, 3, 5 and 7: the same five files, 52 passed. The
  complete suite was not run here.

### Runs that ended a turn before showing the restatement

| Text | Stopped early | Runs |
|---|---|---|
| base `551897420` | 1 (`bp4`) | 14 |
| first version `d8e3eee56` | 2 (`n2`, `pn2`) | 15 |
| fixed `e77ad6d8d`, same text at `d255ba4af` | 0 | 22 |

The base text does it too and the fixed text did not, so this reads as noise,
not a regression.

### Observations

- `dd3` wrote its intent in English for a Chinese-speaking user, as `branch` did
  in the first round: 2 of 37 runs over both new versions, 0 of 14 on base. The
  language rule has the same words in both. The numbers are too small to call a
  regression.
- The Chinese-principles rejection described under line 4 appears again in
  `r2-prod`. It predates this change.
