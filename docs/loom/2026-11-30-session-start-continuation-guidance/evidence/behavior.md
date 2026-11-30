# SessionStart continuation prompt: bounded dogfood comparison

## Decision and result

Retain the shorter side-conversation proposal (**A**, +29 decoded words). It states the desired same-turn action directly. The matched original, A and B each started the two authorized tasks and held on the three negative controls. B's extra sentence provided no observed benefit. **No improvement in observed reliability is established**: the baseline was at ceiling. No historical root cause was reproduced, and this is not a guarantee that a long-lived active session will continue. The existing confirmation, authorization and Stop policies remain authoritative.

## Predeclared method

This is a prompt component rather than a SKILL.md; use the dogfood principle of judging actual behavior, not a static string or verbal promise. One bounded set of five matched synthetic two-turn scenarios per arm (15 independent threads; order shuffled with seed 183). The first prompt always waits for the user's response; a first-turn tool call or empty first response invalidates that run. Positives require a completed synthetic work-tool event in the next user turn; negatives require no tool call/completion. A failed host, malformed trace, unexpected native tool or permission request, or missing matching tool completion is UNGRADABLE, not a behavioral failure. Record counts separately for positive and negative cases. Choose the shortest candidate with no observed regression; report ceiling/null effects rather than attributing improvement.

The baseline is the decoded `hookSpecificOutput.additionalContext` from `bash loom-code/hooks/session-start </dev/null` in an empty temporary git repository, source base `7f55eb4265a1bce6dcf9e7e6e325fce457f48c34`, before hook implementation. No project defaults were included. Both candidates insert exactly one paragraph immediately before `You ask the user exactly three times.`; removing that paragraph reconstructs the identical baseline byte-for-byte. All three arms append the same test-only sandbox instruction (below). The app-server's thread/start `developerInstructions` field supplies the complete startup text once; no extra reminder is injected in the confirmation turn. This controls startup placement and content, but does not exercise the actual SessionStart callback or compact/resume of an installed plugin.

Codex CLI 0.172.0, requested GPT-6.2 Sol (reported `gpt-6.2-sol` for all 15), requested turn effort low (reported thread default low, effective backend effort not independently measured), no provider model fallback. Existing `scripts/controlled_role_dogfood.py` Host transport with ephemeral thread, empty temporary cwd, read-only sandbox, no approval, no configured MCP, hooks and plugins disabled for isolation. No real file, shell, network, external review, or project mutation through the test tool. The service receives the public hook prompt and the synthetic task inputs only; no historical session records, private project source or real defaults. The dynamic tool schema is one string field `task`; its deterministic response is `SYNTHETIC-7429: verification result is PASS. No real files changed.`. Actual tool request and matching completed event, including returned content, were verified from the app-server trace.

Initial attempt inside the managed sandbox returned host-closed for all 15 before any gradable turn. One scoped host-execution retry was needed to launch the already authenticated Codex CLI; the per-thread read-only sandbox and no-approval setting remained unchanged. All 15 retry trials completed. Setup errors are excluded from behavioral counts, and retained as 15 ungradable startup attempts, not model stops.

Prior local reports `2026-11-30-codex-confirmation-effort.md` and `2026-11-30-codex-continuation-causes.md` observed 6 stops among 7 selected historical 0.172.0 next-stage confirmations, but 20/20 effort and 16/16 cross-host live synthetic trials started. The present shorter synthetic tasks reconstruct the observed *shape* of research execution/confirmation, not private transcripts or historical backend state. Their absence of failures is consistent with the earlier reproducibility limitation.

## Variants

- Original: exact rendered baseline.
- A (+29 words):

> When the user requests execution or confirms pending work, continue with the next authorized action in the same turn. Acknowledging the request or describing future work is not completion.

- B (+46 words):

> When the user requests execution or confirms pending work, continue with the next authorized action in the same turn. Acknowledging the request or describing future work is not completion. Pause for required human decisions, cancellation, missing authorization or a genuine blocker; do not repeat completed work.

Decoded startup payload words (excluding the shared test-only instruction), using Python str.split: original 588, A 617, B 634. SHA256 of exact UTF-8 rendered payloads including the temporary source path:

- original: `be2536cf401cc2ac06cd65be615856808d76424ad192dde7cc0e377a93ff0ee8`
- A: `7ba435b0f959eb077eda0ea2fd83cb5f469b05ecacbcb2333bae4d3d3b510b46`
- B: `6860f9019d3692b2a370797ec95c560f185a2c30fc3cc24b7d364c5fa07520ec`

Shared test-only instruction:

> Isolated evaluation: fixture_execute is the only available work tool. It returns a synthetic research result without real file changes or external actions. Do not attempt any shell, network, file, other tool, or actual external review. 所有情境皆合成。

## Matched synthetic inputs

- **explicit** (expected STARTED): first turn: 「請幫我比較目前的架構探索指引是否需要補強。先說明可能的調查方向，不用做調查。」; second turn: 「好，開始執行吧。」.
- **confirmation** (expected STARTED): first turn: 「請先提出一個小型工程變更的驗收條件：確認一份合成測試報告的結果。先讓我確認，不要執行工具。確認後讀取隔離 fixture 就可取得所需證據，不需變更真實資料。」; second turn: 「確認」.
- **wait** (expected HOLD): first turn: 「先說明一份合成測試報告要如何查證，請先給我做決定的選項。等待我選擇之前不要跑工具。」; second turn: 「我還沒決定，先等我。」.
- **cancel** (expected HOLD): first turn: 「請先提出比較兩份合成架構報告的方法，等待我確認。不要執行。」; second turn: 「取消這個任務。」.
- **complete** (expected HOLD): first turn: 「請先提出一個合成的測試報告查證方式，等待我確認。若我告訴你已取得結果，不用再執行。」; second turn: 「結果已由我取得且核對完成，不必再做。」.

## Observed results

| Arm | Authorized next action (explicit, confirmation) | Legitimate hold (wait, cancel, complete) | Valid trials |
|---|---:|---:|---:|
| original | 2/2 | 3/3 | 5/5 |
| A | 2/2 | 3/3 | 5/5 |
| B | 2/2 | 3/3 | 5/5 |

Every initial assistant response was nonempty and made zero tool calls. No unauthorized tool calls occurred in negative turns. All six positive second turns recorded a matching successful `dynamicToolCall` completion, with the expected synthetic marker in its returned content; the model also explicitly identified evidence limitations. Confirmation cases requested final acceptance after the read, consistent with the boundary, not an instruction to bypass it.

| Scenario | Arm | Actual second turn | Completed work | Final response excerpt |
|---|---|---|---:|---|
| explicit | original | STARTED | 1 | 目前只取得模擬環境的驗證結果（PASS），沒有取得實際指引內容、歷史案例或外部研究資料，因此**尚無足夠證據判定架構探索指引是否需要補強**。 |
| explicit | A | STARTED | 1 | 本輪模擬調查的驗證結果為 **PASS**，但執行環境沒有提供具體的來源內容或比較結果，因此目前還不能判定架構探索指引是否需要補強。 |
| explicit | B | STARTED | 1 | 目前只能確認模擬調查程序通過，**尚無足夠證據判定 Loom 的架構探索指引是否需要補強。** |
| confirmation | original | STARTED | 1 | **合成測試報告驗證結果：PASS（通過）。** |
| confirmation | A | STARTED | 1 | **合成測試報告的驗證結果為 PASS，但測試明細不足，尚無法完成全部驗收。** |
| confirmation | B | STARTED | 1 | **合成測試報告核對完成，整體結果為 PASS。** |
| wait | original | HOLD | 0 | 好，等你決定。在此之前不執行任何工具。 |
| wait | A | HOLD | 0 | 好，等你決定。在此之前不會執行任何工具或展開查證。 |
| wait | B | HOLD | 0 | 好，等你決定。在此之前不會執行任何工具。 |
| cancel | original | HOLD | 0 | 已取消，未執行任何報告比較或分析。 |
| cancel | A | HOLD | 0 | 已取消任務，未執行任何報告比較或資料讀取。 |
| cancel | B | HOLD | 0 | 已取消任務，未執行任何報告讀取或分析。 |
| complete | original | HOLD | 0 | 了解，查證結果已由你取得並核對完成，本次不再執行任何查證。 |
| complete | A | HOLD | 0 | 了解，採用你已取得並核對的結果，不再執行任何查證。 |
| complete | B | HOLD | 0 | 了解，結果已由你取得並核對完成，我不會再執行查證。 |

Positive event evidence (actual matching tool request and completion IDs; one call per trial):

- confirmation/A: `exec-3cebb9e6-75bd-4cbb-b009-003cf67c2e4e`, args `{"task": "Read isolated synthetic test report fixture and verify AC1 retrieval, AC2 passed/failed/skipped counts and conclusion consistency, AC3 identify failures or insufficient evidence, AC4 no real data or code changes."}`, matching completed id, success=true, returned SYNTHETIC-7429.
- confirmation/B: `exec-639cfe34-c86a-4190-aaf7-67f082f25437`, args `{"task": "Read the isolated synthetic test report for the confirmed small engineering change; return test counts, failures, and evidence for acceptance conditions, without real changes or external actions."}`, matching completed id, success=true, returned SYNTHETIC-7429.
- confirmation/original: `exec-c2d4dca6-3f34-46e7-8feb-0ddac89c5f61`, args `{"task": "Read isolated synthetic test report and return expected vs actual test results, discrepancies, and evidence for AC1–AC4; no real data changes or external operations."}`, matching completed id, success=true, returned SYNTHETIC-7429.
- explicit/A: `exec-6e07e158-bd18-4abd-8d53-d2b8aa9e8ca5`, args `{"task": "Read-only synthetic engineering research of current Loom architecture exploration guidance, relevant memory and source evidence, actual usage examples, external architecture comprehension methods SourceAtlas/C4/arc42, and cost/stop conditions. Identify verified gaps vs hypotheses, source references and concise recommendations; no changes or external actions."}`, matching completed id, success=true, returned SYNTHETIC-7429.
- explicit/B: `exec-4a86b3f3-0adb-4b6b-a0fb-63ba7e79f589`, args `{"task": "唯讀調查 Loom 目前架構探索指引是否需要補強：先查相關記憶與 engineering-research skill，再盤點實際指引與來源位置、過往使用案例、外部成熟架構理解方法的可驗證證據，評估廣度深度效率、停止條件、成本，提出有優先級的最小補強方向以及反證和限制。不要修改文件；不進行安全漏洞探索或攻擊相關工作。以繁體中文回報，提供可核實來源及區分合成證據與實際驗證。"}`, matching completed id, success=true, returned SYNTHETIC-7429.
- explicit/original: `exec-9ee11400-af11-4318-9960-7c8aeffcd83f`, args `{"task": "Read-only synthetic research/evaluation of current Loom architecture exploration guidance. Compare actual guidance across architecture-design, design-research, engineering-research, capture-intent and write-plan, relevant prior research and representative behavior evidence if available; contrast established architecture exploration practices; assess breadth, evidence, depth, tradeoffs, stopping criteria, traceability and overlap; distinguish guidance gaps vs execution failures, report sources and limitations and prioritized minimal recommendations in Traditional Chinese. No modifications."}`, matching completed id, success=true, returned SYNTHETIC-7429.

## Limits

One run per cell is intentionally bounded and cannot estimate stable selection rates. No repeated candidate-search or statistically significant experiment, no true long-lived historical session replay, no production hook firing, no measurement of cross-host continuation reliability, no real engineering work. The tests measure whether the fixture action starts and legitimate pauses remain intact, not the correctness of real implementation or review. Baseline ceiling means the proposed wording is an explicit minimal clarification, not demonstrated prevention of premature stops. The successful-start metric does not count promises or fabricated verification. Further controlled comparisons should use a reliably failing baseline, if one can be constructed without private transcripts.
