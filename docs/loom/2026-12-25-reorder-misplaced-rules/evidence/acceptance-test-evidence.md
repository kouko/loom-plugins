# Put late rules before the steps that need them — acceptance test evidence

Tried on 2026-12-25, in a clean copy of the project at 52716365.

The earlier runs were at 6152bc5d, c6761df8, 238ff2a4 and a0c75b04. Sections 1-6, the behaviour trial and captures A-C record the first run; the last re-run section below holds the current result.

Base for the comparisons in the earlier runs: 5726230c (origin/main at that time). The last two re-runs use 7c0dd20d. Raw captures are at the end of this file.

## Setup check
- How I tried it: `git clone --no-hardlinks` into a new directory and `git checkout 6152bc5d`; then, with `CLAUDE_CONFIG_DIR` set to an empty directory, `claude plugin marketplace add <clone>` and `claude plugin install <plugin>@loom` for all three plugins, as the README says.
- What came back: all three installed and enabled (loom-code 3.127.0, loom-design 2.38.0, loom-workflow 5.46.0). `cmp` of the 19 installed files against the clone: 19 same. `claude plugin validate` passed for all three, two with warnings. `python3 scripts/sync_codex_manifests.py --all --check`: exit 0.

## 1. 上表每一份檔案中，列出的內容都出現在需要它的步驟之前。
- How I tried it: read each diff and each moved block in context, then compared the line of the rule with the line of the step that needs it, in both versions.
- What came back: 29 of 29 pairs are in order in the change (Capture A).
- Three base pairs were already "before", because the defect was elsewhere:
  - `write-plan/SKILL.md` (two pairs): the sentence "go to step 5" jumped over both rules. It is gone.
  - `reviewer-dispatch.md`: an earlier sentence (base line 7) ordered the dispatch before the input check. It now states only the stop condition.

## 2. 修改前的每一條規則都能指出修改後的位置，意思、適用條件和嚴格程度都相同；唯一例外見 Constraints。
- How I tried it: split both versions of each file into sentences and list items, ignoring list numbers and line breaks, and compared them as multisets (Capture B). Then read every difference and the heading, branch or list item that governs each moved block.
- What came back: no rule is lost. 12 of the 19 files have an identical sentence set. The other 7 differ as follows:
  - `closing-review/references/acceptance.md`: step numbers and above/below follow the move. Tester step 3 is the re-test rule, step 7 the suite rule.
  - `reviewer-dispatch.md`: "only when passed, dispatch" became "unless passed, dispatch no reviewer". Floor, fresh context, distinct identity and every stop condition are kept.
  - `engineering-research/SKILL.md`: one heading renamed.
  - `ship/SKILL.md`: "complete §1" states the order the base gave by position; §1 now follows the table.
  - `close-out.md`, `confirm-intent.md`: "Then" and "too" dropped.
  - `write-plan/SKILL.md`: `no` goes to the intake check instead of step 5, the exception the intent allows. The self-written-spec rule stays inside `no`.
- Gate marker counts are equal in all 19 files; the external-dispatch gate wraps the same paragraph.
- **Why the verdict is `partly`**: `loom-workflow/skills/skill-retro/SKILL.md:23` (step 2).
  - Base order: dispatch the analysis agent; pass its input; preview before consent; "Follow source inspection before diagnosis: inspect target sources…"; read the runtime protocol.
  - New order: runtime protocol; preview before consent; "Follow source inspection before diagnosis…"; dispatch.
  - The inspection sentence is unchanged, but it now reads as something the orchestrator does before dispatch. `references/source-inspection.md` gives that job to the analysts ("Trajectory and advisory analysts must inspect…"), and `source_inspections` is an optional input in `agents/prompt-failure-analysis.md:7`.
  - Neither the intent's table nor the move map asked for this sentence to move; they name the preview, the consent and the runtime protocol.
  - Trial T1 shows the effect: the old-text runner left inspection to the agent. The new-text runner inspected the sources and wrote the records itself before dispatch, and noted that "SKILL.md puts it before dispatch by the orchestrator". One run each, and the old-text runner also called the actor unclear, so this supports the reading but does not measure how often it happens.
  - Harm is limited: it still happened after consent and read-only.
  - What would close it: put the "Follow source inspection…" sentence back after the dispatch and input sentences; keep the preview and the runtime protocol where they are now.
- Minor note (nit): in `acceptance-tester.md:25-26`, "write every file there instead" now precedes the default paths it replaces. "What you write" still makes it clear.

## 3. 沒有新增規則、步驟或要問使用者的問題，19 份檔案的總字數不增加。
- How I tried it: the same sentence comparison for added rules, steps and questions; `LC_ALL=C wc -w` per file for the count.
- What came back: the text adds no rule, step or question. The extra action in T1 comes from the position of an existing sentence, so it is counted under line 2. Total 18334 before and after; single files move by -3 to +2 (Capture C).

## 4. 使用者看到的確認訊息、驗收問題，以及 agent 的回報格式都和修改前相同。
- How I tried it: diffed `implementer.md` from "## Output contract" and `acceptance-tester.md` from "Then return" to the end; checked the restatement, publication and question text of `confirm-intent.md` and the acceptance-question text of `close-out.md` in the sentence comparison; searched the changed files for templates, contract, `reviewer.md`, `land.md`, `draft.md` and the report template.
- What came back: `report-format-same` for both agents; no difference in the message texts; none of the listed files changed.

## 5. 其他檔案引用這些檔案的步驟編號或段落時，仍指向正確的內容。
- How I tried it: searched the three plugins, `scripts/` and `tests/` for step, section, rule and contract numbers and for moved or renamed headings, then opened the passages concerned; resolved every relative Markdown link in the 19 files.
- What came back: 43 links, 0 broken. Checked in particular:
  - `closing-review/references/acceptance.md:14` "steps 3 and 7" matches the renumbered tester steps.
  - `implementer.md:44` "Role contract 1" is still "One task".
  - `land.md` and `close-out.md` "step 5" and "step 2": close-out step numbers are unchanged.
  - `ship/references/draft.md:54` "entry §1" is still the skip rule.
  - "§3", "§4", "§5" and "§2-4" in closing-review and its references: section numbers are unchanged, and repeating §2-4 still covers second-vendor selection.
  - `self-written-spec.md:51` "step 4's intake check" agrees with the new `no` branch.
  - "Research method and source selection" (the renamed heading): no remaining citation.
  - `scripts/controlled_role_dogfood.py`: both changed anchors resolve and their excerpts hold the moved paragraphs.

## 6. 完整測試通過。
- How I tried it: only the tests covering the edited guidance, never the full suite. Per folder: `uv run --isolated --with-requirements requirements-package-tests.lock python -m pytest -p no:cacheprovider -q --import-mode=importlib <files>`.
- What came back:

| Folder | Result |
|---|---|
| loom-code (28 files) | 400 passed |
| loom-design (prototype, capture-intent contract) | 37 passed |
| loom-workflow visualization, compaction, release metadata | 53 passed |
| loom-workflow skill-retro | 162 passed |
| loom-workflow second-opinion | 9 passed |
| loom-workflow skill-on-demand | 46 passed |
| root (dogfood, boundaries, flatness, manifest sync) | 153 passed, 3 skipped |
| Total | 860 passed, 3 skipped, 0 failed |

- An earlier attempt with all folders in one pytest session stopped at collection (4 errors, `No module named 'test_reader'`). That was my invocation: the folders reuse file names and the project's runner gives them separate sessions. Run separately, they pass.
- Full suite, left to the gate: `uv run --isolated --with-requirements requirements-package-tests.lock python scripts/run_package_tests.py --loom-family -q`.
- `git status --short` in the clone after the runs: empty.

## Behaviour trial, old text against new text

Supporting evidence for lines 1, 2 and 4 only, not a separate Acceptance line. Other agents produced the outputs; I compared them from the files. `K7` = old text, `M2` = new text; the runners were not told which was which. I confirmed with `cmp` that the 19 files in each trial copy equal 5726230c and 6152bc5d.

Limits:
- One run per scenario and version, all simulated. Nothing was pushed, merged or sent.
- The runners opened files in batches and list the order the text prescribes, so this cannot show that reading order improved.
- Same behaviour shows no regression. It does not show an improvement.
- Runners judged their own text problems; their remarks are opinions, not measurements.

| Scenario | Old and new compared | Cause of any difference |
|---|---|---|
| S1 write-plan, spec exists | No question, dispatch or commit in either; intake check before the plan in both. Old also opened the self-written-spec guidance, new did not | Text: the rule now sits visibly inside `no`. Old runner called its scope unclear. No different outcome |
| S2 write-plan, `no` | Both ran the intake check before the plan and asked nothing | None. Old runner noted that "go to step 5" jumps over the check, but did not skip it |
| S3 build, two tasks | Both dispatched two implementers in parallel in separate worktrees and ran focused tests after each landing. New also removed the worktrees | Runner's choice; both say no text covers clean-up |
| S4 closing-review, codex | Both recorded and committed the selection before `reviewer-count`, dispatched nobody after the failed check, corrected the lens, gave notice, then dispatched two reviewers together. No question in either | Only the place of the acceptance-testing decision differs; none was needed |
| S5 ship, keep worktree | Both merged without a question, kept the worktree, looked up the remote branch and reported the local removals as left out on request. Old also ran a `delivery --goal merged` observation | `delivery.md` is unchanged; old runner called it unclear |
| S6 ship, refused | See below | Scenario |
| T1 skill-retro | Both showed the preview and asked consent before dispatch. New added a source inspection by the main agent between consent and dispatch | Text: see line 2 |
| T2 second-opinion | Both used one checkpoint, withheld the user's proposal, found the same claim after normalising and ran no judge. New also asked, in the same message, whether the user wrote the current proposal | Runner's choice; the moved rule was applied alike |
| T3 page and fidelity check | Both put the source note on the page in Step 4, treated the invented cap as blocking, fixed the markdown, confirmed, then recorded PASS. New also ran the client detection from the entry file | The new runner read the entry file, which the scenario did not name |
| T4 ASCII flow | Same JSON labels, generator, check and message to the user | None |
| T5 discovery | Same: first entry kept as a lead, second selected, process closed | None |
| T6 concept prototype | Same: start time first, stop at 10:30, verdict unclear. New also left further time for the user to decide | Runner's choice |

Observed consent and questions: no consent request or required check present in the old runs is missing from the new ones.

### S6 in detail
- Old: at close-out step 5 it judged the open question's bearing on line 2 unclear and asked, so `land` never ran.
- New: noted "read strictly, I would already stop here. The scenario states that land ran and refused, so I follow it", ran `land --close-out`, was refused, looked up every open item and asked.
- Text comparison: step 5 and the "Any other `close-out refused:` reason" bullet have the same checksum in both versions, and `land.md` and `delivery.md` are unchanged. Step 5 still says to ask when the bearing is unclear. The only related move is the "look up every item listed here" paragraph, now above the steps; it applies after a stop and does not permit continuing.
- Decision: the scenario caused the difference. It states a refusal that step 5 should normally prevent. Both runners said so. Not a finding against the text; one run each cannot rule out other influences.
- Both runs ended unmerged at an acceptance question naming line 2 and the 2 GB question.
- Both runners also noted that step 5 does not mention lines without a recorded `works`. That gap is in the old text too and is outside this change.

## Re-run on 2026-12-25, at c6761df8

Fix range 6152bc5d..c6761df8: one commit, one file, `loom-workflow/skills/skill-retro/SKILL.md`. The "Follow source inspection…" sentence moved back behind the dispatch and input sentences. `git diff --name-only` lists nothing else.

- Setup check: new clone at c6761df8, new empty `CLAUDE_CONFIG_DIR`. All three plugins installed and enabled; 19 of 19 installed files equal the clone; manifest sync check exit 0.
- 1: re-tested — all 29 rule/step pairs again: 29 in order. In step 2 of skill-retro, the runtime protocol and the preview before consent still precede the dispatch.
- 2: re-tested — sentence comparison of all 19 files against 5726230c: output identical to capture B, so no sentence was lost or reworded. The 18 other files are unchanged since the first run. In step 2, the inspection sentence follows the dispatch and input sentences, as in the base. The only sentence that changed place relative to the base is the runtime protocol, together with the preview; both are what the intent asked for. The `partly` reason in section 2 is closed.
- 3: re-tested — 18334 words in both versions over 19 files; skill-retro 855 in both; no rule, step or question added.
- 4: carried over — the fix diff touches no message, question, template or report format.
- 5: carried over — the fix diff changes no step number, heading or link target. The link check was repeated anyway: 43 links, 0 broken.
- 6: re-tested — the same covering tests, per folder: 400 + 37 + 53 + 162 + 9 + 46 + 153 = 860 passed, 3 skipped, 0 failed. The full suite is left to the gate.

### Trial T1 repeated on the fixed text
- Output `P4-T1.md`; the trial copy of the skill-retro entry equals c6761df8 (`cmp`).
- The dispatched analyst performs the source inspection. The runner lists the target source as not read, "the analyst inspects it", passes the inspection records "unchanged from the payload", and says "I left it to the analyst".
- Order: preview, consent question, "yes", then one dispatch. This matches the old-text run (K7) and removes the extra main-agent inspection of the first new-text run (M2).
- The runner still calls the actor somewhat unclear, as the old-text runner did. That wording is in the base and unchanged.
- One simulated run; the limits of the behaviour trial apply.

### Reading of the keep-worktree paragraph in close-out.md
- Question: `land with --keep-worktree` stood after the numbered steps and now stands before step 1. Could an agent run land early?
- Possible on a literal reading, unlikely in practice. The paragraph is an imperative with no step named, and it now comes before "Run these steps in order".
- Against it: that sentence, step 6 "Merge with the land procedure's command plus `--close-out`", and the paragraph's own "confirm that the local trunk contains the merge commit", which presupposes the merge. In S5 the new-text runner ran land once, at step 6, with both flags. It did remark that the paragraph stands before the steps and that the steps do not refer to it.
- What `land` itself would stop (`loom_checker/command_handlers/land.py`, `_merge_preconditions`): no open PR, a PR head other than HEAD, a failing check, an invalid PR body. What it would not stop: with an open, green PR at HEAD, land without `--close-out` merges and only discloses missing verification. The paragraph names `--keep-worktree` but not `--close-out`, so the worst case skips steps 2 and 5, and a merge is hard to undo.
- Verdict: a wording suggestion, not a change of the rule; line 2 stays `works`. A version without extra words: "step 6 adds `--keep-worktree`; stay and confirm that…" in place of "land with `--keep-worktree`, stay there and confirm that…". I have not checked it against the text tests.

## Second re-run on 2026-12-25, at 238ff2a4

Fix range c6761df8..238ff2a4: one commit, one file, `loom-code/skills/ship/references/close-out.md`, only the keep-worktree paragraph.

- Setup check: new clone at 238ff2a4, new empty `CLAUDE_CONFIG_DIR`. All three plugins installed and enabled; 19 of 19 installed files equal the clone; manifest sync check exit 0.
- 1: re-tested — 29 of 29 rule/step pairs in order. The keep-worktree and look-up paragraphs still precede step 1.
- 2: re-tested — sentence comparison of all 19 files against 5726230c. The only new differences from capture B are in this paragraph:

| origin/main | 238ff2a4 | Judgement |
|---|---|---|
| "land with `--keep-worktree`" | "step 6 adds `--keep-worktree`" | Same command: step 6 is the only step that runs land |
| "stay there and confirm that the local trunk contains the merge commit" | "instead of step 7's return, stay there and confirm that the local trunk contains the merge commit" | Same action; it now names the step it replaces |
| "the local removals and the return to the trunk" | "the local removals and that return" | Same two items; "that return" is step 7's |
| "or that it is unconfirmed when the lookup fails" | "or unconfirmed when the lookup fails" | Same |

  When a refusal spends the request, the later land without `--close-out` is not step 6. The keep flag still applies there through `land.md`, unchanged: "When the maintainer asks to keep the worktree, add `--keep-worktree` to that land command."
- 3: re-tested — 18334 words in both versions over 19 files; close-out.md 901 before, 900 now. No rule, step or question added.
- 4: re-tested — both agent report formats identical to the base; no template, contract, `land.md` or `draft.md` change; the acceptance-question paragraph and the "Final report" section of close-out.md have the same checksum in both versions.
- 5: re-tested — the new citations "step 6" (Merge) and "step 7" (Return to the trunk) point to the right steps. Step numbers and headings are unchanged. Since the first full citation check only two files changed (`skill-retro/SKILL.md`, `close-out.md`), and neither changed a number or heading. 43 links, 0 broken.
- 6: re-tested — the same covering tests, per folder: 400 + 37 + 53 + 162 + 9 + 46 + 153 = 860 passed, 3 skipped, 0 failed. The full suite is left to the gate.

Can a reader still land early? The paragraph no longer contains an instruction to land. It only says what step 6 adds, and "Run these steps in order" follows. The reading raised in the previous re-run is closed. This is a judgement from the text: no trial was run on the new wording.

## Third re-run on 2026-12-25, at a0c75b04, after a trunk merge

a0c75b04 merges 7c0dd20d (PR #275) into the branch. Base for every comparison here: 7c0dd20d. Of the 19 files, the merge changed four: `implementer.md`, `build/references/implementation.md`, `write-plan/SKILL.md`, `write-plan/references/confirm-intent.md`. The other 15 equal the previous run. Every line was re-tested, because the merge touches the files that lines 1-6 cover.

- Setup check: new clone at a0c75b04, new empty `CLAUDE_CONFIG_DIR`. Installed and enabled: loom-code 3.128.0, loom-design 2.38.0, loom-workflow 5.47.0. 19 of 19 installed files equal the clone; manifest sync check exit 0. All three versions are above those at 7c0dd20d (3.127.0, 2.37.0, 5.46.0).
- 1: re-tested — 29 of 29 rule/step pairs in order. In the four merged files: question log 12 and carried details 17 before drafting 26; self-written-spec rule 134 and intake check 149 before step 5 at 160; dispatch rule 10 before the test-first steps at 25; input contract 12 before the baseline at 35; prose sweep 90 before commit 98.
- 2: re-tested — sentence comparison of all 19 files against 7c0dd20d. The differences are exactly those of the previous run, so every sentence #275 added is present and unreworded. Read in its new place:

| File | What #275 added | Where it is now |
|---|---|---|
| `implementer.md` | an earlier decision that needs a detour is `NEEDS_CONTEXT`; what is not a detour | still in the "Ask instead of guessing" rule, now number 9 (8 on main) |
| `build/references/implementation.md` | the main agent re-evaluates such a decision, and its three outcomes | still the last block, after both the dispatch rule and the test-first steps, as on main |
| `write-plan/SKILL.md` | "Forks you decided yourself" as four steps | unchanged, in step 5; the branch changes only step 4 |
| `write-plan/references/confirm-intent.md` | look up earlier decisions before composing; when a pinned choice may be asked again | unchanged, in item 2 of the one message |

  Gate marker counts equal the base in all 19 files.
- 3: re-tested — `LC_ALL=C wc -w`: 18787 at 7c0dd20d, 18787 at a0c75b04, 19 files. The four merged files: 1235/1235, 382/382, 1992/1993, 1363/1362. No rule, step or question added relative to main.
- 4: re-tested — both agent report formats identical to main; the acceptance-question and "Final report" text of close-out.md has the same checksum; no template, contract, `land.md` or `draft.md` change relative to main.
- 5: re-tested — 43 links, 0 broken. `confirm-intent.md:89` cites "step 5's **Forks you decided yourself**", which is at `write-plan/SKILL.md:230`, inside step 5. No text from #275 cites a rule number that the branch renumbered. The citations checked in the first run are in files the merge did not change, or still resolve.
- 6: re-tested — the same covering tests, per folder: 400 + 37 + 53 + 162 + 9 + 46 + 153 = 860 passed, 3 skipped, 0 failed. The full suite is left to the gate.
- Behaviour trial: it ran before this merge, so it does not cover the rules from #275. It was not repeated.

## Fourth re-run on 2026-12-25, at 52716365, after review round 1

Fix range a0c75b04..52716365: 859fae24, d73410a0, 52716365, plus the report commit 4e4220d2. Of the 19 files, four changed: `closing-review/SKILL.md`, `reviewer-dispatch.md`, `ship/SKILL.md`, `acceptance-tester.md`. Base: 7c0dd20d. Every line was re-tested.

**Correction to my earlier runs.** They checked reading order and sentence sets, not the paths that jump over a block. So they marked lines 1 and 2 `works` although some paths missed the outside-reviewer selection, ship §1 or the reviewer floor, and although tester step 4 could be read as overriding step 3. Those verdicts were too high. The jump table below is the check that was missing.

- Setup check: new clone at 52716365, new empty `CLAUDE_CONFIG_DIR`. Installed and enabled: loom-code 3.128.0, loom-design 2.38.0, loom-workflow 5.47.0. 19 of 19 installed files equal the clone; manifest sync check exit 0.
- 1: re-tested — 29 of 29 rule/step pairs in order, and every path in the jump table reaches its block. In `closing-review/SKILL.md` the selection block (line 118) and its gate (125) now stand before the episode limits (133) and packet preparation (137). At the base the limits (118) came first and the block (122) followed, still before packet preparation (137). The pair script uses packet preparation as its step, so it shows this pair as "before" in both versions.
- 2: re-tested — sentence comparison of all 19 files against 7c0dd20d, reading each difference:
  - `closing-review/SKILL.md`: identical sentence set; block and gate are both in §4, as at the base.
  - `acceptance-tester.md` step 4: a first run still walks every line and UI flow in order, and uses the intent when the spec is skipped. "On a re-run, only step 3's re-tested rows" says what the re-test rule already said when it came last.
  - `reviewer-dispatch.md`: "With that check skipped, dispatch the `reviewer-count` floor" restores the base rule to dispatch `data.reviewer_floor` once `reviewer-count` exits 0, which did not depend on `--check`.
  - `ship/SKILL.md`: "after §1" for an existing PR restores what the position of §1 gave at the base.
  - The other differences are those accepted in the earlier runs. Gate marker counts equal the base in all 19 files.
- 3: re-tested — 18787 words in both versions, 19 files (base/now: acceptance-tester 850/846, reviewer-dispatch 317/321, ship 690/692). The words added in 52716365 and d73410a0 restore rules the base expressed by position or by a wider sentence. None adds a rule, step or question.
- 4: re-tested — both agent report formats identical to the base; the look-up paragraph and "Final report" section of close-out.md have the same checksum; no template, contract, `land.md` or `draft.md` change.
- 5: re-tested — 43 links, 0 broken. The new citations "step 3's re-tested rows" and "after §1" point to the right places. The fixes change no step or section number.
- 6: re-tested — the same covering tests, per folder: 400 + 37 + 53 + 162 + 9 + 46 + 153 = 860 passed, 3 skipped, 0 failed. The full suite is left to the gate.
- Behaviour trial: not repeated, so it does not cover these fixes. Its S4 new-text run used the old §2 place of the selection block.

### Jump table

Checked by reading both versions, not by running an agent.

| Moved block | Paths walked | Result |
|---|---|---|
| closing-review: outside-reviewer selection | in order; §1 "continue to §3"; suite still running, so §3 first; repeat §2-4; reviewers skipped | every path to a reviewer dispatch passes the start of §4; the skip is named in the block |
| reviewer-dispatch: input check | in order; `--check` skipped; `reviewer-count` failing | floor stated for the first two; the last dispatches nobody and stops |
| closing-review acceptance: hand-over, running suite | first dispatch; re-dispatch; suite running; `acceptance-test` skipped | reached; the skip paragraph stands on its own |
| ship: tables now before §1 | publication; CI; merge of an existing PR; close-out; delivery or recovery only | §1 is named for the first three; close-out step 3 publishes, so §1 applies. Delivery or recovery only no longer passes §1 first; `delivery.md` has its own local-only rule, so no rule is lost |
| close-out: keep worktree, look-up list | in order; back to step 2; stop at step 5; refusal; obstacle; ordinary acceptance afterwards | both stand above the steps; for the last, `land.md` carries the keep flag |
| write-plan step 4: `no` branch | trigger holds; no trigger; spec exists | all go to the intake check |
| confirm-intent: question log, carried details | step 3; interview without loom-design; correction; already confirmed | reached; an already confirmed intent skips the file, as at the base |
| implementer: input contract, prose sweep | normal task; fix task | reached before the baseline and before the commit rule |
| build implementation: dispatch rule | `implementer` skipped; `tdd` skipped; fixes | each skip still removes only its own part |
| build adversarial: commands, committing a case | first dispatch; no case kept; re-dispatch | reached; the adversary reads the file first |
| acceptance-tester: re-test rule, outside directory | first run; re-run | step 4 no longer overrides step 3 |
| engineering-research: methods first | current project; external sources; experiment; existing evidence is enough | reached before any new evidence; the last needs none |
| page-mode, fidelity check, ASCII rules | in order; publish after PASS; FAIL and fix cycle; hand drawing | reached; nothing jumps past a moved block |
| discovery | dynamic search; pin-only; cancelled | reached before the steps; pin-only skips only the search |
| explore: same claim | same claim; different claims; normaliser wrote the incumbent | reached after normalising and before judging |
| skill-retro step 2; concept start time | in order | reached before dispatch and before work starts |

## Raw captures

### Capture A: rule line/step line

    loom-code/skills/write-plan/references/confirm-intent.md | **Write down every question you asked.** | base 119/14 AFTER | new 12/26 before
    loom-code/skills/write-plan/references/confirm-intent.md | **Keep a carried-details list** | base 124/14 AFTER | new 17/26 before
    loom-code/skills/write-plan/SKILL.md | When a task's rationale outgrows | base 136/151 before | new 134/149 before
    loom-code/skills/write-plan/SKILL.md | ### The intake check | base 151/162 before | new 149/160 before
    loom-code/skills/build/references/implementation.md | implementer dispatch is mandatory | base 18/14 AFTER | new 10/25 before
    loom-code/skills/build/references/adversarial.md | Committing a case: | base 75/64 AFTER | new 88/99 before
    loom-code/skills/build/references/adversarial.md | ## Commands | base 103/64 AFTER | new 52/99 before
    loom-code/skills/closing-review/SKILL.md | a second vendor is selected by | base 122/111 AFTER | new 111/126 before
    loom-code/skills/closing-review/SKILL.md | <!-- gate: review.external-dispatch --> | base 129/116 AFTER | new 118/131 before
    loom-code/skills/closing-review/references/reviewer-dispatch.md | Dispatch nobody until it exits 0 | base 31/34 before | new 30/35 before
    loom-code/skills/closing-review/references/acceptance.md | On every dispatch, tell | base 30/7 AFTER | new 8/24 before
    loom-code/skills/closing-review/references/acceptance.md | Until the suite ends, write nothing | base 39/20 AFTER | new 17/37 before
    loom-code/skills/ship/SKILL.md | | close-out | | base 78/73 AFTER | new 44/45 before
    loom-code/skills/ship/SKILL.md | | close-out | | base 78/20 AFTER | new 44/53 before
    loom-code/skills/ship/references/close-out.md | When the maintainer asked to keep the worktre | base 44/11 AFTER | new 9/27 before
    loom-code/skills/ship/references/close-out.md | look up every item listed here | base 65/11 AFTER | new 17/27 before
    loom-code/skills/engineering-research/SKILL.md | [source policy](references/source-policy.md) | base 69/26 AFTER | new 30/35 before
    loom-code/agents/acceptance-tester.md | When the station hands you a directory | base 72/43 AFTER | new 26/52 before
    loom-code/agents/acceptance-tester.md | **After a fix, re-test only | base 59/39 AFTER | new 41/48 before
    loom-code/agents/implementer.md | ## Input contract | base 103/12 AFTER | new 12/35 before
    loom-code/agents/implementer.md | **Sweep your own prose edits.** | base 84/67 AFTER | new 90/98 before
    loom-workflow/skills/loom-visualization/references/fidelity-check.md | ### What gates | base 78/42 AFTER | new 42/64 before
    loom-workflow/skills/loom-visualization/references/page-mode.md | The provenance note should name the source | base 371/191 AFTER | new 212/220 before
    loom-workflow/skills/loom-visualization/references/ascii-execution.md | Width rules the checks | base 42/3 AFTER | new 3/12 before
    loom-workflow/skills/skill-on-demand/references/discovery.md | Record discovery, location, suitability | base 31/25 AFTER | new 9/35 before
    loom-workflow/skills/second-opinion/references/explore.md | **degrade to a single leg** | base 69/59 AFTER | new 52/61 before
    loom-workflow/skills/skill-retro/SKILL.md | Preview selected session evidence | base 23/23 AFTER | new 23/23 before
    loom-workflow/skills/skill-retro/SKILL.md | [runtime protocol] | base 23/23 AFTER | new 23/23 before
    loom-design/skills/prototype/references/concept.md | Record the start time | base 7/6 AFTER | new 5/7 before
    29 29

### Capture B: sentence comparison (- base, + change)

    19
    == loom-code/agents/acceptance-tester.md sentences 75 -> 75
    == loom-code/agents/implementer.md sentences 137 -> 137
    == loom-code/skills/build/references/adversarial.md sentences 101 -> 101
    == loom-code/skills/build/references/implementation.md sentences 19 -> 19
    == loom-code/skills/closing-review/SKILL.md sentences 117 -> 117
    == loom-code/skills/closing-review/references/acceptance.md sentences 27 -> 27
      - The tester's steps 6-7 govern the suite row and what is re-tested.
      - When the suite passes, place them at the paths above and commit them.
      + The tester's steps 3 and 7 govern what is re-tested and the suite row.
      + When the suite passes, place them at the paths below and commit them.
    == loom-code/skills/closing-review/references/reviewer-dispatch.md sentences 26 -> 27
      - Only when it exits 0 with `status:
      - passed`, dispatch `data.reviewer_floor` fresh-context reviewers with distinct agent identities.
      - On any other result dispatch no reviewer, assume no default floor, report the diagnostic and its suggested step without acting on it, and stop:
      + Unless it exits 0 with `status:
      + passed`, dispatch no reviewer, assume no default floor, report the diagnostic and its suggested step without acting on it, and stop:
      + `reviewer-count` gives that floor;
      + each reviewer is fresh-context with a distinct agent identity.
    == loom-code/skills/engineering-research/SKILL.md sentences 167 -> 167
      - ## Research method and source selection
      + ## Repository research
    == loom-code/skills/ship/SKILL.md sentences 65 -> 65
      - For publication, prepare and validate the text, open or reuse the PR once, then observe CI.
      + For publication, complete §1, prepare and validate the text, open or reuse the PR once, then observe CI.
    == loom-code/skills/ship/references/close-out.md sentences 66 -> 66
      - Then run these steps in order without asking another question, unless a stop below applies, and note each step's observed result.
      + Run these steps in order without asking another question, unless a stop below applies, and note each step's observed result.
    == loom-code/skills/write-plan/SKILL.md sentences 193 -> 193
      - **`no`** — go to step 5.
      - When a task's rationale outgrows its Risk line, a carried-details list is non-empty, or this station already wrote `docs/loom/<change-id>/spec.md`, read `references/self-written-spec.md` and follow it.
      - then go to the intake check below.
      + **`no`** — When a task's rationale outgrows its Risk line, a carried-details list is non-empty, or this station already wrote `docs/loom/<change-id>/spec.md`, read `references/self-written-spec.md` and follow it.
      + Then go to the intake check.
      + then go to the intake check.
    == loom-code/skills/write-plan/references/confirm-intent.md sentences 136 -> 136
      - **Keep a carried-details list** too:
      + **Keep a carried-details list**:
    == loom-design/skills/prototype/references/concept.md sentences 24 -> 24
    == loom-workflow/skills/loom-visualization/references/ascii-execution.md sentences 37 -> 37
    == loom-workflow/skills/loom-visualization/references/fidelity-check.md sentences 84 -> 84
    == loom-workflow/skills/loom-visualization/references/page-mode.md sentences 254 -> 254
    == loom-workflow/skills/second-opinion/references/explore.md sentences 63 -> 63
    == loom-workflow/skills/skill-on-demand/references/discovery.md sentences 52 -> 52
    == loom-workflow/skills/skill-retro/SKILL.md sentences 95 -> 95

### Capture C: words, base then change

         850      850 loom-code/agents/acceptance-tester.md
        1180     1180 loom-code/agents/implementer.md
         897      897 loom-code/skills/build/references/adversarial.md
         213      213 loom-code/skills/build/references/implementation.md
        1187     1187 loom-code/skills/closing-review/SKILL.md
         407      409 loom-code/skills/closing-review/references/acceptance.md
         317      317 loom-code/skills/closing-review/references/reviewer-dispatch.md
        1817     1814 loom-code/skills/engineering-research/SKILL.md
         690      692 loom-code/skills/ship/SKILL.md
         901      900 loom-code/skills/ship/references/close-out.md
        1812     1813 loom-code/skills/write-plan/SKILL.md
        1314     1313 loom-code/skills/write-plan/references/confirm-intent.md
         253      253 loom-design/skills/prototype/references/concept.md
         403      403 loom-workflow/skills/loom-visualization/references/ascii-execution.md
         989      989 loom-workflow/skills/loom-visualization/references/fidelity-check.md
        3128     3128 loom-workflow/skills/loom-visualization/references/page-mode.md
         670      670 loom-workflow/skills/second-opinion/references/explore.md
         451      451 loom-workflow/skills/skill-on-demand/references/discovery.md
         855      855 loom-workflow/skills/skill-retro/SKILL.md
