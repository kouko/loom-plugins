# coding-style skill — spec
intent: 2026-12-10-coding-style-skill@a26c872
pre-build-review: not-required — internal skill artifact; no security, privacy, data, public contract, or cross-system risk; requirements fully pinned by the confirmed intent

## Requirements
REQ-1 — skill package in loom-code → Acceptance #1
  WHEN the loom-code plugin is installed, the coding-style skill shall exist at loom-code/skills/coding-style/ following repo skill conventions (flat single-level subfolders, SKILL.md token cap, module criteria, tests in loom-code/tests/), self-contained without references to this repo's development records or other plugins' internal paths
  Carried: placed in loom-code plugin

REQ-2 — generic comment doctrine → Acceptance #2
  WHEN a fresh-context agent writes or reviews code in Python, TypeScript, Shell, or Swift, the SKILL.md shall mandate: interface/public items require doc comments; function-internal comments only explain why or non-obvious intent; inline comments allowed at important flow nodes and non-obvious logic for human readability; prohibited: change-narration comments (what this change did), restating what the code does; format rules delegated to existing formatters per language
  Carried: comment stance (interface + why + inline allowed); SQL rules deferred to dbt-model-style integration

REQ-3 — four language references → Acceptance #3
  WHEN the skill is installed, it shall provide four reference files (Python, TypeScript, Shell, Swift), each defining that language's docstring/comment conventions and formatter guidance; format rules point to existing formatters, not restated inline
  Carried: languages (Python, TypeScript, Shell, Swift); format delegated to formatters

REQ-4 — temporary/throwaway code coverage → Acceptance #4
  WHEN a fresh-context agent writes a temporary script, the skill's applicability text shall explicitly cover temporary/throwaway code; output conforms to SKILL.md's generic comment rules (SQL details deferred to dbt integration)
  Carried: temporary code also follows the skill

REQ-5 — minimal checker script with recomputable pass/fail on prohibited patterns → Acceptance #5
  WHEN the skill provides a checker script, running it on representative cases containing prohibited patterns (e.g., "this change..." in comments) shall produce a recomputable pass/fail result; only generic rules checked, SQL specifics deferred
  Carried: minimal checker (Option A); SQL deferred

REQ-6 — dbt-model-style unchanged, boundary with engineering-quality explicit → Acceptance #6
  WHEN the skill is installed, dbt-model-style remains separate and unchanged; SKILL.md shall clearly demarcate coding-style's responsibility (comment style and interface docs) from engineering-quality's (naming, abstraction, Rule of Three); any mention of dbt-model-style rules marked "reserved for dbt integration"
  Carried: boundary with engineering-quality explicit; dbt-model-style unchanged

## Design decision
- Comment philosophy: interface comments required, in-function only why/non-obvious intent, inline allowed at important flow nodes/non-obvious logic — user chose compromise stance. agent-decided.
- SQL-specific rules (final CTE zero-logic, no emoji in comments, 3-site sync) deferred until dbt-model-style integration — user chose Option B. agent-decided.
- Minimal checker script included in v1 — user chose Option A despite complexity critique caveat. agent-decided.
- Format rules delegated entirely to existing formatters (Black, Prettier, gofmt/swift-format, shfmt) — aligns with industry practice. agent-decided.
- Skill placed in loom-code plugin — user chose loom-code. agent-decided.
- dbt-model-style boundary: coding-style = comment style + interface docs; engineering-quality = naming/abstraction/Rule of Three. agent-decided.

## Alternatives considered
- Include SQL rules now by duplicating from dbt-model-style — rejected: user chose deferral (Option B) to avoid duplication and wait for integration.
- No checker script in v1 — rejected: user chose Option A despite complexity critique noting ~150-250 lines of ~400-600 total.
- Centralize formatting rules in skill — rejected: industry consensus (Go/Rust/Black/Prettier) delegates to tools; comment quality stays human/LLM-reviewer job.
- Merge with engineering-quality — rejected: different artifact type (style vs design), different review lenses; user explicitly asked for boundary in SKILL.md.

## Current state evidence
- Forward: loom-code/skills/engineering-quality/SKILL.md :: standards consultation provider for baseline/tests/code-design/docs; test_engineering_quality_contract.py :: four canonical references, no root duplicate, runtime callers use public provider
- Forward: loom-workflow/skills/dbt-model-style/SKILL.md :: MUST/SHOULD/MAY + (adapt) skeleton, self-check checklist, validate_header.py, two-block header, final CTE zero-logic, 3-site sync, no emoji in comments
- Reverse: loom-code/tests/test_engineering_quality_contract.py :: contract test pattern for a standards skill (four references, caller routing, private standard isolation)
- Data: industry research: formatting → tools; comment quality human/LLM-reviewed; why-not-what consensus; interface docs mandatory (Go/Rust/PEP 257); LLM anti-patterns (change-narration, restating, stale comments)
- Boundary: coding-style is skill/gate artifact, not interface surface (manifest globs: **/cli/**, **/api/**, **/commands/**, **/*.tsx, **/templates/**)

## UI flows
N/A — engineering change; no user-visible interface surfaces change. The skill is an agent-facing contract consumed by fresh-context agents during implementation/review.