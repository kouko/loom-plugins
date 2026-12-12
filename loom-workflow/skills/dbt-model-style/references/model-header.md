## 5. The header: two blocks (frontmatter payload + human-facing prose)

The header splits into **two separate `/* */` blocks** — this split is functional, not cosmetic:

> **Mechanism (adapt)**: this two-block design assumes your project **(a)** uses dbt `persist_docs` to write the model description into the warehouse table comment (column comments into column comments), and **(b)** has tooling that takes the **first `/* ... */` block** as the description (e.g. some sql→yml scripts use a non-greedy regex that grabs only the first block). Under that assumption, **only the first block reaches the table comment** — seen by humans reading the comment and by SQL-aware LLMs/MCPs (MCP = a Model Context Protocol server an agent queries, e.g. a Redshift comment server); the second block stays in the `.sql` for humans. If your project doesn't enable `persist_docs`, the two-block split is still a good readability convention — it just loses the "reaches the comment" incentive.

> **Is it wired up? (check once, per project)** — the "first block reaches the comment" payoff is **invisible from the `.sql` alone**, so confirm the machinery before maintaining the header on faith:
> 1. `dbt_project.yml` has `persist_docs: {relation: true, columns: true}` (or the model/folder-level equivalent).
> 2. After a `dbt run`, the comment actually landed — check with `\d+ <schema>.<table>` in `psql`, or `get_table_comment` via the redshift-comment MCP.
>
> **If step 2 confirms the comment landed** → the comment-reaching incentives apply (field-order-for-truncation at the ~1000-char list/search cut, `summary`/`purpose` keywords feeding `search_tables`, first block as the agent-facing description).
> **If the comment did not land** (whether `persist_docs` is off or just misconfigured) → treat §5 as **readability-only**: keep the two-block split + YAML shape (they still help humans and the validator), and keep `summary`/`purpose` keyword-rich (it still aids a human reading the `.sql`) — the keyword **MUST** is *not* cancelled; only its *`search_tables`-discoverability* incentive and the truncation-ordering rule go moot. Don't optimize for a comment nothing reads.
>
> `../scripts/validate_header.py` checks the header's **shape** (fields present, parseable YAML, balanced `/* */`) — it does **not** verify the comment persisted. The two steps above are the only persistence check.

### 5.1 First `/* */`: frontmatter + short narrative (→ table comment, for MCP/agent)

```sql
/* ---
title:   區域 B 每日指標值（雙來源合併）
summary: 來源 A（本地）+ 來源 B（forecast）合併後的每日指標值，來源 B 優先 / 來源 A fallback
grain:   一列 = 一個 (metric_date, entity_id)
purpose: 區域 B 每日指標值的日/月趨勢、entity 別分析；每日營運報表的指標來源
keys:
  primary: [metric_date, entity_id]
  join:    [metric_date, entity_id]
related:
  - { table: int_dim__entity_dimension, join_on: entity_id, adds: entity 基本資料 / 地區 / 分類 }
  - { table: int_metric__daily_dimension, join_on: [metric_date, entity_id], adds: 其他每日指標 }
sources: [int_metric__daily_value__region_b__source_a, int_metric__daily_value__region_b__source_b__by_sub]
refresh: 日更 T+1（依上游 FDW 延遲）
---

來源 B-only 的 row 沒對到來源 A 是正常現象（來源 A 只攤本地）。分析總值時用 daily_value（已 merge），勿用 from_source_a / from_source_b 的透明欄位相加。
*/
```

- **MUST** — the first `/* */` contains: ① a `---`-fenced **YAML frontmatter**, ② followed by a **1–3 sentence unstructured narrative** (context the frontmatter can't express — also written for the MCP/agent).

Field requirements are **layered** (staging isn't queried directly by analysts/MCP and is usually 1:1 with its source, so it's relaxed):

- **All layers MUST**: `title` (use the user's working language for the model name, replacing the old `# heading`), `summary`, `grain`, `sources`.
- **Consumer layers (intermediate / marts / dash) additionally MUST**: `purpose`, `keys` (`primary` + `join`).
- **Consumer layers SHOULD**: `related` (joinable dimension tables + `join_on` key + `adds` = what it expands — key to agent analysis efficiency; accept the manual-upkeep / possible-staleness cost), `refresh`.
- **Staging layer**: the four all-layer MUST fields suffice; `purpose` / `keys` / `related` are usually trivial and may be omitted.
- **MAY field**: `layer` (omit if inferable from name/path; if set, it overrides the validator's layer inference).
- **Order fields by importance** (`title` → `summary` → `grain` → `purpose` → `keys` → `related` → `sources` → `refresh`): if the description persists into a warehouse comment, tooling often **truncates to ~1000 chars** in list/search, so the most important must come first to survive.

#### Frontmatter content requirements

- **MUST — `grain` required and precise**: what one row represents ("one entity per day" / "one record per month per category"). This is the single most important field for understanding content + joining correctly.
- **MUST — strictly parseable YAML**: quote values containing `:` / `#` / leading whitespace and other special chars; lists use `[...]`; objects use `{ key: val }`.
- **MUST — `summary` / `purpose` carry analytical keywords**: an MCP's `search_tables` matches on comment keywords, so good ones improve the table's discoverability.
- **`keys.join` semantics**: the keys **downstream can JOIN this table on to expand analysis**. If there's no join key beyond the primary key (common for a single-upstream terminal mart), setting `join` = `primary` or **omitting `join`** is fine — don't fill it just for the sake of it.
- **Omit `related` when there's none**: list only tables that **really exist and can be joined to expand analysis**; if none, **omit the whole `related`** — don't fabricate.
- **Use `join_on`, not `on`**: the related join-key field is `join_on`. **A bare `on` is a reserved boolean in YAML 1.1** — PyYAML parses `on:` as `True` and the frontmatter breaks — which is exactly why we avoid it.

### 5.2 Second `/* */`: detailed business rules / mapping (human-facing, not in the comment)

```sql
/* 重要業務規則 / 過濾邏輯
   * 來源 B 優先、來源 A fallback，單一單位為 canonical
   * source flag: 'source_b' | 'source_a'

   業務邏輯 Mapping (如適用):
        - 分類名稱       來源代碼       來源名稱
*/
```

- **SHOULD** — put verbose business rules, filter logic, and mapping tables here, to avoid bloating the table comment.
- **Position: immediately after the first block and before `config`** (the two comment blocks are adjacent, then `config`, then the first CTE).

### 5.3 Common

- **MUST — every `/* */` must be closed.** An unclosed `/* ==` makes the rest of the file get eaten as comment text, breaking Redshift parsing and `dbt run`.
- **SHOULD** — when `config` (`sort` / `tags`) or the schema changes, keep the frontmatter (especially `grain` / `keys` / `sources`) and the narrative in sync — no drift.
