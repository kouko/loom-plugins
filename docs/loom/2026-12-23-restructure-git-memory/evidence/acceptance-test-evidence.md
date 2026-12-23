# Restructure git-memory — acceptance test evidence

Tried on 2026-12-23, in a clean copy of the project at e28f1a0e4.

Setup: `git clone --no-hardlinks` of the worktree into a scratch directory,
checked out at `e28f1a0e4701f0f191a3ee13bffa6e57d9f191c2`; `git status --short`
was empty. The old guides came from `git archive 7ba620399`. Commits were made
in a throwaway local repository with no remote. Nothing was pushed, and no PR
was opened or merged. Paths below are relative to
`loom-workflow/skills/git-memory/` unless they start with `loom-workflow/`.

Limits:
- One tester walked every scenario and also compared old and new text, so had
  read every guide. The file lists below are what the text routes to, not the
  behaviour of a reader who had seen nothing else.
- No text contained ambiguous private-party content, so the semantic judge was
  not dispatched. Its contract was checked by comparison only.
- The hosting platform's own squash merge was simulated locally.

Word counts (`wc -w`):

| Route | Files the text routes to | Old | New |
|---|---|---|---|
| Routine commit | `SKILL.md` | 1533 | 1018 |
| Memory-bearing commit | + `protocols/compose-commit.md` (987), `standards/memory-conventions.md` (1075) | 3713 | 3080 |
| Loom PR | `SKILL.md`, `protocols/compose-pr.md` (637) | 4326 | 1655 |
| Non-Loom PR, no memory | + `protocols/non-loom-pr.md` (1261) | 4326 | 2916 |
| Non-Loom PR, with memory | + `standards/memory-conventions.md` | 4326 | 3991 |
| Merge, Loom | `SKILL.md` | 1533 | 1018 |
| Merge, non-Loom generic carriers | `SKILL.md`, `protocols/non-loom-pr.md` | 1533 | 2279 |
| All guides | `SKILL.md`, `protocols/*.md`, `standards/*.md` | 6628 | 6175 |

A Loom PR also follows Ship's own body schema in
`loom-code/skills/ship/references/draft.md`. It is outside git-memory and
unchanged, so neither the old nor the new count includes it.

## 1. commit 與 PR 的說明都依實際執行順序排列，隱私檢查排在撰寫之後、提交或開 PR 之前。
- How I tried it: listed headings with `grep -n '^##'` and followed them top to bottom in each scenario.
- What came back:
  - `SKILL.md`: What to capture (30), Durable Loom lessons (55), Compose (66), Privacy gate (100), Non-Loom PRs and merges (121).
  - `protocols/compose-commit.md`: Step 1 trailers and examples (6-130), Step 2 privacy (132), Step 3 confirmation (161).
  - `protocols/compose-pr.md`: schema (6), memory-worthy (19), diagram (40), draft (46), privacy (57), consent (80).
- Evidence: the line numbers above; `test_guides_read_in_execution_order` passed.

## 2. 一般 commit 不讀合併檢查的說明就能完成，要讀的字數比現在的 1,533 字少至少 20%。
- How I tried it: followed `SKILL.md` only, which says "Finish a commit with empty memory from this file alone"; scanned the message, then ran `git commit -F`.
- What came back: scan exit 0; commit created with no trailers; `memory-grep.sh --verify HEAD` exit 4, the expected empty result.
- Evidence: (1533 - 1018) / 1533 = 33.6%, above 20%. `test_entry_leaves_merge_checks_to_the_non_loom_procedure` passed.

## 3. 開 Loom PR 不讀非 Loom PR 的規則和標記格式說明就能完成，要讀的字數比現在的 4,326 字少至少 45%。
- How I tried it: followed `SKILL.md` and `protocols/compose-pr.md`, and wrote a title and body with one decision and one trap to a file under Ship's headings.
- What came back: scan exit 0; all 9 Ship headings present; 0 `## Memory` headings and 0 raw memory trailers.
- Evidence: (4326 - 1655) / 4326 = 61.7%, above 45%. `SKILL.md:78-80` limits the trailer conventions to a memory-bearing commit or a non-Loom PR with memory; `protocols/compose-pr.md:14` limits the non-Loom file to a non-Loom caller.

## 4. 非 Loom PR 和有決定要記錄的 commit，仍依現在的格式寫出內容；合併檢查在需要時仍找得到，也照現在的方式執行。
- How I tried it: made a real commit with `Decision:` and `Gotcha:`; wrote a non-Loom body with Summary, Test plan, `## Memory`, attribution line and raw trailers last; ran the merge checks on local commits. The squash result was simulated on a feature branch with `git cherry-pick --no-commit` and the PR title and body as the message.
- What came back:
  - Memory commit: scan exit 0; `git interpret-trailers --parse` returned `Decision:`, `Gotcha:` and `Co-Authored-By:`; `--verify` exit 0; `--verify-strict` exit 0.
  - Non-Loom body: scan exit 0; `git interpret-trailers --parse` returned exactly the raw `Decision:` and `Gotcha:` lines.
  - Before merge: `--verify feat` exit 0; one `## Memory` heading in the body.
  - Simulated squash: `--verify`, `--verify-merged` and `--verify-strict` all exit 0.
  - Simulated title-only squash: `--verify-merged` exit 4, "the PR body did not reach the squash message".
  - Merge route: `SKILL.md:87-89` sends a non-Loom PR using the generic carriers to the checks in `protocols/non-loom-pr.md:186`. A Loom merge classifies memory and stops there, as before.
- Evidence: output above; `scripts/` is byte-identical to 7ba620399 (`diff -r`).

## 5. 隱私檢查的條件、停止時機和例外都和修改前相同，每個 commit 和 PR 仍然都要做。
- How I tried it: extracted each privacy section from both versions and ran `diff`; scanned every final text; scanned one text with a made-up credential and one missing file.
- What came back:
  - `SKILL.md` privacy section: identical.
  - `protocols/compose-commit.md` Step 2: identical.
  - `protocols/compose-pr.md`: only the heading number changed, Step 6 to Step 5.
  - `protocols/privacy-judge-spec.md` and `scripts/`: identical.
  - The confirmation and consent sections differ only in a trailing blank line and a step number.
  - Scans: routine commit, memory commit, Loom PR and non-Loom PR all exit 0. The simulated squash message was the scanned non-Loom PR text.
  - Made-up credential: exit 3, one `aws_access_key` finding, value redacted. The guide says to stop, so no commit was made with it.
  - Missing file: exit 1, which the guide treats as BLOCK.
- Evidence: `SKILL.md:84-85` still applies the gate to every final text, including routine changes.

## 6. git-memory 說明的總字數比修改前少，原有規則都保留，也沒有新增規則或步驟。
- How I tried it: recounted with `wc -w` and compared the three changed guides sentence by sentence with 7ba620399.
- What came back: 6628 to 6175, 453 fewer (6.8%). `protocols/recall.md`, `protocols/privacy-judge-spec.md`, `standards/memory-conventions.md` and `scripts/` are identical. Where removed text went:

| Removed from | Now carried by |
|---|---|
| `SKILL.md` carrier table | Opening paragraph, "Carrier roles" and "Recall routing" |
| `SKILL.md` trailer list and classification questions | Merged into "What to capture" |
| `SKILL.md` merge checks and squash caveat | `protocols/non-loom-pr.md:186-228` |
| `SKILL.md` resource map | Links at the point of use |
| `protocols/compose-commit.md` Learning and Gotcha samples | Same samples in "Good example" |
| `protocols/compose-commit.md` anti-patterns | `SKILL.md:47-53`, "Bad examples", and the Related rule at line 55 |
| `protocols/compose-pr.md` layout, placement, examples, skip list | `protocols/non-loom-pr.md:9-184` |

- Wording differences, all nit:
  - `SKILL.md:35-39` joins two separately stated tests with "that", which reads slightly narrower.
  - `protocols/compose-pr.md:53-55` states the readability rules from the trailer conventions for PR prose. A PR author was already sent to those conventions, but they describe trailer values.
  - `SKILL.md:78-80` also stops routing a non-Loom PR without memory to the trailer conventions.
- Evidence: tests covering these guides, run in the clean copy: `loom-workflow/tests/git-memory/`, `loom-workflow/tests/scripts/test_git_memory_compaction.py` and `loom-workflow/tests/scripts/test_release_metadata.py`, 64 passed; the three `loom-workflow/tests/test-git-memory-*.sh` scripts, 12 PASS, 0 FAIL. The full package suite was not run here.

## Re-run on 2026-12-23, at 6972f6f29

A new clean clone at `6972f6f29a5faac1327602da57d5c84a29d43720` and a new
throwaway repository. The fix changed two guides, `SKILL.md` and
`protocols/compose-pr.md`. The sections above describe e28f1a0e4; the counts
and results below replace them. The limits stated at the top still apply.

| Route | Old | New |
|---|---|---|
| Routine commit; Loom merge | 1533 | 1030 |
| Memory-bearing commit | 3713 | 3092 |
| Loom PR | 4326 | 1662 |
| Non-Loom PR, with or without memory | 4326 | 3998 |
| Merge, non-Loom generic carriers | 1533 | 2291 |
| All guides | 6628 | 6182 |

- 1: re-tested — heading order is unchanged: `SKILL.md` compose (69), privacy (103), non-Loom and merges (124); `protocols/compose-pr.md` draft (46), privacy (57), consent (80); `protocols/compose-commit.md` is unchanged by the fix. The order test passed.
- 2: re-tested — `SKILL.md:80` still finishes a routine commit from that file alone. Scan exit 0, commit made, `--verify` exit 4 (expected empty). (1533 - 1030) / 1533 = 32.8%, above 20%.
- 3: re-tested — `SKILL.md:82-83` and `protocols/compose-pr.md:14-15` send only a memory-bearing commit or a non-Loom PR to the trailer conventions. Loom PR text: scan exit 0, 9 Ship headings, no `## Memory`, no raw trailers. (4326 - 1662) / 4326 = 61.6%, above 45%.
- 4: re-tested — memory commit: trailers parsed, `--verify` and `--verify-strict` exit 0. Non-Loom body: exactly the raw `Decision:` and `Gotcha:` parsed. Before merge: `--verify` exit 0. Simulated squash: all three checks exit 0. Simulated title-only squash: `--verify-merged` exit 4. The merge route is at `SKILL.md:90-92`.
- 5: re-tested — the body of each of the three privacy sections has the same hash at 7ba620399, e28f1a0e4 and 6972f6f29. The judge spec and `scripts/` match 7ba620399. Four final texts exit 0; the made-up credential exits 3; a missing file exits 1.
- 6: re-tested — total 6182, 446 fewer (6.7%). Compared the changed sentences with 7ba620399:
  - The capture criteria and the "Ask whether" test are separate again, with the base wording.
  - Every non-Loom PR reads the trailer conventions again, as at the base. Only a Loom PR is exempt, as Acceptance line 3 requires.
  - `protocols/compose-pr.md:53-55`, point first and expanded labels: at 7ba620399, `SKILL.md:92-94` required any PR author, Loom included, to read `standards/memory-conventions.md`, which holds these rules at lines 62 and 73. There they are worded for trailer values. The new text applies them to PR prose, so the rule is kept and its stated scope is wider. Severity: nit; disclosed in the report.
  - Covering tests: 64 passed; the three shell scripts 12 PASS, 0 FAIL.
