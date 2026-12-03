# Conversation guidance validation

Status: live historical execution is in progress, with an observed timeout. Masked reading and registered-entry acceptance remain pending. No model-quality improvement or automatic-entry success is claimed.

## Responsibilities and limits

- The implementer prepares the runner and synthetic checks only, without reading private historical content or making model calls.
- The main executor uses the eight already approved sanitized contexts: 8 cases × 2 repetitions × baseline/candidate = 32 response generations, then two independent reader contexts on the same service. No failed-call retries or replacement samples.
- The independent closing-review acceptance tester reserves eight public cases for actual Codex plugin registration/loading. Historical replay cannot substitute for entry evidence.
- Response generation requests OpenAI `gpt-6.1-sol`, `low` effort. These are requested settings, not a claim that the host exposes effective effort. Monetary cost remains unknown; this procedure does not expand the existing 40-response/two-reader authorization.
- Raw prompts, responses, events, quotes, reader reasons and source mappings stay in private local storage. Publish only protocol, mechanical results and aggregate/category-level conclusions.

## Historical pairing

`evaluate_conversation.py` uses Python's standard library. Supply private cases JSON, the baseline `plain-language.md` frozen from commit `4f95caa2`, the candidate guide and an existing auth file as arguments. Exactly eight cases are required, with fields `id`, `task`, `required` (exact-string list) and `must` (mandatory-content string or list). `required` is a mechanical oracle only; `must` is reader-only. Neither is appended to generation prompts.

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

## Two independent masked readers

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

## Pending results

- Historical 32 responses: pending.
- Live mechanical statistics, tools and failures: pending.
- Two readers' completeness, clarity, ties and disagreements: pending.
- Eight registered-entry runs, hook trust, loading and visual verification: pending.
- Adoption judgment: pending; absent evidence cannot support an improvement or reliable-entry claim.
