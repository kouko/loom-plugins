# Tighten reviewer blocking rules and supply locked test prefix — acceptance test evidence

Tried on 2026-12-29, in a clean copy of the project at ce21e91b6 (`fix/2026-12-29-tighten-reviewer-blocking-rules`).

## Environment check
- Command: `git rev-parse --abbrev-ref HEAD && git rev-parse --short HEAD`
- Output:
  ```
  fix/2026-12-29-tighten-reviewer-blocking-rules
  ce21e91b6
  ```
- Focused locked-environment test suite command:
  `uv run --isolated --with-requirements requirements-package-tests.lock pytest loom-code/tests/test_verdict_content.py loom-code/tests/test_reviewer_mechanical_evidence.py loom-code/tests/test_architecture_doc_consumers.py tests/test_skill_capability_boundaries.py -q`
- Output:
  ```
  ........................................................................ [ 59%]
  .................................................                        [100%]
  121 passed in 42.97s
  ```

## 1. `loom-code/skills/closing-review/references/lenses.md` 不再將缺 anchor 或 fix 的模糊 finding 翻成 `NEEDS_REVISION` 退回 Build，而是明訂走既有的 `malformed-response` 同 reviewer 重試政策；且第 75 行附近保留 `"at least \`important\`"` 並移除矛盾的 `"so the round sends it back"`。
- How I tried it: Inspected `loom-code/skills/closing-review/references/lenses.md` and ran the focused locked-environment pytest suite above.
- What came back: All 121 tests passed.
- Evidence:
  - `loom-code/skills/closing-review/references/lenses.md:42-46`: states that a finding with no anchor or no concrete fix is malformed reviewer output and routes it to the existing `malformed-response` same-reviewer retry policy rather than flipping the verdict to `NEEDS_REVISION` for Build rework.
  - `loom-code/skills/closing-review/references/lenses.md:88`: `architecture-conformance` retains ``at least `important` `` and removes `", so the round sends it back"`.
  - Shared test run: `121 passed in 42.97s`.

## 2. `lenses.md` 明確依後果區分 `fatal` 與 `important`、規定同根因（單一修法可關閉者）於單一 reviewer 內合併並保留最高嚴重度，且明訂初次 diff 型審查只阻塞本次改動引入、惡化、暴露或依賴（或 Acceptance 涵蓋）的缺陷（保留 `plan` 與 fix round 原規則）。
- How I tried it: Inspected `loom-code/skills/closing-review/references/lenses.md` and reused the shared focused pytest run in section 1.
- What came back: All 121 tests passed.
- Evidence:
  - `loom-code/skills/closing-review/references/lenses.md:20-30`: splits `fatal` vs `important` by consequence while preserving the checker/CI-dependent fact clause.
  - `loom-code/skills/closing-review/references/lenses.md:36-38`: instructs deduplicating within a single reviewer by root cause when one fix closes every location, retaining the highest applicable severity.
  - `loom-code/skills/closing-review/references/lenses.md:11-16`: scopes initial diff-based blocking to defects introduced, worsened, exposed, or relied upon by the delta — or covered by Acceptance — checking `reviewed_sha` before calling a defect pre-existing, while keeping `plan` draft-plan ground truth and fix-round scope.
  - Shared test run: section 1 (`121 passed in 42.97s`).

## 3. `loom-code/scripts/loom_checker/reviewers.py` 與 `loom-code/agents/reviewer.md` 拒絕「維度分數為 `NEEDS_REVISION` 但該維度沒有任何非 `nit` finding」以及「總結論為 `NEEDS_REVISION` 但 `findings` 沒有任何非 `nit` finding」的審查結果，同時維持 `PASS_WITH_NOTES` 可無 finding 的既有行為。
- How I tried it: Inspected `loom-code/scripts/loom_checker/reviewers.py` and `loom-code/agents/reviewer.md`, and reused the shared focused pytest run in section 1.
- What came back: All 121 tests passed.
- Evidence:
  - `loom-code/scripts/loom_checker/reviewers.py:148-149`: returns `"has a NEEDS_REVISION dimension score without a non-nit finding"` when `level == 2` lacks `important` or `fatal` in `dim_severities`.
  - `loom-code/scripts/loom_checker/reviewers.py:153-155`: returns `"has an overall NEEDS_REVISION verdict without a non-nit finding"` when overall verdict is `NEEDS_REVISION` without any `important` or `fatal` finding.
  - `loom-code/agents/reviewer.md:97-101`: documents the same rule and states `PASS_WITH_NOTES` may be used without findings for unverified claims.
  - Shared test run: section 1 (`121 passed in 42.97s`).

## 4. `loom-code/skills/closing-review/references/reviewer-dispatch.md` 指示於派發 packet 附上專案鎖定環境測試前綴以執行改動測試檔（不含完整套件），並說明無法執行測試的唯讀環境記 `PASS_WITH_NOTES` 且不降級已確立的阻塞缺陷，同時保留 `controlled_role_dogfood.py` 抽取所需的既定標題與短語。
- How I tried it: Inspected `loom-code/skills/closing-review/references/reviewer-dispatch.md` and reused the shared focused pytest run in section 1.
- What came back: All 121 tests passed.
- Evidence:
  - `loom-code/skills/closing-review/references/reviewer-dispatch.md:22-26`: instructs including the repository's locked test environment prefix in each reviewer's packet for running changed test files only (never the full suite), and states read-only or sandboxed reviewers unable to execute score `PASS_WITH_NOTES` naming the limit without downgrading independently established blockers.
  - Shared test run: section 1 (`121 passed in 42.97s`).
