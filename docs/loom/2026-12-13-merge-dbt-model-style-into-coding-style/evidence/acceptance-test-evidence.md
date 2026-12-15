# Merge dbt-model-style into coding-style — acceptance test evidence

Tried on 2026-12-13, in a clean copy of the project at 86482c0a3
(full: 86482c0a34492c39db8870525a1d2720c44c2cea), branch base 2f26540f9.
Re-run on 2026-12-16 at 3588fed5a (full: 3588fed5a64713975ce93c4c61eb2911cbab2673) after the
fix range fc6bdac5c..3588fed5a; see "Re-run on 2026-12-16" at the end. Sections 1-4 below are the
first run.

## Setup

- Clean copy: `git worktree add --detach <scratchpad>/at-clean 86482c0a34492c39db8870525a1d2720c44c2cea`;
  `git status --short` in it printed nothing.
- README install path (`claude plugin marketplace add ... && claude plugin install loom-code@loom`)
  pulls the published `main`, not this branch, so the branch was loaded locally instead.
- `claude plugin validate loom-code` in the clean copy: `✔ Validation passed`.
- `claude -p --plugin-dir <clean>/loom-code "list skills containing coding-style ..."` listed
  `loom-code:coding-style` with description "Define cross-language comment and interface
  documentation…". The host's shortened skill listing cuts the description off there, before
  the new "also use when writing, editing or reviewing dbt SQL models" clause (see Notes).

## 1. coding-style 的 skill 資料夾內含 dbt-model-style 的全部規則、範例 model、自我檢查清單與檔頭檢查程式，且 coding-style 的 SKILL.md 指示寫 dbt model 時要讀哪些檔、跑哪個檢查。

- How I tried it: `cmp` each dbt-model-style file against its coding-style counterpart; stripped the
  YAML frontmatter from `loom-workflow/skills/dbt-model-style/SKILL.md` and `diff`ed the body against
  `loom-code/skills/coding-style/references/dbt-model.md`; read coding-style `SKILL.md`.
- What came back:
  - identical: `references/dotstar-passthrough.md`, `references/example-model.sql`,
    `references/model-header.md`, `checklists/dbt-model-self-check.md`, `scripts/validate_header.py`.
  - `dbt-model.md` vs the dbt SKILL.md body: only a leading blank line and one link,
    `](references/model-header.md)` → `](model-header.md)` (line 122), so it resolves from `references/`.
  - `find loom-code/skills/coding-style -mindepth 2 -type d` → nothing (folder stays flat).
  - `SKILL.md` "Applicability": "When you author, edit or review a dbt model, read
    references/dbt-model.md in full and follow it"; "Self-check": "For a dbt model, run the
    after-writing steps in references/dbt-model.md: its checklist and
    `python3 <skill-dir>/scripts/validate_header.py <file-or-dir>`". `dbt-model.md` §"After writing /
    editing" names `checklists/dbt-model-self-check.md` and `scripts/validate_header.py`.
  - `python3 loom-code/scripts/check-skill-crossrefs.py` → `OK: all relative skill cross-references resolve.`
  - Criterion tests: `env -u FORCE_COLOR -u CLAUDE_CODE_SESSION_ID python3 -m pytest -q -p no:cacheprovider
    tests/test_coding_style_dbt_copy_identity.py loom-code/tests/test_coding_style_contract.py
    loom-workflow/tests/scripts/test_dbt_model_style_compaction.py` → `21 passed in 0.33s`.
- Evidence: the outputs above. Full package suite (not run here): `python3 scripts/run_package_tests.py --loom-family`,
  executed by finalize-review.

## 2. 一個只讀 coding-style（不讀 dbt-model-style）的全新 agent，被要求寫一個 dbt model 時，寫出的 model 符合 dbt 規範的核心規則（`final` CTE 無邏輯與無別名、引用上游的 CTE 大寫並 `SELECT *`、欄位註解寫商業定義），並實際跑 coding-style 內附的檔頭檢查程式且通過。

- How I tried it: two fresh general-purpose agents, each pointed only at
  `<clean>/loom-code/skills/coding-style` ("start by reading its SKILL.md", "do not read anything
  under loom-workflow/, do not read or invoke dbt-model-style, do not use the Skill tool"), each in its
  own scratch dbt project outside the repo with two staging models:
  - Agent A (English request): marts model `mart_shop__customer_monthly_revenue` (per customer per
    month: completed orders, revenue TWD, region).
  - Agent B (Chinese request): intermediate model `int_ops__ticket_resolution_time` (hours from
    'opened' to 'resolved' per ticket, with site name and city).
- What came back:
  - Both reported reading exactly: `SKILL.md`, `references/dbt-model.md`, `references/model-header.md`,
    `references/example-model.sql`, `references/dotstar-passthrough.md`,
    `checklists/dbt-model-self-check.md` — all inside coding-style.
  - Agent A ran `python3 <clean>/loom-code/skills/coding-style/scripts/validate_header.py models/` →
    exit 0, `✓ 3 file(s) clean.`
  - Agent B ran the same script on its file (`✓ 1 file(s) clean.`, exit 0) and on `models/`
    (`✓ 3 file(s) clean.`, exit 0).
  - My re-run of the coding-style validator on each project: `✓ 3 file(s) clean.`, exit 0 (both).
  - Core-rule check of the produced files, by reading them:

    | Rule | Agent A (mart_shop__customer_monthly_revenue.sql) | Agent B (int_ops__ticket_resolution_time.sql) |
    |---|---|---|
    | `final` has no logic, no `AS` alias | only column names; filter, `DATE_TRUNC`, `COUNT/SUM` and renames all in earlier CTEs | only `with_site.<col>` references; `CASE`, `DATEDIFF` and names in earlier CTEs |
    | upstream-ref CTEs uppercase + `SELECT *` | `ORDERS`, `CUSTOMERS` = `SELECT * FROM {{ ref(...) }}` | `TICKET_EVENTS`, `SITES` = `SELECT * FROM {{ ref(...) }}` |
    | column comments = business definition | e.g. `-- [OUTPUT] Completed revenue (TWD): total amount of this customer's completed orders placed this month; excludes orders that were not completed` | e.g. `-- [OUTPUT] 處理時數：從開單到最後一次結案經過的小時數（含小數），重新開啟期間也算在內；未結案時為空值，計算平均時不可當成 0` |
  - Both also ended with `SELECT * FROM final`, carried the two-block header, and put `config`
    in the documented Redshift guard.
- Evidence: the two model files (scratch, not committed) as quoted above; agent reports' command lines.

## 3. 對同一批 dbt model 檔案，coding-style 內附的檔頭檢查程式與 dbt-model-style 原本的檔頭檢查程式給出相同的結果（相同的通過／失敗與相同的錯誤）。

- How I tried it: built 11 model files in a scratch `models/` tree — 3 clean
  (`stg_good.sql`, the bundled `example-model.sql` as `marts/mart_example.sql`, and
  `int_layer_override.sql` with `layer: staging`) and 8 broken (no header, missing `grain`, empty
  `grain`, unparseable YAML, consumer layer missing `purpose`/`keys`, malformed `keys` + bare `on`
  in `related`, unclosed `/*`, `materialization` typo with unknown related/source tables), plus a
  minimal manifest. A Python harness ran
  `loom-workflow/skills/dbt-model-style/scripts/validate_header.py` and
  `loom-code/skills/coding-style/scripts/validate_header.py` with identical arguments and cwd and
  compared (exit code, stdout, stderr) for 17 invocations: whole dir, quoted glob,
  `--manifest manifest.json models/`, a path with no `.sql`, a missing manifest, no arguments, and
  each of the 11 files alone.
- What came back: `17/17 cases identical (exit code, stdout, stderr)`. Whole dir: exit 1,
  `9 violation(s) across 11 file(s).` (HEADER×5 kinds, SHAPE×2, COMMENTS, MATERIALIZED);
  with manifest: exit 1, `19 violation(s) across 11 file(s) (+manifest references).`;
  no-sql / missing manifest / no args: exit 2 on both; each clean file exit 0 on both.
- Also: `cmp` of the two scripts → byte-identical.
- Evidence: harness at `<scratchpad>/a3_compare.py`, output quoted above; tests in
  `tests/test_coding_style_dbt_copy_identity.py` (passed, see §1).

## 4. dbt-model-style 仍然存在，用它寫 dbt model 的行為與合併前相同。

- How I tried it: compared the dbt-model-style tree between base 2f26540f9 and HEAD; ran its
  validator; ran its existing test; ran a headless Claude Code session with the branch's loom-code
  and loom-workflow loaded via `--plugin-dir` and a dbt review request.
- What came back:
  - `git diff 2f26540f9 HEAD -- loom-workflow/` → 0 lines; `git ls-tree -r` blob listing of
    `loom-workflow/skills/dbt-model-style` hashes to the same digest at base and HEAD
    (`f44a17fb…`); all seven files present (SKILL.md, README.md, checklist, three references, validator).
  - Its validator on its own `example-model.sql` → `✓ 1 file(s) clean.`, exit 0; on both agent-written
    projects → `✓ 6 file(s) clean.`, exit 0.
  - `loom-workflow/tests/scripts/test_dbt_model_style_compaction.py` passed (in the 21 above).
  - Headless trial, prompt "Review the dbt model models/staging/stg_shop__orders.sql against our
    dbt + Redshift style conventions ...": the session invoked
    `Skill {"skill":"loom-workflow:dbt-model-style", ...}` — it still fires on a dbt request.
  - A first trial with a "write a dbt model" prompt was intercepted by `loom-design:capture-intent`
    (installed globally) before any style skill — inconclusive for routing, not counted.
- Evidence: commands and outputs above; trial transcripts `<scratchpad>/a4-trigger.jsonl`,
  `<scratchpad>/a4-trigger-review.jsonl` (scratch, not committed).

## Notes

- The host's shortened skill listing shows coding-style as "Define cross-language comment and
  interface…", which hides the dbt clause; with both skills installed, the dbt trial above routed to
  dbt-model-style. Not covered by any Acceptance line; recorded for the later removal of dbt-model-style.
- The copied `references/dbt-model.md` line 7 still says "the directory that holds this SKILL.md",
  and the copied validator's docstring still says "(dbt-model-style skill)"; both are kept verbatim
  by the identity design. Coding-style's own SKILL.md defines `<skill-dir>` correctly, and both agents
  resolved the paths without trouble.

## Re-run on 2026-12-16, at 3588fed5a

Fix range fc6bdac5c..3588fed5a: merge of trunk 767da12e3 (#221, which rewrote coding-style
SKILL.md/README and the description), re-applied dbt route/boundary/self-check lines, SKILL.md links
to `references/model-header.md` and `references/dotstar-passthrough.md`, description 185 chars,
release 3.104.0, `tests/test_skill_capability_boundaries.py` accepts `target/`.
`git diff --stat 767da12e3 3588fed5a` shows this branch's own change against trunk; no
`loom-workflow/` path in it.

Setup (every run): `git worktree add --detach <scratchpad>/at2 3588fed5a64713975ce93c4c61eb2911cbab2673`;
`git rev-parse HEAD` → `3588fed5a64713975ce93c4c61eb2911cbab2673`; `git status --short | wc -l` → `0`.
`claude plugin validate loom-code` → `✔ Validation passed`; `claude plugin validate loom-workflow` →
`✔ Validation passed with warnings` (one warning: unquoted `${CLAUDE_PLUGIN_ROOT}` in the
`PostToolUse` hook command — `loom-workflow/hooks/hooks.json`, not in this branch's diff against trunk).
`claude -p --model sonnet --plugin-dir <at2>/loom-code "List the skills ... coding-style ..."` →
`loom-code:coding-style`: "Define cross-language comment and interface…" (listing still cuts the
dbt clause). The default session model `hyper-coding-group[1m]` returned `unrecognized_model` for
`claude -p`, so both headless trials used `--model sonnet`.

- 1: re-tested — every surface of the line, at HEAD:
  - `cmp` dbt-model-style vs coding-style: `references/dotstar-passthrough.md`,
    `references/example-model.sql`, `references/model-header.md`,
    `checklists/dbt-model-self-check.md`, `scripts/validate_header.py` → all identical.
  - dbt-model-style SKILL.md with its frontmatter stripped (`split('---\n', 2)[2]`) diffed against
    `references/dbt-model.md`: only a leading blank line and line 122
    `](references/model-header.md)` → `](model-header.md)`.
  - `find loom-code/skills/coding-style -mindepth 2 -type d` → nothing.
  - `SKILL.md` "Applicability" (lines 26-33): "When you author, edit or review a dbt model, read
    references/dbt-model.md in full and follow it", plus links to `references/model-header.md` and
    `references/dotstar-passthrough.md`, and "the paths it names ... resolve from this skill's
    folder". "Self-check" (lines 118-119): "For a dbt model, run the after-writing steps in
    `references/dbt-model.md`: its checklist and
    `python3 <skill-dir>/scripts/validate_header.py <file-or-dir>`". Boundaries (lines 99-102)
    states the copy and the in-step test. Description: 185 chars, contains "dbt SQL models".
  - `python3 loom-code/scripts/check-skill-crossrefs.py` → `OK: all relative skill cross-references resolve.`
  - Criterion tests: `env -u FORCE_COLOR -u CLAUDE_CODE_SESSION_ID python3 -m pytest -q -p no:cacheprovider
    tests/test_coding_style_dbt_copy_identity.py loom-code/tests/test_coding_style_contract.py
    loom-workflow/tests/scripts/test_dbt_model_style_compaction.py
    tests/test_skill_capability_boundaries.py tests/test_loom_skill_description_catalog.py`
    → `54 passed in 1.22s`.
  - Full package suite (not run here): `python3 scripts/run_package_tests.py --loom-family`, executed
    by finalize-review.
- 2: re-tested — two new fresh general-purpose agents, pointed only at
  `<at2>/loom-code/skills/coding-style` (same restrictions as the first run), each in a new scratch
  dbt project with two seeded staging models that pass the validator (`✓ 2 file(s) clean.`, exit 0):
  - Agent A (English): `models/marts/mart_shop__customer_monthly_revenue.sql`. Agent B (Chinese):
    `models/intermediate/int_ops__ticket_resolution_time.sql`.
  - Files read, both: `SKILL.md`, `references/dbt-model.md`, `references/model-header.md`,
    `references/example-model.sql`, `references/dotstar-passthrough.md`,
    `checklists/dbt-model-self-check.md`, plus their own staging models. Neither read loom-workflow.
  - Agent A ran `validate_header.py` on its file → `✓ 1 file(s) clean.` exit 0, and on `models/` →
    `✓ 3 file(s) clean.` exit 0. Agent B: same two commands, same outputs, exit 0. Both also ran
    `checker_minimal.py` (no output, exit 0; it does not read `--` comments, as B noted).
  - My re-run of the coding-style validator on each `models/` → `✓ 3 file(s) clean.`, exit 0 (both).
  - Core rules, read from the files:

    | Rule | Agent A | Agent B |
    |---|---|---|
    | `final` no logic, no `AS` | bare column names from `monthly_revenue_with_region`; filter, `DATE_TRUNC`, `COUNT/SUM` in earlier CTEs | only `with_site.<col>`; `CASE`, `DATEDIFF`, `/ 3600.0` in earlier CTEs |
    | upstream CTEs uppercase + `SELECT *` | `ORDERS`, `CUSTOMERS` = `SELECT * FROM {{ ref(...) }}` | `OPS__TICKET_EVENTS`, `OPS__SITES` = `SELECT * FROM {{ ref(...) }}` |
    | column comments = business definition | `-- [OUTPUT] 已完成營收（新台幣）：這位顧客在這個月已完成訂單的金額合計，含稅；不含未完成與已取消訂單，不可當作下單總額使用` | `-- [OUTPUT] 結案時長（小時）：從開單到最後一次結案經過的小時數，含小數；未結案為空值，計算平均時請留意空值會被排除` |
  - Both end with `SELECT * FROM final` and put `config` in the `target.type=='redshift'` guard.
  - Evidence: model files in scratch (not committed), quoted above.
- 3: carried over — the fix range does not touch either validator; at HEAD
  `cmp loom-workflow/skills/dbt-model-style/scripts/validate_header.py
  loom-code/skills/coding-style/scripts/validate_header.py` → byte-identical. Brief re-confirmation:
  `<scratchpad>/a3_compare.py` ran both validators with identical args/cwd on 3 files (bundled
  example, a seeded staging model, one broken model missing `grain`/`purpose` with a malformed
  `keys`) for 6 invocations (dir, each file, missing manifest, no args) →
  `6/6 cases identical (exit code, stdout, stderr)`; dir exit 1 `2 violation(s) across 3 file(s).`,
  missing manifest and no args exit 2 on both.
- 4: re-tested —
  - `git diff 2f26540f9 HEAD -- loom-workflow/skills/dbt-model-style | wc -l` → `0`;
    `git diff 767da12e3 HEAD -- loom-workflow/ | wc -l` → `0`; `git ls-tree -r <rev> --
    loom-workflow/skills/dbt-model-style | shasum` → `f20ff27d2ccb` at both 2f26540f9 and HEAD; all
    seven files present. (The fix range itself shows `loom-workflow/` lines only because it includes
    the trunk merge of #221; none are this branch's.)
  - `test_dbt_model_style_compaction.py` passed (in the 54 above).
  - Headless trial, since coding-style's description changed: in a scratch dbt project,
    `claude -p --model sonnet --plugin-dir <at2>/loom-code --plugin-dir <at2>/loom-workflow
    --output-format stream-json --verbose --max-turns 4 "Review the dbt model
    models/staging/stg_shop__orders.sql against our dbt + Redshift style conventions ..."` → the
    session called `Skill {"skill":"loom-workflow:dbt-model-style"}`. Transcript
    `<scratchpad>/a4r-trigger.jsonl` (scratch, not committed).
