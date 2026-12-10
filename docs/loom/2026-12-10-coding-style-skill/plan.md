# coding-style skill — plan
intent: 2026-12-10-coding-style-skill@a26c872
spec: docs/loom/2026-12-10-coding-style-skill/spec.md@a26c872

## Current State Evidence                  # needs-design: no — five lines, ≤30 words each
- Forward: loom-code skills follow flat-folder convention; SKILL.md token cap ~6,000; module criteria (change/add/remove/locate) each have executable checks; tests live in loom-code/tests/ not inside skill folder
- Reverse: test_engineering_quality_contract.py ensures four canonical references exist and runtime callers reference loom-code:engineering-quality; skill cross-ref checks (check-skill-crossrefs.py) validate internal links
- Error: format rules redefined in skill conflict with existing formatter linting (Black/Prettier/gofmt/shfmt); inline comment rules must not overlap formatter scope; checker must limit to generic comment patterns only
- Data: industry research (formatting delegated to tools; comment quality stays human/LLM-reviewed; why-not-what consensus; interface docs mandated per language); skill conventions from repo's skills/ directory (no nested subfolders; each skill single-level; test at `<plugin>/tests/`)
- Boundary: manifest globs (**/cli/**, **/api/**, **/commands/**, **/*.tsx, **/templates/**) do not cover skill artifacts; skill placement in loom-code repo follows skill/gate artifact type; flat folder constraint enforced by test_skill_folder_flatness.py

## Task DAG

### Wave 1

**W1-01 Create coding-style skill package skeleton**  after: none  acceptance: 1, 2
- Files: `loom-code/skills/coding-style/SKILL.md`, `loom-code/skills/coding-style/references/`, `loom-code/.claude-plugin/plugin.json` (bump to 3.10.0), `loom-code/README.md` (version table entry)
- Test: A1 positive: skill-SKILL-md-exists-passes-token-cap; negative: nested-subfolder-under-coding-style-breaks-flatness; A2 positive: skill-references-engineering-quality; boundary: single-level-coding-style-passes-flatness
- Risk: agent-decided — skill folder flatness must not break tree-walking tests; plugin manifest bump and README version entry checked by `test_current_release_metadata_is_synchronized`

**W1-02 Add four language reference files**  after: W1-01  acceptance: 3
- Files: `loom-code/skills/coding-style/references/python.md`, `typescript.md`, `shell.md`, `swift.md`
- Test: A3 positive: all-four-ref-files-exist-referenced-from-SKILL-md; negative: missing-any-ref-file-causes-SKILL-md-missing; boundary: each-ref-file-follows-repo-convention-no-restated-formatting
- Risk: agent-decided — each reference file follows repo convention (single-level content, no restated formatting rules, formatter points to existing tooling); references from SKILL.md use relative paths `references/<lang>.md`

### Wave 2

**W2-03 Add minimal comment checker script**  after: W1-02  acceptance: 5
- Files: `loom-code/skills/coding-style/scripts/checker_minimal.py`
- Test: A5 positive: checker-runs-on-prohibited-patterns-exits-zero-on-compliant; negative: checker-does-not-flag-formatter-patterns-delegated-to-tools; boundary: scope-limited-to-change-narration-restating-code-SQL-deferred
- Risk: agent-decided — checker scope limited to prohibited patterns only (change-narration, restating code); SQL specifics deferred to dbt integration completes

**W2-04 Add self-check test and install-layout dependency**  after: W2-03  acceptance: 4, 6
- Files: `loom-code/tests/test_coding_style_flatness.py`, `loom-code/tests/test_coding_style_contract.py`
- Test: A4 positive: test-coding-style-flatness-runs-passes; negative: nested-subfolder-under-coding-style-fails-flatness; A6 positive: test-coding-style-contract-runs-exit-zero-compatible; negative: missing-canonical-reference-causes-contract-failure
- Risk: agent-decided — test patterns follow existing test conventions; installer layout validates loom-code:engineering-quality public provider; contract mirrors test_engineering_quality_contract.py structure (four references, no root duplicate, runtime callers use public provider)

## Simplicity check
- none found

## Questions asked
① — what — 「將 coding-style skill 整合到 loom-code 時，是將 SQL 細節納入同一版本還是等 dbt-model-style 整合後補足？」 (user's verbalised choice: defer SQL, Option B — recorded by intent's Constraints)
① — consequence — 「如果只做通用規則而 defer SQL，日後整合 dbt-model-style 時是否需要額外邏輯搬移？」 (agent-decided: boundary between coding-style and engineering-quality explicit in SKILL.md; design decision recorded in spec.md)
① — consequence — 「技能放入 loom-code 而非其他 plugin，是否會影響跨 plugin 的檢查一致性？」 (agent-decided: engineering-quality boundary demarcation in SKILL.md addresses this; see spec.md Design decision line)
① — what — 「minimal checker 範圍是否應該包含 inline 註解檢查還是只檢查變更敘述？」 (user chose Option A: minimal checker covers prohibited patterns only (change-narration, restating code), inline allowed at important nodes; SQL deferred)
① — what — 「四種語言 reference 是否需要包含 formatter 使用說明，還是只列出慣例？」 (agent-decided: reference defines docstring/comment conventions and formatter guidance; format points to existing formatter per language — design decision in spec.md)

## Risks
1. agent-decided — skill folder flatness: nested subfolders under `coding-style/` could break `test_skill_folder_flatness.py`; must keep single-level structure
2. agent-decided — format rule overlap: inline comment rules must not redefine what formatters already enforce; checker scope limited to prohibited patterns only (change-narration, restating code)
3. agent-decided — SQL defer boundary: when dbt-model-style integrates, must ensure coding-style SQL rules do not duplicate or conflict with dbt-model-style's; boundary marked in SKILL.md
4. agent-decided — checker maintenance: minimal checker in v1 covers generic prohibited patterns only; SQL specifics will require separate script when dbt integration completes
5. Independent review from a different model family — agy (Antigravity) is available but its model family is unverified; continue without waiting