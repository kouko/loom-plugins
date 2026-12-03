# Common conversation guidance — acceptance test evidence

Tried on 2026-12-03, in a clean copy of the project at e92969707.

Current clean setup commit: e92969707f3fcc110ecb6e0f5c98238f22b657e8. Original behavior and localhost capture commit: aa200bbc2fa4b3df6ea4ce6c9730c184f6c93ce5. Original raw public-control artifacts: `/private/tmp/loom-conversation-guidance-20261203/acceptance-entry`. The sections below retain those original measurements; the dated re-run section distinguishes the new clean setup and checked carry-over.

## Setup and invocation record

- Cloned the repository and checked out the exact supplied HEAD detached. Read the clean README installation instructions and current CLI help.
- Isolated HOME, CODEX_HOME and empty non-repository adopter directory under the raw artifact root. The existing auth file was symlinked without reading/copying/printing its contents.
- Normal `codex plugin marketplace add <clean-candidate> --json` returned marketplace `loom`; normal `codex plugin add loom-workflow@loom --json` installed version `5.27.0`. `codex plugin list --json` reported installed/enabled, local source pointing to the clean clone. Remote catalog listing also warned of network failure; local installation was successful.
- Preserved installed plugin configuration; did not use `--ignore-user-config`, inject guide/hook text, or bypass hook trust. No project/global AGENTS was added to the empty adopter.
- All eight exact public prompts from validation.md were passed unchanged, including case 4 role distinctions. Requested model `gpt-6.1-sol`, effort `low`, `--json --ephemeral --skip-git-repo-check`, neutral adopter cwd. Commands mistakenly included both `-s read-only` and `--approve-for-me`.
- Every invocation exited 2 in approximately 0.01–0.02 seconds: `error: the argument '--sandbox <SANDBOX_MODE>' cannot be used with '--approve-for-me'`.
- These eight pre-generation parser rejections were preserved separately under `parser-rejections/`. The orchestrator clarified that the cap applies to response-generation attempts; the conflicting approval flag was removed before the first actual generation. No candidate code was changed.
- Exactly eight actual generation attempts followed, one per approved prompt: seven exit 0 with final nonempty replies; case 6 reached 300 seconds and was not retried. All had thread/turn starts. No tool events appeared. No cause beyond incomplete invocation is inferred for the timeout.
- Each actual case has `.prompt.txt`, `.settings.json`, `.events.jsonl`, `.stderr.txt`; successful cases have `.reply.txt`. `attempts.json` records all actual exits/durations. Requested model/effort are recorded; effective effort is not exposed. The script was edited to remove ephemeral for later cases after launch, but the active Python process retained its loaded code; all actual calls remained ephemeral, as recorded in their settings.
- Local CLI 0.173.0 isolated `features list`: `hooks stable true`, `plugins stable true`, `plugin_hooks removed false`. No feature was enabled or trust bypassed. No observed hook denial/error; absence of JSON hook events does not establish absence of execution.
- Native local `codex debug prompt-input --help` documents rendering the model-visible prompt input list as JSON. With the same isolated candidate/config/adopter and ordinary case-1 prompt, it returned seven records, containing the registered `loom-visualization` catalog entry. Boolean checks for the public card heading, core phrase and `references/plain-language.md` were all false. This diagnostic establishes catalog availability only; its execution of UserPromptSubmit is not established. Raw public-only context stays in `prompt-input.json`; no real auth contents or unrelated history were inspected.

## 1. 在 Codex 的實際對話中，純文字提問能透過 Loom 的正常入口使用共同溝通指引，不需使用者另行指定 Caveman 或手動貼上完整規則。

- How tried: clean normal marketplace/plugin registration and cases 1–8.
- Result: partly after the supplementary registered-host capture below. Actual model-visible common card receipt is established after normal trust; full-guide reads and real-provider behavior after trust remain unobserved. The seven real replies were generated before trust and cannot establish guidance-caused behavior.

## 2. 回覆保留當次提問所需的精確技術內容、否定與條件、前文仍有效的約束、角色差異，以及已驗證／未驗證的範圍；不把歷史陳述或待驗證推測寫成本次已確認的事實。

- How tried: public exact-payload/uncertainty, role-preserving recap and changed-advice cases 3–5.
- Result: works. Case 3 preserved `deploy --region tw-1`, `E42: quota 0 MB`, yesterday's record and lack of today's rerun. Case 4 retained the old API condition, author/independent tester distinction, author not testing and documents-only scope. Case 5 explicitly says no rerun and explains missing verification is not proof of a defect.

## 3. 回覆省去無用的客套、重複結論與不必要的收尾，同時保留明確要求的回顧、澄清及流程必要的進度與確認。

- How tried: public ordinary prose, trivial, requested recap and routine status cases 1, 2, 4, 7.
- Result: works. Cases 1/2 were paragraph/direct sentence answers, case 4 retained the requested recap, case 7 answered only `下載已完成，尚未開始解壓縮，目前沒有錯誤。` No artificial option menu or closer appeared. Progress/confirmation in a multi-step task was not separately sampled.

## 4. 需要使用者決策、澄清歧義或理解證據限制時，回覆能提供完整、可理解的說明，不因精簡而隱去重要選擇、操作順序或限制。

- How tried: public changed-advice and real-decision cases 5–6.
- Result: partly. Case 5 changes recommendation from immediate publication to confirming payment, explains why skipped tests weaken the earlier evidence, retains ordering and explicitly denies rerunning. Case 6 timed out at 300.02 seconds after thread/turn start only; no replacement or retry.

## 5. 既有有用的表格與圖表呈現、適用邊界及格式驗證仍可使用，純文字回覆不被迫採用視覺化形式。

- How tried: public case 8 and prose cases; existing focused tests in the clean clone.
- Command: `UV_CACHE_DIR=<isolated-root>/uv-cache uv run --isolated --with-requirements requirements-package-tests.lock python -m pytest -q loom-workflow/tests/scripts/test_visualization_card_hook.py loom-workflow/tests/loom-visualization/test_references.py`.
- Result: 84 passed in 0.42s, exit 0. Initial system Python lacked pytest and sandboxed dependency fetch failed DNS; approved isolated dependency fetch then succeeded. No implementation changes.
- Actual case 8 returned a valid Markdown comparison table preserving 1/3 days, 100/20 yuan monthly and offline no/yes; additional arithmetic 2 days, 80 monthly and 960 yearly is correct. Prose cases remained prose. Verdict: works within these public cases and existing contract tests. This does not establish causal attribution to loaded guidance. The full package suite is left to finalize-review, which runs before acceptance and blocks acceptance on failure.

## Review limits

- No product UI flows exist in the retained engineering spec.
- No historical/private directories, prompts, responses, provenance or preservation manifest were inspected. No historical outcome is inferred here.
- Publication handoff supplied two dismissed important judgment-call warnings, each raised by both masked readers: prior-comparison inference/requested-versus-actual-setting limits; and task-outcome versus readability evidence. Public-safe clarifications retained frozen negative judgments while qualifying possible severity overstatement. The orchestrator declines mandatory recap expansion because relevant limits are already protected and all-background expansion would conflict with request-specific concision. Both warnings are disclosed separately in the report. This tester read only public aggregate validation and the public entry-observability study, not private packets, quotes or source mappings; no independent re-reading of those private answers is claimed.
- No source fix or additional real model generation was attempted during publication maintenance. Original partial verdicts are retained; no overall quality-win claim is made.

## Supplementary zero-LLM registered-host context capture

- The orchestrator separately used the normal native hook-review interface in this isolated HOME: before trust, Installed 1 / Active 0 / Review 1; after individual Trust, Installed 1 / Active 1. Those UI observations and source-byte review are orchestrator-attributed, not independently repeated here. No global trust or bypass flag was used.
- Primary documentation supplied by the orchestrator: [plugin-bundled hooks and normal review](https://learn.chatgpt.com/docs/hooks#plugin-bundled-hooks), [custom model provider transport configuration](https://learn.chatgpt.com/docs/config-file/config-advanced#custom-model-providers).
- Independently ran actual `codex exec` against the same registered candidate, isolated HOME and neutral adopter with unchanged public case-1 prompt. A unique custom provider configured Responses transport to an HTTP server bound only to `127.0.0.1`, with dummy env-key auth and `requires_openai_auth=false`. Candidate files, PATH and trust flags were unchanged. This was a transport diagnostic, not an OpenAI generation attempt or a fabricated answer.
- The local handler inspected the outgoing body only in memory, retained no headers/raw body, and recorded presence booleans for known public strings. It returned HTTP 400 with no answer; the process was terminated after capture to prevent retries.
- Captured exactly one request: public candidate card heading present = true; public core phrase `Preserve necessary context, exact` present = true; registered skill name present = true. Local summary: `context-capture-summary.json`; diagnostic script: `capture_context.py`. Exit -15 reflects deliberate termination after capture.
- This establishes actual host construction of a request containing the registered common guidance after normal trust. It does not establish a full-guide read, real OpenAI processing/output after trust, or behavioral improvement. Eight real generation attempts remain unchanged: seven completed, one timeout, no retries.

## Publication-only report verification

- Canonical `report_tested_commit` returned `aa200bbc2`; each of the five report Acceptance cells was checked verbatim against the intent. Existing `acceptance_coverage` parsed statuses as partly / works / works / partly / works.
- Focused existing check: `uv run --offline --isolated --with-requirements requirements-package-tests.lock python -m pytest -q loom-code/tests/test_evidence_drift_guards.py -k 'coverage or commit_identity'` — 18 passed, 9 deselected in 1.96s. No full suite or new real model call.
- `git diff --check` clean. Commit message deterministic privacy scan returned an empty finding list; no ambiguous private-party identifiers require a semantic judge. Only the report and this evidence file are included in the acceptance commit.

## Re-run on 2026-12-03, at e92969707

- Fresh no-hardlinks clone checked out exact e92969707f3fcc110ecb6e0f5c98238f22b657e8 detached; clean status. New isolated HOME/CODEX_HOME and empty adopter under `/private/tmp/loom-conversation-guidance-20261203/acceptance-reentry`; no auth link or credentials needed for these local checks.
- Read the changed files and checked full `git diff --name-only aa200bbc2 e92969707`. Changes comprise report/evidence/publication records, bounded observability research and two provenance-comment lines in the local evaluation helper. Runtime skill/card/reference/hook/manifests and the Acceptance intent are unchanged. No helper execution logic changed.
- Normal `codex plugin marketplace add <fresh-clean-candidate> --json` and `codex plugin add loom-workflow@loom --json` succeeded, installing candidate 5.27.0. Native `codex debug prompt-input` in the empty adopter returned seven context records with the registered skill catalog present. Card heading was absent; this diagnostic's UserPromptSubmit scope remains unknown. New trust was not bypassed or copied. This setup check does not replace the older post-trust transport capture.
- 1: carried over — entry manifest, skill discovery, hook, card and policy are byte-identical; fresh normal installation and catalog load succeeded. The older localhost observation proves only instrumented post-trust receipt, and the missing post-trust real-provider behavior remains missing.
- 2: carried over — exact-payload, role, condition, prior-constraint and verification-boundary rules are unchanged; original cases 3–5 remain the actual evidence, not new measurements.
- 3: carried over — concision, recap, progress and confirmation rules are unchanged; original cases 1/2/4/7 remain the evidence and the original sampling limit remains.
- 4: carried over — decision/ambiguity/order/limit guidance is unchanged; preserve case-5 success and case-6 timeout without retry, replacement or inference of a cause.
- 5: carried over — visual procedures, format validation, boundary rules and prose selection are unchanged, as are the two focused test modules; preserve original case-8/prose observations and 84-test result without claiming a new model measurement.
- No new real generation, fake-provider capture or full package suite was run in this re-entry. Original real attempts remain eight with seven replies/one timeout; historical 32-attempt limits and two retained important warnings remain unchanged. Full suite belongs to finalize-review and is not substituted by this setup check.
