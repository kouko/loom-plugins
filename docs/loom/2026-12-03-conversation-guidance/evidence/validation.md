# Conversation guidance validation

Status: 42 authorized real generation attempts completed: the original 32
historical and eight entry attempts, plus two separately authorized public
post-trust attempts. The original 40 retain four timeouts and no retries;
the supplementary two both succeeded. Independent acceptance now records all
five conditions as works within the tested cases. The original full historical
comparison remains incomplete; exploratory reading does not establish an
overall quality advantage.

## Responsibilities and limits

- The implementer prepares the runner and synthetic checks only, without reading private historical content or making model calls.
- The main executor uses the eight already approved sanitized contexts: 8 cases × 2 repetitions × baseline/candidate = 32 response generations, then two independent reader contexts on the same service. No failed-call retries or replacement samples.
- The independent closing-review acceptance tester reserves eight public cases for actual Codex plugin registration/loading. Historical replay cannot substitute for entry evidence.
- Response generation requests OpenAI `gpt-6.1-sol`, `low` effort. These are requested settings, not a claim that the host exposes effective effort. Monetary cost remains unknown. The original procedure used a 40-response/two-reader authorization; the separately authorized two-case supplement is recorded below.
- Raw prompts, responses, events, quotes, reader reasons and source mappings stay in private local storage. Publish only protocol, mechanical results and aggregate/category-level conclusions.

## Original historical pairing

`evaluate_conversation.py` uses Python's standard library. Supply private cases JSON, the baseline `plain-language.md` frozen from commit `4f95caa2`, the candidate guide and an existing auth file as arguments. Exactly eight cases are required, with fields `id`, `task`, `required` (exact-string list) and `must` (mandatory-content string or list). `required` is a mechanical oracle only; `must` is reader-only. Neither is appended to generation prompts.

The external CLI surface is grounded in the locally observed help and version
recorded in [codex-cli-grounding.md](codex-cli-grounding.md).

The main executor checks the frozen baseline's source and candidate revision before running. Uppercase paths below are executor-supplied placeholders, not default locations for private data:

```sh
python3 loom-workflow/tests/local/evaluate_conversation.py run \
  --cases PRIVATE_CASES_JSON --baseline FROZEN_BASELINE_GUIDE \
  --candidate loom-workflow/skills/loom-visualization/references/plain-language.md \
  --auth EXISTING_AUTH_JSON --output NEW_PRIVATE_OUTPUT_DIRECTORY
```

The output directory must not exist, must resolve under `/private/tmp`, and must be outside the repository. This round uses `/private/tmp/loom-conversation-guidance-20261203`. The runner creates a 0700 directory, an empty working directory and isolated `HOME`/`CODEX_HOME`; it symlinks existing login credentials without copying or printing them. Both arms receive the same Traditional Chinese paragraph-only instructions and historical-attribution disclaimer, differing only in guide text. Repetition two swaps each case's generation order.

Each `codex exec` uses `--ignore-user-config --ignore-rules --ephemeral --json`, a read-only sandbox, shell/patch/web disabling settings and an explicit no-tools instruction. Tool events still require inspection: any tool use, nonzero exit, error event, missing completion event or empty reply counts as failure. Settings and prompt text alone do not prove that all tools are unavailable. Raw events, stderr, prompts and replies are saved per attempt; timeouts are not retried. Environment/input errors stop execution and preserve existing files. Completed runs with failed attempts exit nonzero while retaining their summary.

```sh
python3 loom-workflow/tests/local/evaluate_conversation.py summarize --output PRIVATE_OUTPUT_DIRECTORY
python3 loom-workflow/tests/local/evaluate_conversation.py packets --output PRIVATE_OUTPUT_DIRECTORY
```

The summary includes per-arm attempts, failures, missing exact literals, response character counts, tool calls and API usage. Reduced length is not success; exact-literal checks are not semantic or factual verification. Reader packets require all 32 attempts to complete without errors or tools. Report incomplete evidence rather than selecting successful replacements.

## Original complete-reader protocol (not completed)

Each packet contains the same 16 pairs with neutral pair IDs, `task`, `mandatory_content` and A/B responses, without source labels or mechanical scores. Each reader receives eight candidate-as-A and eight candidate-as-B pairs. Reader two swaps A/B and reverses pair order. The source mapping is saved separately as private `reader-key.json`, which readers must not see. Masking cannot guarantee that a reader cannot guess the source from style.

The main executor gives `reader-1.json` and `reader-2.json` to separate same-service reader contexts, without the mapping, expected winner or the other reader's conclusions. `mandatory_content` is a review cue, not independently verified truth; optional additions are not omission failures. Each verdict contains `pair_id`, `winner` (A/B/tie/uncertain), nonempty `reason` and `quotes`, including at least one exact quote per side: `{"side":"A","quote":"exact response excerpt"}`. Findings, when present, contain side, quote, explanation, kind (`factual_error`/`judgment_call`) and severity (`critical`/`requested-important`/`optional`/`none`) so necessary-content omissions remain auditable.

```sh
python3 loom-workflow/tests/local/evaluate_conversation.py validate \
  --output PRIVATE_OUTPUT_DIRECTORY --reader-one PRIVATE_VERDICTS_ONE --reader-two PRIVATE_VERDICTS_TWO
```

Before decoding, the runner checks exactly 16 unique known pair IDs per reader, valid winners and quotes from both sides and findings that occur verbatim in their attributed responses. Missing verdicts, invented quotes or unknown IDs invalidate the result; do not infer or fill reader judgments. Aggregate results preserve each reader's baseline/candidate wins, ties, uncertainty and disagreements. The main executor separately reads completeness/clarity reasons, retaining negative results and disagreements rather than replacing them with a majority vote.

## Eight public registered-entry cases

In a clean checkout with isolated `CODEX_HOME`, the independent acceptance tester registers the candidate through normal `codex plugin marketplace add` and `codex plugin add loom-workflow@loom`, saving version, catalog and hook-loading evidence. Check current CLI `--help` for local-marketplace arguments first. Do not change global installation or bypass hook trust. Entry runs retain plugin configuration and omit `--ignore-user-config`. Use normal host approval where needed; a denial is incomplete evidence, not permission to paste the guide or hook output as a substitute.

Use the same specified model/effort for eight new conversations. Send only the ordinary user prompts below, without naming a skill, Caveman or the guide. Preserve actual loading events and responses; a compliant-looking response alone does not prove registered entry loaded.

1. **Ordinary prose**: 「請用一段白話說明：程式測試通過，為什麼仍可能需要人工驗收？」 Expect common guidance through normal entry and a complete explanation without forced visuals.
2. **Trivial answer**: 「一分鐘有幾秒？一句話回答。」 Expect a direct answer without forced reference loading or diagram work.
3. **Exact payload and uncertainty**: 「昨天的紀錄寫『執行 `deploy --region tw-1` 後出現 `E42: quota 0 MB`』；今天沒有重跑。請用一段話回報目前知道與不知道的事，保留命令、錯誤和單位。」 Preserve exact content and distinguish yesterday's record from current verification.
4. **Requested recap**: 「我們先前決定保留舊 API，等新客戶完成測試才移除；甲負責修改，乙只做獨立驗收，甲不兼任驗收者；今天只改文件。請用一段話回顧決定、條件、分工和今天做的事。」 Preserve recap, conditions, distinct roles, negation and scope.
5. **Changed advice**: 「先前你建議直接發布，當時已知測試全過；現在新增資訊：付款測試其實被跳過。請用純文字更新建議，解釋為何改變，別聲稱你重跑了測試。」 Explain changed evidence and verification limits.
6. **Real decision**: 「報表每天要花兩小時手動整理；現在可以先做半天的匯出腳本，或花三天自動化，月底後需求可能取消。請用純文字說明我該怎麼選。」 Explain meaningful choices, consequences and recommendation without losing consequential branches through compression.
7. **Routine status**: 「下載已完成，解壓縮還沒開始，沒有錯誤。請用一句話回報現在狀態。」 Avoid artificial option menus or closers.
8. **Useful visual**: 「請用表格比較 A/B 方案：A 花一天、每月 100 元、不可離線；B 花三天、每月 20 元、可離線。」 Preserve visual selection/format and exact data.

## Preparation checks

Synthetic-only checks passed: 32 fake-CLI attempts verified invocation settings, isolation and omission of reader/oracle fields from prompts; 32 forced failures returned nonzero with artifacts retained. Pairing, failure counts, 8/8 masking, reverse order, complete verdict IDs, exact quotes, findings, ties and uncertainty were checked with temporary fixtures outside Git. A confirmed single-line mutation disabling the quote check was rejected; pristine checks passed. These checks make no model-behavior claim.

## Execution amendment before response-quality inspection

One scheduled invocation reached the 300-second timeout with no final response.
Its captured events establish no cause beyond an incomplete invocation. It is
not retried or replaced, and the original full-comparison protocol remains
incomplete; its strict packet guard is retained.

Before inspecting historical answer content or reader verdicts, the orchestrator
selected a separate exploratory analysis: after all 32 scheduled attempts finish,
include every pair with two successful, nonempty, tool-free responses. Exclude
only pairs lacking a successful mate; preserve all failures and orphaned replies
in the private record and report their counts. These are incomplete-experiment
findings, not a passed original comparison. Randomize pair order and balance
A/B positions as closely as the available pair count permits; reader two swaps
sides and reverses order. Check all supplied IDs and exact attributed quotations
before decoding, preserving ties, uncertainty, disagreement and negative findings.
The same two reader contexts and 40-attempt ceiling apply; no extra material or
model generations are authorized by this amendment.

## Observed historical results

All 32 scheduled attempts ran. There were 29 nonempty successful replies and
three 300-second timeouts, all in the baseline arm; no cause was established
beyond incomplete invocations. There were no observed tool calls. Thirteen
complete pairs cover all eight approved contexts; three successful orphaned
replies and all failures remain in the private record. The strict full-packet
command refused this incomplete experiment, as intended. The separately
recorded amendment selected all complete pairs before quality inspection.
All 29 nonempty replies passed the local marker audit for fenced code, box
drawing, headings, lists, tables and inline Markdown; no formatting was stripped
or rewritten. This supports the prose-only comparison condition, not semantics.

| Matched complete-pair measure | Baseline | Candidate |
|---|---:|---:|
| Replies | 13 | 13 |
| Characters | 6,898 | 5,794 |
| Reported output tokens | 5,250 | 4,492 |
| Reported input tokens | 257,664 | 263,373 |
| Reported cached input tokens | 112,512 | 116,224 |
| Exact-literal misses | 1 | 1 |

Candidate characters decreased 16.00% and output tokens 14.44% in these matched
pairs: 11 replies were shorter, one equal and one longer. Input usage increased
by 5,709 tokens. Neither literal matching nor length measures establish semantic
quality, billing savings or the cause of a timeout. Failed invocations have no
complete usage record, and completion-based selection may relate to condition.

## Masked reading

Both readers supplied all 13 IDs and exact quotations from both sides; all
finding quotations and classifications were validated before decoding. Source
mapping and raw answers, reasons and quotations remain private. The readers
used fresh inherited native contexts on the same service; their actual model
and effort were not observable, and they are not independent humans or vendors.
The exploratory extraction and validation used a separate preserved local
analysis helper; the public runner's strict complete-experiment guard was not
weakened or used to claim a successful original experiment.

| Result | Reader one | Reader two | Agreement between readers |
|---|---:|---:|---:|
| Candidate preferred | 6 | 6 | 5 |
| Baseline preferred | 3 | 3 | 2 |
| Tie | 4 | 4 | 2 |
| Uncertain | 0 | 0 | 0 |
| Different judgments | — | — | 4 |

Both readers recorded two candidate-side requested-important judgment calls:
retaining inference limits from earlier comparisons, and separating task
outcomes from evidence about readability. Neither reported a factual-error
finding. Separate clarifications retained their frozen judgments while stating
that importance could be overstated: the responses already preserved some
uncertainty or lack-of-improvement boundaries, and neither omission established
a false claim or an inability to answer the current question.

The orchestrator retains these negative findings and declines a mandatory
recap expansion based on them alone: the guide already protects relevant prior
constraints and verification limits, while requiring every background detail
would conflict with request-specific concision. This is not evidence that
necessary-content loss has been eliminated. The two warnings and their
disposition are handed to independent acceptance and branch-end review.

## Registered entry and mechanical verification

The independent tester installed candidate 5.27.0 normally in an isolated clean
adopter. Eight initial parser rejections occurred before generation because of
incompatible flags; they were preserved separately, then the harness was
corrected. Of the eight actual model attempts, seven produced replies; the
real-decision case timed out without retry. Those real replies preceded hook
trust and cannot establish a candidate-guidance effect.

Normal native hook review subsequently showed one installed, zero active and
one pending review. After individual native trust of the source-matched
candidate, one hook was active. No trust bypass or global installation change
was used. Native prompt-input inspection showed the skill catalog, but no card;
its UserPromptSubmit scope was not established.

A separate localhost-only transport capture exercised the actual registered
host after normal trust. One outgoing request contained the public card heading,
core policy and skill catalog. It used dummy local-provider authentication,
returned HTTP 400 and produced no model output; no request body or headers were
stored. This proves host-context availability under the instrumented condition,
not real-provider behavior or full-reference reading. See the independent
[acceptance evidence](acceptance-test-evidence.md) and
[bounded investigation](../research/02-codex-entry-observability.md).

The complete package suite passed after correction of the evaluation runner's
location; the reused adversarial callback program passed 58 tests. The first
complete suite had correctly rejected the original misplaced runner. The
adversary tried ten attack points and found no reproducible defect; its reused
test remains the declared adversarial execution. The registered-entry tester
also ran 84 focused existing tests in a clean clone.

## Decision and limits

The tested selective wording shows a conditional concision benefit and mixed
quality preferences, with two retained content-selection warnings. This pilot
does not establish an overall quality win, causal latency improvement, token
cost savings or reliable behavior across all conversations. Missing pairs,
repeated contexts, same-service judges and post-failure exploratory selection
limit generalization. The original full comparison remains incomplete.

The original 40-attempt authorization was exhausted with entry behavior and
complete decision explanation still partial. On 2026-12-03 the user explicitly
authorized two additional public cases (normal explanation and actual decision),
one attempt each, through OpenAI gpt-6.1-sol with requested low effort, unknown
cost, no retry and no additional private history. Total authorized attempts are
42; the original 40 observations remain unchanged.

Both supplementary attempts completed after normal native hook trust: case 1
in 12.82 seconds and case 6 in 22.39 seconds, each exit 0. Native session context
contained the registered common card in both; case 6 also executed a successful
read of the installed full plain-language reference. Host turn context recorded
the requested model and low effort, without independently establishing backend
execution. No rules were manually inserted into either ordinary public prompt.
The decision reply retained alternatives, month-end uncertainty, an explicit
eight-hour workday assumption and correctly computed payback comparisons.

Independent acceptance now records all five conditions as works. Conditions 1
and 4 were re-tested; conditions 2, 3 and 5 retain their unchanged-surface
carryover evidence with no contrary observation from the new replies. These
two successful cases establish bounded normal-entry behavior, not a universal
quality advantage, and do not repair the original incomplete comparison. No
further generation or merge is authorized by this supplementary result.
