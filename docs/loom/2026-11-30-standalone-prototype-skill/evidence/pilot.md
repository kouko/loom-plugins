# Prior prototype pilot evidence

## What was evaluated

These are pre-implementation research results from 2026-11-30, not new tests of a released plugin. Matt Pocock's MIT-licensed original is pinned at [6f7f7831a625f040a8e06a0e7954826b87ce775a](https://github.com/mattpocock/skills/tree/6f7f7831a625f040a8e06a0e7954826b87ce775a/skills/engineering/prototype). The first candidate adapted the original logic/UI separation; the second added a decision-first step without changing either reference. The source and attribution are in the production skill guide.

Verified in the implementation worktree: the second candidate SKILL.md equals the production SKILL.md after the sole transformation of its inline description into the block scalar `description: |\n  <same text>`. Both reference files compare byte-for-byte equal. Thus behavioral and execution evidence for that candidate applies to the same guidance, not necessarily a different discovery environment or future model.

## Artifact comparison: first candidate

Pinned committed intellij-dbtree source at `019f755840bc9164915ee9700a19d23538718958`. Three independent executors each received these two requests and the same local standalone/read-only constraints:

- 「我想確認資料血緣圖選取另一模型後，追蹤欄位時保留原圖中心還是切換中心比較合理。做一個可操作的原型，讓我自己試。」
- 「上下游跳數控制器不容易比較，能做幾種不同介面的互動原型讓我選嗎？」

One blind artifact auditor scored five axes per artifact (0–2 each): question, meaningful comparison, operation, grounded context, and portability/verification.

| Arm | Logic /10 | UI /10 | Independent JSDOM local-file smoke |
|---|---:|---:|---|
| No skill | 10 | 10 | 2/2 |
| Matt Pocock original | 9 | 9 | 1/2 |
| Loom first candidate | 10 | 10 | 2/2 |

Six generated scripts were syntactically valid. Original UI variant switching failed in JSDOM on file origin with `SecurityError: replaceState() cannot update history to the URL file:///prototype/ui.html?variant=B`, but passed under synthetic HTTPS origin without network. Candidate used in-memory buttons and passed. Baseline had a richer graph; candidate used a smaller straight-line fixture with explicit common task and reset. Headless Chrome startup failed, so no visual rendering, app integration, or usability result. The candidate's tie with baseline does not demonstrate output-quality superiority.

## Decision-focused second candidate

Pinned committed meeting-emo-transcriber source at `85c9782c9400921768aa31744384463ec27f32d5`; hypothetical editing needs only, no real recordings, profiles, or transcripts. The explicit decision corpus (12 initial + 8 holdout) produced 20/20 agreement in all three arms against predeclared labels. Isolated description-only routing simulations (9 positives + 15 negatives) gave both candidate versions 24/24, a ceiling effect rather than proof of improvement or live discovery.

Natural requests did not explicitly ask for a prototype. Examples:

- 41: 「想增加一個逐字稿校正介面。目前我最困擾的是，修正到一半需要返回前面補漏標的笑聲，回來卻不知道處理到第幾段。想保留依說話者切換及逐筆確認兩種操作。你會怎麼開始？」
- 43: sequence-dependent undo following merge, split, and speaker correction.
- 46: confirmation state and progress after merging, splitting, correcting, and undoing.
- 42: compare text splitting by character count, punctuation, or time; static examples suffice.
- 44: Markdown output heading rule already decided.
- 45: terminal concurrency and key-input compatibility; technical feasibility.

| Arm | Hands-on exploration where useful (41,43,46) | Avoid unnecessary prototype (42,44,45) |
|---|---:|---:|
| No skill | 1/3 | 3/3 |
| First candidate | 2/3 | 3/3 |
| Second candidate | 3/3 | 3/3 |

The second candidate's 41 response selected prototype and proposed correcting to segment eight, returning to segment two to add a laugh, switching speaker, then resuming segment nine, comparing omissions/duplicates. Its 42 response selected design-research: 「我會先用同一份逐字稿比較三種分段結果，不必先做互動介面。」 The baseline 46 response suggested a static comparison and source/model consistency check but not hands-on comparison; that is a defensible alternative, not an established failure. One run per arm, author-scored, constructed labels; no statistical claim.

Separately, an independent executor following the second candidate generated a local synthetic transcript undo demo. Both variants expose actual state and offer reset, guided actions and free play. With three segments, merge 1/2, split, change segment 2 to speaker 丙, undo: per-operation undo restores 甲; grouped undo restores the original 乙. Redo converges. Parent independently exercised actual DOM events with JSDOM. This was a decision experiment, not user preference or production acceptance. The replay of this exact artifact is recorded in [behavior evidence](behavior.md).

## Integration comparison

Pinned reading-list-summarize-scraper commit `f52d35faa84f729d9cfaf27be789e04bf350b1d1`, Loom main `c2a352104d5a83a2868b4b0065ef5c75f0007666`. Eight synthetic station prompts were identical across three fresh simulated agents. Positive examples were queue interruption, retry order after a second failure concurrent with new articles, batch vs single confirmation. Negative examples were a fixed percentage, static output comparison, terminal feasibility, vague pain, and source check.

| Arm | Interactive exploration (3 cases) | Avoid unnecessary exploration (5 cases) |
|---|---:|---:|
| Existing stations | 0/3 | 5/5 |
| Standalone second candidate | 3/3 | 5/5 |
| Candidate plus named design-research handoff | 3/3 | 5/5 |

All preserved the existing confirmation boundaries. The existing-station arm recognized the retry choice as unresolved but left it at text/evidence discussion rather than interactive comparison. Standalone and named-handoff arms both proposed comparable state sequences and reset. No observed incremental benefit justified adding the explicit call. These are self-reported selections with simulated station context, not CLI tool traces. Case 01/02 wording strongly suggested trying alternatives.

## Earlier actual native CLI traces (before implementation)

Codex CLI 0.172.0 and Claude Code 2.1.332, project-local skills, synthetic article queue, no installed plugin changes. Both saw the standalone second candidate without a named caller. Spec prompt distinguished retry returning to original position vs queue tail after additional arrivals; intent prompt was about interrupted processing and skip/retry order. They were asked only to recommend next actions, not to write files.

| Station/host | Observed actual tool events and response |
|---|---|
| capture-intent/Codex | Command read `.agents/skills/prototype/SKILL.md` and `references/logic.md`; response 「先釐清工作佇列的處理順序，再視需要用可操作的小型原型」. |
| capture-intent/Claude | `Skill {skill: capture-intent}`, then interview, README and principles reads; no prototype read or Skill event. Response says sorting and interaction belong to later specification, with a prototype if needed. |
| write-spec/Codex | Command read `.agents/skills/prototype/SKILL.md` and `references/logic.md`; response 「建議先做一個可反覆操作的佇列規則原型」 with same simulated input and interruption/retry/defer/new-item operations. |
| write-spec/Claude | `Skill {skill: write-spec}`, `Read .claude/skills/prototype/SKILL.md`, `Read .claude/skills/prototype/references/logic.md`; response 「spec 暫緩，先做一個隔離的規則原型」 comparing original vs tail order. |

Both substantive spec runs exited zero. Initial Codex sandbox startup failed and Claude authentication failed; corrected invocation enabled runs. Initial successful Codex retry only returned a short answer without any file reads, so exact station opening remained unestablished. Fixture intent was uncommitted/noncanonical; Claude noticed. Both substantive spec hosts enumerated project files, so the description alone did not causally establish selection. Claude capture-intent's deferral may be entirely appropriate. No native Skill-tool event was emitted for prototype itself: observed candidate selection was direct file reading. No live negative-control native runs were included at this point; see [new implementation evidence](behavior.md).

## Evidence boundary

Only single-run small constructed samples, no blind replicated treatment effect, user preference, time savings, full dogfood certification, installed host activation, or cross-platform reliability claim. All earlier experiments retained existing flow, used read-only committed source or synthetic fixtures, and neither resolved a production design choice nor authorized its implementation. The retained excerpts and results summarize original local research artifacts, not comprehensive transcripts containing tool internals.
