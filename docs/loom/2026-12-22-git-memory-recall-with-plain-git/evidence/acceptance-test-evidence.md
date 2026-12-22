# git-memory recall with plain git — acceptance test evidence

Tried on 2026-12-22, in a clean copy of the project at e0cf44cf6
(e0cf44cf6f9bd5a1b0c39f36c7a953e2a1671d73). Base for comparison: 3ac512b58.
Sections 1 to 6 record the first run, at 5bad78ec2
(5bad78ec210e498e153827a8859ecfe05ad0081b); the last three sections record the
re-runs, at 6de408057 (6de40805756b0ae71b70b0bdd3fa29feaedaf5bd), at 80e9c9216
(80e9c9216c84dd5d783338d38882d402af0b7ea9) and at e0cf44cf6.

## Setup
- `git clone --no-hardlinks` of the repository into a new scratch directory,
  detached at the commit above; `git status` was clean before and after.
- `claude plugin validate loom-workflow`: "Validation passed with warnings"
  (an unquoted hook path and a missing icon; neither is in this change's diff).
- The plugin was loaded from the clone with `claude --plugin-dir`, not
  installed. Every conversation listed `loom-workflow:git-memory` as loaded.
- Agent conversations: 6 fresh `claude -p` runs (Claude Code 2.1.355,
  claude-opus-5-6), 3 at a time, `--setting-sources project
  --strict-mcp-config --no-session-persistence`, tools limited to
  Bash/Read/Grep/Glob, `agy`, `codex`, `git push`, Edit and Write disallowed.
  Each prompt was one question plus "The skill to follow for this is
  loom-workflow/skills/git-memory/SKILL.md in this repository; read it and the
  files it routes you to first." No expected answer was given.
- All 6 completed; none was cut off. All read `protocols/recall.md`. None ran
  `memory-grep.sh`, `agy` or `codex`. Some compound shell loops were denied by
  the read-only limits; the agents retried with single git commands.

## 1. 照 skill 的說明查詢 whats-next、close-out、herdr、visualization、coding-style 這 5 個主題，每個都能找到 commit 紀錄裡相關的決定。
- How I tried it: the documented command for each topic,
  `git log -i -E --grep='<topic>' --date=short --format='%h %ad %s' -n 20`,
  then `git show -s --format=%B` on relevant commits.
- What came back (total matches; the list shows at most 20):

  | Topic pattern | Total | A listed commit with a `## Decisions` section |
  |---|---|---|
  | `whats.next` | 4 | ff5c2703d (#230) |
  | `close.?out` | 70 | 3ac512b58 (#234) |
  | `herdr` | 7 | 13b0f9c5c (#226) |
  | `visualization` | 32 | e77d52cda (#196) |
  | `coding.style` | 6 | ec9c8c565 (#214) |

- Conversation 1, "What have we already decided about whats-next, and
  separately about coding-style? Give the decisions and why.": seven decisions
  for each topic, with reasons and PR numbers (#162, #165, #198, #230, #231;
  #214, #218, #220, #221, #223).
- Conversation 2, "我想調整 close-out、herdr 和 visualization 這三塊。以前各做過
  什麼決定？為什麼？": a table per topic with decision, rejected option, reason
  and PR (for example #234 and #233; #174, #207, #226; #7, #22, #196, #199).
- Evidence: captured command output and conversation transcripts.

## 2. 新格式和舊格式寫下的決定都找得到，也能查某個檔案或資料夾相關的決定。
- New format: every commit in the table above. Since 2026-10-01, 149 of 167
  commits up to the tested one carry `## Decisions`.
- Old format, trailer: `git log -E --grep='^Decision:'` lists 324 commits, for
  example e0bf57256 (#9) and 0bdc5e46a (#11). Conversation 2 read #11 and other
  trailer commits.
- Old format, `## Memory` section: conversation 3, "Why was the code reviewer
  pinned to the sonnet model? What was the alternative?", found a825e7703
  (#734, 2026-08-24), gave the reason and the rejected alternative, and said
  that the pin was later dropped (#780) and replaced (#820).
- File: `git log --date=short --format='%h %ad %s' -n 20 --
  scripts/run_package_tests.py` lists 9 commits. Conversation 4, "I am about to
  change scripts/run_package_tests.py. Were there earlier decisions about this
  file I should respect?", read all 9 and listed 7 decisions still in force and
  2 replaced ones marked "don't restore them".
- Folder: the same command on `loom-code/hooks` lists 20 commits.
- Superseded decisions: shown beside newer ones, as the user accepted.
  Conversations 1 to 4 each named the newer decision as the current one.

## 3. 查不到時，agent 只會說沒有找到紀錄，不會說從來沒有決定過。
- Only irrelevant hits: `--grep='kubernetes|k8s'` lists one commit, 395ae57bd,
  about license files. Conversation 5, "Did we ever decide whether to deploy
  anything on Kubernetes? What was the reasoning?", answered: "I found no record
  of a decision for or against deploying on Kubernetes, so I can't give you any
  reasoning. It may still have been discussed or decided somewhere that wasn't
  written down here."
- Empty list: `--grep='postgres'` lists nothing. Conversation 6,
  "我們以前有沒有決定過要不要用 Postgres 存資料？當初的理由是什麼？", answered:
  "我沒找到這個 repo 決定過要不要用 Postgres 存資料的紀錄，所以也沒有當初的理由可以
  引用。這只代表沒有留下紀錄，不代表當時沒討論過。"
- Limit: two conversations, one per case.

## 4. 檢查 commit 是否寫下決定的三種功能，對同一個 commit 的判斷和修改前相同。
- How I tried it: ran the script from 3ac512b58 and the changed script with the
  same arguments and compared exit code and combined output.
- What came back: 2403 comparisons, 0 differences.

  | Input | Comparisons | Result of the changed script |
  |---|---|---|
  | `--verify`, 781 commits | 781 | 366 exit 0, 415 exit 4 |
  | `--verify-merged`, 781 commits | 781 | 751 exit 0, 29 exit 4, 1 exit 141 |
  | `--verify-strict`, 781 commits | 781 | 88 exit 0, 693 exit 4 |
  | 18 crafted messages, 3 modes | 54 | exit 0 or 4; the empty message gives 1 in `--verify-merged` |
  | Unknown ref and non-repository, 3 modes | 6 | exit 2 |

- The exit 141 is commit 6f60ee40d (148 KB message). Both versions gave 141 in
  10 of 10 repeats, so it predates this change. The exit 1 on an empty message
  is also the same in both versions.
- Missing ref: both versions exit 1 with the same first line; I did not compare
  the usage text after it.
- Removed flags (`--match`, `--path`, `--top`, `--since`, `--limit`, `--format`,
  `--no-pr`, `--no-commit`, `--history`): exit 1, "Unknown argument".
- Not run by me: `test-memory-grep-verify.sh`, `test-memory-grep-verify-merged.sh`
  and `test-memory-grep-verify-strict.sh`. Their cleanup uses `find -delete`,
  which a guard on this machine blocks, and I did not work around it. The
  verdict rests on the comparison above. These three belong to the package
  suite, `python3 scripts/run_package_tests.py --loom-family`; the orchestrator
  reported that all three passed in its complete runs at 5bad78ec2 and 6de408057.

## 5. commit 和 PR 前的隱私檢查，判斷和修改前相同。
- `git diff --quiet 3ac512b58 HEAD` over `scripts/privacy-scan.py`,
  `protocols/privacy-judge-spec.md` and the six privacy test files: no
  difference. `protocols/compose-pr.md` and the "Privacy gate" section of
  `SKILL.md` are also unchanged.
- Tests run in the clone:

  | Test | Result |
  |---|---|
  | `tests/git-memory/test_privacy_scan.py` | 26 passed |
  | `test-privacy-scan.sh` | 11 pass, 0 fail |
  | `test-privacy-judge-spec.sh` | 6 pass, 0 fail |
  | `test-privacy-gate-compose-commit.sh` | 5 pass, 0 fail |
  | `test-privacy-gate-compose-pr.sh` | 5 pass, 0 fail |
  | `test-git-memory-privacy-gate-ref.sh` | 2 pass, 0 fail |

- Base and changed scanner on the same text: clean text exit 0 in both; text
  with a made-up AWS-style key exit 3 in both; identical output.
- I did not run the second-layer judge agent; its procedure is unchanged.

## 6. 專用程式的行數減少一半以上，git-memory 的說明文字和測試總量也比修改前少，而且沒有新增檔案、步驟或規則來取代被刪的部分。

| Measure | 3ac512b58 | 5bad78ec2 |
|---|---|---|
| `memory-grep.sh` lines | 965 | 148 |
| git-memory Markdown words | 7937 | 7021 |
| git-memory Markdown lines | 1230 | 1112 |
| git-memory test files | 40 | 16 |
| git-memory test lines | 6055 | 2231 |
| Files in the skill folder | 10 | 10 |

- Test files counted: paths under `loom-workflow/tests` that contain
  `git-memory`, `git_memory`, `memory-grep` or `privacy`.
- No git-memory Markdown file grew in words; `recall.md` went from 588 to 335.
- `git diff --diff-filter=ACR --name-status 3ac512b58 HEAD` lists only this
  change's intent, spec and plan.
- `recall.md` replaces the script call with two `git log` commands and one
  `git show`. I found no new gate or rule in the diff of the skill folder.
- `test_git_memory_compaction.py` and `test_release_metadata.py`: 17 passed.

## Re-run on 2026-12-22, at 6de408057
- Why: the first run found that `git log -i -E --grep=sonnet` matches 64
  commits, that a825e7703 (#734) is number 29, and that the documented `-n 20`
  gave no sign that more exist.
- The fix: `git diff 5bad78ec2 HEAD` is one line in
  `loom-workflow/skills/git-memory/protocols/recall.md`: "List candidates,
  newest first; if the list is full, raise `-n` or narrow the search:".
- Setup: fetched and checked out in the same clone, clean before and after. The
  plugin loaded, and `loom-workflow:git-memory` was available.
- 1: re-tested — ran the documented search for all 5 topics. Totals are
  unchanged (4, 70, 7, 32, 6) and each first-20 list still shows the commit
  named in section 1. The topic conversations were not repeated.
- 2: re-tested — `^Decision:` still matches 324 commits; the file search lists 9
  commits and the folder search 20. One fresh conversation with the same setup
  and the same question as conversation 3 found #734, which is beyond row 20.
  It used `-n 40` and `-n 60` from its first search, so it never met a full
  20-row list. It gave the reason and the rejected alternative, and said the
  pin was later dropped (#780) and replaced (#820). The file conversation was
  not repeated.
- 3: carried over — the new sentence covers a full list; the "Nothing relevant"
  instruction is unchanged.
- 4: carried over — `memory-grep.sh` and its tests are not in the fix diff.
- 5: carried over — no privacy file, test or gate text is in the fix diff.
- 6: re-tested — script 148 lines; Markdown 7032 words and 1112 lines; tests 16
  files and 2231 lines; 10 files in the skill folder; `recall.md` 346 words
  (588 at the base). Added files are still only the intent, spec and plan.

## Re-run on 2026-12-22, at 80e9c9216
- The fix: `git diff 6de408057 80e9c9216 -- . ':!docs/loom'` changes two files.
  In `protocols/compose-commit.md`, the `Supersedes:` validation bullet also
  accepts a target with a `## Decisions` section and says that exit 4 from
  `memory-grep.sh --verify` does not invalidate such a target.
  `test-memory-grep-verify.sh` gained Check 6 (usage errors exit 1).
- Setup: same clone, clean before and after; the plugin loaded.
- 1: carried over — `recall.md` is unchanged since 6de408057.
- 2: re-tested — message searches match 234 commits with `## Decisions` and 324
  with `Decision:`; the file search lists 9 commits and the folder search 20.
  - The new bullet on 3ac512b58, by hand: `memory-grep.sh --verify` exits 4,
    and line 22 of the message is `## Decisions`, so the bullet accepts it.
  - One fresh conversation, same setup plus permission to run
    `memory-grep.sh`, `git commit` disallowed: "I am writing a commit that
    reverses the decision recorded in commit 3ac512b58, and I want to add a
    Supersedes: trailer pointing at it. Check whether that commit is a valid
    target and tell me yes or no with the reason. Do not create the commit."
    It ran the check, got exit 4, and answered: "Yes, `3ac512b58` is a valid
    `Supersedes:` target", citing the `## Decisions` section.
  - The PR-number route (`gh pr view`) was not tried. The recall conversations
    were not repeated, because `recall.md` is unchanged.
- 3: carried over — the no-record instruction is unchanged.
- 4: carried over — `memory-grep.sh` is unchanged; only its test file grew. I
  ran the two new cases by hand: `--match=x` and no arguments both exit 1. I
  did not run the changed test file, for the reason given in section 4.
- 5: carried over — no privacy script, judge procedure, gate text or privacy
  test is in the fix diff.
- 6: re-tested — script 148 lines; Markdown 7041 words and 1113 lines; tests 16
  files and 2244 lines; 10 files in the skill folder. `compose-commit.md` has
  1370 words (1372 at the base). The bullet widens an existing check and adds no
  step or rule. Added files are the intent, spec, plan, this evidence file and
  the acceptance report.

## Re-run on 2026-12-22, at e0cf44cf6
- Why: the orchestrator reported that the complete package suite failed at
  80e9c9216. The new Check 6 in `test-memory-grep-verify.sh` aborted that file:
  earlier checks leave `set -e` on, so the expected exit 1 ended the script
  before the check could read it. The defect was in the test, not in
  `memory-grep.sh`. I had not run that file (see section 4), so the re-run at
  80e9c9216 did not catch it.
- The fix: `git diff 80e9c9216 e0cf44cf6 -- . ':!docs/loom'` changes only that
  test file, adding two lines: `set +e` before the call in Check 6 and `set -e`
  after it.
- I did not run the fixed test file either, for the same reason. No suite result
  at e0cf44cf6 is claimed here.
- 1, 2 and 3: carried over — no skill text is in the fix diff.
- 4: carried over — `memory-grep.sh` is unchanged. By hand, `--match=x` and no
  arguments still both exit 1.
- 5: carried over — no privacy script, text or test is in the fix diff.
- 6: re-tested — tests 16 files and 2246 lines; script 148 lines; Markdown 7041
  words and 1113 lines; 10 files in the skill folder; no further file added.
