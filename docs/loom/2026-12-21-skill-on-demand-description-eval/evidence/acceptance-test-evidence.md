# Description evaluation — acceptance test evidence

Tried on 2026-12-21, in a clean copy of the project at 00284e08.

## Setup and scope

Read installed acceptance-tester agent and acceptance-test-report template in full. Read root README and loaded all evidence using standard Python JSON and pathlib; this evidence-only deliverable needs no plugin installation. `git clone --local` failed on hardlink permission; `git clone --no-hardlinks /private/tmp/loom-description-eval-20261221 /private/tmp/accept-description-clean2` succeeded. `git checkout 00284e08b7bcab9ac553ca5daf9d57b624dfe191` succeeded; `git status --porcelain` was empty. No full suite or new model trials ran.

## 1. 報告可追查現版與各候選文字在同一組請求下的選用結果、預先確定的判準及逐案差異，且測試未預先指定必須載入 skill-on-demand。

- Ran Python independently over snapshot-manifest, packet-inputs, prompt-and-output-hashes, parsed-selections, paired-scores and both expected files. SHA256 was computed with `hashlib.sha256(bytes).hexdigest()`, not copied from prose.
- Actual output: `PASS 35 source, 6 input, 48 packet/prompt/raw hashes; raw parses, oracle metrics, 24 pairs`.
- Reconstructed each exact packet with json.loads; asserted exactly instruction/request/catalog and 35 rows. Matched raw skill names to catalog names and compared parsed selections; all 48 matched. First parser assumed backticks and failed trial 28; inspection showed bold formatting, so matching full literal catalog names resolved it without changing evidence.
- Recomputed every oracle score by removing optional routers and comparing remaining leaves to allowed selections; separately computed required-target absence and forbidden-target presence. Checked paired cases share request strings and pair correctness equals independent run scores. Delivery/common instruction asks which skills or none, never mandates target selection. Mapping K=baseline, M=challenger-1 is separate from packets.

## 2. 測試涵蓋明確的外部 skill 查找與比較、現有能力缺少方法、一般本機工作、缺少私人資料或存取權，以及離線與來源限制；可分別辨識誤選與漏選，不只呈現總分。

- Loaded development and final requests/oracles and inspected families: explicit comparison, implicit method, offline comparison, manual/source limits, private fact/access, routine work and competing providers.
- Independent counts (full correct; target misses; false positives), baseline/candidate: initial development 12/12 vs 10/12; both 0/6 misses and 0/6 false positives. Repeat round 2: 1/2 vs 1/2; round 3: 2/2 vs 1/2; each has 0/0 misses, 0/2 false positives. Final: both 7/8; both 0/4 misses and 0/4 false positives.
- Auxiliary helper selections explain literal full-oracle mismatches; visualization can legitimately support prose. These are not established target errors or real-host regressions.

## 3. 迭代與最終驗證分開保留證據，能看出候選是否只符合反覆調整用的案例，以及原先正確的選用是否退步。

- Loaded trial-freeze, repeat-freeze, final-decision-freeze and final-trial-inputs; checked sequence groups 1–24 development, 25–32 repeats, 33–48 final. Twelve unique development and eight unique final requests, with development-10/12 repeated twice more, yield 48 observations and 24 pairs.
- `git log --oneline -8` places a29a561e input freeze before 00284e08 results. `git diff --name-only a29a561e HEAD --` all six frozen input paths returned empty. No candidate revision exists; frozen decision retains baseline before final evaluation and final cannot rescue ineligible development results.
- Historical sealed handling/fresh contexts is supported by supplied ledger and freezes, not independently re-enacted. Exact model/settings and per-selector tool traces are unavailable; installed metadata and higher-priority instructions persist. No current activation claim follows.

## 4. 僅在選用結果改善且保留的邊界未退步時更新正式 description 與必要的同步資料；否則保留現版並交代原因。模擬選用與真實宿主自動載入的已驗證範圍分開標示。

- Independently recomputed initial and repeat scores above: no challenger strict gain, so the frozen adoption rule requires retention irrespective of final tie. Baseline description remains 196 characters in trial-freeze.
- `git diff --stat 530287fa HEAD` returned 70 documentation files, 5228 insertions. `git diff --quiet 530287fa HEAD -- loom-code loom-design loom-workflow tests scripts README.md` exited 0. Production/tests/releases unchanged. All 35 source hashes matched manifest; six frozen input hashes matched and frozen files had no post-a29 drift.
- Read experiment-results limitations: supplied-catalog simulation only, no statistical or real-host auto-loading improvement claim. Report appropriately retains baseline and separates target metrics from auxiliary literal mismatches.

## Findings and process

No findings. No dismissed important findings supplied; no instruction skips. Full suite belongs to finalization and was not run here. A combined Python command was blocked by local guard for dynamic subprocess argv; data checks then ran without subprocess, and literal git checks ran separately. No evidence or product repair occurred. Cleanup of the two temporary clone directories was blocked by the local guard against recursive deletion; directories remain at /private/tmp/accept-description-clean (incomplete clone) and /private/tmp/accept-description-clean2 (clean tested clone). No temporary evaluator file was created.
