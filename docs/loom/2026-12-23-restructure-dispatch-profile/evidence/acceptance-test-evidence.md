# Restructure the dispatch profile guidance — acceptance test evidence

Tried on 2026-12-23, in a clean copy of the project at c23d2aebeeaaf248f6e902d97a86e13d63d9f18e.
The numbered sections record the first run, at d755bbffd32484f21ba09228987a2f35a3781fe0. The re-run at the
current commit is the last section; its figures replace the earlier ones.
Base for every comparison: 6c5b01d8a (origin/main), in a second clean clone.

## Setup
- How I tried it: `git clone --no-hardlinks`, detached checkout of each commit. Then the README's Claude Code route with an isolated `CLAUDE_CONFIG_DIR`: `claude plugin marketplace add <clone>`, `claude plugin install loom-code@loom`, `claude plugin list`.
- What came back: "Successfully installed plugin: loom-code@loom", version 3.118.0, enabled. From the installed copy, `scripts/loom-python --ready --script dispatch_profile.py` answered an `initial` and a `host-rejection` event, exit 0 each. `--ready` was used instead of `--repair` so the user's runtime cache was not written.
- Clean clone and main checkout both showed an empty `git status --short` afterwards.

## 1. 第一次派工前要讀的派工說明，比修改前少至少 40%（修改前 871 字）。
- How I tried it: `len(text.split())` in Python on each station's files, base and new.
- What came back: base `dispatch-profile.md` 871; new `dispatch-profile.md` 503 (-42.3%); new `dispatch-failure.md` 432. Same numbers in write-plan, build, closing-review.
- Nothing requires `dispatch-failure.md` before a first dispatch: its links come from the last paragraph of `dispatch-profile.md` (lines 83-85) and from the failure paragraph of `convergence.md` (line 47).

## 2. 派工前的說明依實際順序排列：判斷工作、填寫資料、執行計算、套用結果；同一條規則只完整說明一次。
- How I tried it: listed `##` headings; split both new files into sentences and counted repeats.
- What came back: `Judge the task`, `Fill in the event`, `Run the resolver`, `Apply the result`. Repeated sentences within or across the two files: none.

## 3. agent 執行失敗或結果不合格時，會在重派之前讀到回報與重派的規則；能不能重派、換成哪個模型和強度，結果都和修改前相同。
- How I tried it: ran base and new `dispatch_profile.py` on the same inputs: 16 named events through stdin, then all 26,112 combinations of profile, failure kind, trigger, count, completed, success and conforming. `diff -r` of the two `scripts/` folders. Then walked the cases below using only the new text.
- What came back: `diff -r` empty; 0 of 16 and 0 of 26,112 different.

| Case | New text leads to | Resolver answer (base = new) | Same as base text |
|---|---|---|---|
| capability-quality failure, standard/medium | profile:83 -> failure "After execution", feed back | dispatch frontier/medium, `next_redispatch` 1 | yes |
| malformed response | same, `conforming: false` | dispatch same pair, `next_redispatch` 1 | yes |
| executor dies mid-run | failure file is read; the feed-back duty names completed attempts only, so none is sent; `convergence.md` allows a reviewer one retry | if sent: `execution-failed`, `no-legal-redispatch` | yes |
| accepted, later found wrong (frontier/low) | profile:83 "later found wrong"; failure:22-24 | dispatch frontier/medium | yes |
| later unsettled, contradictory conclusions (frontier/medium) | profile:83 "or unsettled" | dispatch frontier/high | yes |
| conforming NEEDS_REVISION | `convergence.md`: not a dispatch failure, defects to Build | none sent; base got `execution-succeeded` | yes, minus the dropped call |
| plain success | pointer does not apply | none sent; base got `execution-succeeded` | yes, minus the dropped call |

- Limit: the walk is my own reading. No agent was dispatched to fail for real.

## 4. 執行環境拒絕指定的模型或強度時，處理結果和修改前相同。
- How I tried it: `host-rejection` events, first and repeated, inheritance guaranteed and not, on both commits.
- What came back: first: `dispatch`, `overrides` null, `inherited` (or `host-default/unverified`), count unchanged. Repeated: `execution-failed`, `host-rejection-repeated`. Identical. The three rule sentences moved verbatim.
- Limit: no real host was made to reject a profile.

## 5. 同一份工作最多重派兩次的上限仍然有效，計算次數的方式不變。
- How I tried it: `after-execution` with `completed_redispatches` 1 and 2; compared the count rules.
- What came back: at 1: `next_redispatch` 2. At 2: `execution-failed`, `no-legal-redispatch`. The `completed_redispatches` bullet is verbatim at profile:51-54; the `next_redispatch` rule is verbatim at failure:46-47. As before, `initial` at 2 still answers `dispatch`, which the text warns about.

## 6. agent 成功完成時，不必再執行計算程式；審查者給出「需要修改」的結論仍然算完成審查，不算派工失敗。
- How I tried it: searched both files and `convergence.md` for any remaining duty to feed back a success.
- What came back: none. failure:22 covers completed attempts that are "unsuccessful or non-conforming". `convergence.md` says a conforming `NEEDS_REVISION` is "a successful review assignment" and "not a dispatch failure", and its report duty now says "completed, failed host-native attempt".
- For a plan-stage spec review, `self-written-spec.md` still sends NEEDS_REVISION fixes back to the same reviewer; that text is unchanged.

## 7. 除了第 6 條取消的步驟，修改前的每一條規則都能指出修改後在哪裡，或由哪一條留下的規則承接；沒有新增規則、步驟或要問使用者的問題。
- How I tried it: split the base file into 68 sentences and headings, and looked for each one verbatim in the two new files; compared JSON examples as parsed objects and command blocks as text; read the `convergence.md` diff.
- What came back: 65 of 68 verbatim. The other three:
  - `## Initial event` -> `## Fill in the event`
  - `## Task classification` -> `## Judge the task`
  - "Feed back every completed host-native result, including a successful final attempt, ..." -> "Feed back every completed attempt that is unsuccessful or non-conforming, including one accepted first and later found wrong, ..."
- All 3 JSON examples and the command block are equal. New text: the pointer at profile:83-85, the opening of the failure file, two headings. No new user question.
- Why partly: the third rewrite also dropped "host-native". `closing-review/SKILL.md:76` uses this guide for a second-vendor reviewer too, so a failed outside review now literally falls under the feed-back duty, which the base limited to host-native results. The commit messages do not list this change of scope.
- Effect: at most one extra resolver call. `convergence.md` ("For an outside reviewer, follow the external-dispatch procedure instead") and `external-dispatch.md` (every repeat is a newly authorized review, asked of the user) still decide any retry.

## 8. 寫計畫、實作、審查三站讀到的派工規則仍然相同，在 Claude Code、Codex、Antigravity CLI、OpenCode 上都找得到。
- How I tried it: `shasum` of all copies in the clone and the installed plugin; resolved every link to either file from its own file; looked for the resolver two directories above each station.
- What came back: `dispatch-profile.md` b58236441db1 and `dispatch-failure.md` 4333c31664be in all three stations, clone and install. All 10 links resolve inside their own skill folder. `scripts/loom-python` and `scripts/dispatch_profile.py` found from all three stations.
- Not checked live: Codex, Antigravity CLI and OpenCode were not started. For these, only file layout and path resolution were checked, plus the repository's OpenCode loader test (passed).

## Automated tests
- Complete package suite: stopped on d755bbffd because the fix changed the content; rerun on c23d2aebe, see below. Its command is `scripts/run_package_tests.py --loom-family`. I did not run it.
- Tests I ran, in the clean clone with pytest: `test_dispatch_profile_contract.py`, `test_dispatch_profile_resolver.py`, `test_review_convergence_contract.py`, `test_write_plan_station_text.py`, `test_opencode_loader.py` (loom-code/tests), `test_skill_capability_boundaries.py`, `test_skill_folder_flatness.py`, `test_sync_codex_manifests.py` (tests).
- What came back: 367 passed, 3 skipped. The skips are `test_sync_codex_manifests.py:588`, "set LOOM_AGY_LIVE=1 to run the real agy CLI".

## Constraints
- Lines, `git diff --numstat` over loom-code/skills, loom-code/scripts, loom-code/tests and tests: 431 added, 433 deleted (net -2). Changelog, README, manifests and the change's own intent and plan are not in this count.
- No file named `*adversar*` changed.

## Re-run on 2026-12-23, at c23d2aebeeaaf248f6e902d97a86e13d63d9f18e
Fix range d755bbffd..c23d2aebe: restores "host-native" in the feed-back sentence and the pointer (three copies each) and in the CHANGELOG entry. All eight lines were tried again in the clean clone, with the same scripts.

- 1: re-tested — word count on all three stations: first read 504 (base 871, -42.1%), failure file 433.
- 2: re-tested — same four headings in order; no repeated sentence within or across the two files.
- 3: re-tested — 0 of 16 named events and 0 of 26,112 combinations differ from base; `git diff 6c5b01d8a -- loom-code/scripts` empty. Walked the seven cases of section 3 again with the new wording: same outcomes. A failed outside review no longer falls under the pointer or the feed-back duty, as in the base.
- 4: re-tested — first and repeated `host-rejection` identical to base; the rejection trigger and rules are unchanged.
- 5: re-tested — count 1 gives `next_redispatch` 2; count 2 gives `no-legal-redispatch`; count rules verbatim.
- 6: re-tested — the feed-back duty is "every completed host-native attempt that is unsuccessful or non-conforming"; no duty covers a success. The `convergence.md` sentences on `NEEDS_REVISION` are still in place.
- 7: re-tested — all 68 base sentences and headings compared again: 65 verbatim, two renamed headings, one rewritten sentence. Clause by clause, that sentence now differs from the base only by dropping successes (line 6) and by naming work accepted first and later found wrong, which the base covered as a completed result. `convergence.md` diff read again: scope is host-native there too. JSON examples and command block equal. No new rule, step or user question. The earlier finding is closed.
- 8: re-tested — new isolated Claude Code install: `dispatch-profile.md` 9115c26cb00a and `dispatch-failure.md` cfcfb396f09d in all three stations, clone and install; all 10 links resolve inside their own skill folder; resolver found and run from the install, exit 0. Codex, Antigravity CLI and OpenCode still not started.
- Tests: same eight files, 367 passed, 3 skipped (same reason). Complete suite: passed on c23d2aebe in the main checkout (207 s, reported by the main agent).
- Lines: 431 added, 433 deleted (net -2). No `*adversar*` file changed.
