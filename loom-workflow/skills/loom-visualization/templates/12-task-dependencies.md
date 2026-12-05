target: coding-harness

# Task dependencies

## When to use

Use this shape for a task plan with parallel prerequisites and a join, and for
any DAG or data lineage (such as dbt models) where upstreams fan out and join.
An arrow points from a prerequisite to the task it enables. A join requires all
incoming prerequisites: D can start only after B and C finish. This is not a
conditional choice; use `templates/03-branching-decision.md` when one answer
selects a path.

## Table

| Prerequisite | Enabled task | Meaning |
|---|---|---|
| A: 定義介面契約 | B: 建立 API | B waits for A |
| A: 定義介面契約 | C: 撰寫用戶端 | C waits for A; B and C may run in parallel |
| B: 建立 API | D: 執行整合測試 | D waits for B |
| C: 撰寫用戶端 | D: 執行整合測試 | D also waits for C |

## ASCII

A reply defaults to the table above; draw this when the dependency shape itself
is the information, or when the destination does not render markdown. No
generator covers a join. Draw in box-drawing glyphs, one layer per row, and
verify with `python3 <skill-dir>/scripts/align.py -` (`<skill-dir>` is defined
in `SKILL.md`).

Two styles draw the nodes. Use the boxed style when every description fits in
three lines at the box's width and each layer row fits within the width
ceiling: each node is one box holding its name, a `├──┤` separator and one to
three description lines (example at the end of this section). A box may be as
wide as its layer row allows within the width ceiling; the 40-cell budget in
`references/node-structure.md` is for generator payloads, not this template.
Check the row
condition after any fan-in split (below): the boxed style applies when every
sub-diagram's rows fit within the ceiling. Otherwise, draw
names only and put the descriptions in a table, one model per cell, beside the
diagram. When the user explicitly asks for either style, follow that request.

The width ceiling is 180 display columns by default. A width the user names in
the conversation or in the project's instructions replaces the default. A
diagram within the ceiling stays in one code block.

- Each node is a box named directly: the task title or the model name.
  Abbreviate only a name too long for the width ceiling, then add a key below
  the diagram with one name per cell.
- A `┬` on a box's bottom edge starts each outgoing line (fan-out); a `┴` on a
  box's top edge, under a `▼`, ends each incoming line (fan-in). Each edge has
  its own `┬` and its own `┴`; never share a junction between two edges, so
  every edge can be traced. Each join lands in its downstream box, so its
  direction is unambiguous.
- Every node in the data has at least one edge drawn.
- Past the width ceiling, split the diagram into layers stacked vertically
  rather than widening a row.

```
   ┌──────────────────────────┐
   │ A: 定義介面契約          │
   └───┬──────────────────┬───┘
       ▼                  ▼
┌──────┴──────┐   ┌───────┴───────┐
│ B: 建立 API │   │ C: 撰寫用戶端 │
└──────┬──────┘   └───────┬───────┘
       ▼                  ▼
┌──────┴──────────────────┴─────────┐
│ D: 執行整合測試                   │
└───────────────────────────────────┘
```

Both B and C become available after A. The two incoming lines to D mean D
waits for both tasks, not whichever finishes first.

When every model sits in one layer, name that layer once in the prose instead
of labelling rows. For a data lineage that spans more than one layer, label
each layer at the left, source → staging → int → mart:

```
source       ┌─────────────┐   ┌─────────────┐
             │ raw_orders  │   │ raw_users   │
             └──────┬──────┘   └──────┬──────┘
                    ▼                 ▼
staging      ┌──────┴──────┐   ┌──────┴──────┐
             │ stg_orders  │   │ stg_users   │
             └──────┬──────┘   └──────┬──────┘
                    ▼                 ▼
int          ┌──────┴─────────────────┴──────┐
             │ int_orders_joined             │
             └───────────────┬───────────────┘
                             ▼
mart         ┌───────────────┴───────────────┐
             │ fct_orders                    │
             └───────────────────────────────┘
```

An edge that skips a layer runs as a straight vertical lane outside the boxes
of the layers it passes: `┬` on the upstream bottom edge, `▼` then `┴` on the
downstream top edge. When one box takes more incoming lines than fit within
the width ceiling, split the fan-in into sub-diagrams, each in its own code
block and each ending at the same downstream box; together the sub-diagrams
draw every incoming line once. Any box, upstream or downstream, may repeat
across sub-diagrams, while inside one code block each box appears once. Below
the sub-diagrams, add one line telling the reader that each repeated box is
the same model:

```
staging  ┌──────────────┐  ┌──────────────┐
         │ stg_stores   │  │ stg_regions  │
         └─┬──────────┬─┘  └──────┬───────┘
           │          ▼           ▼
int        │       ┌──┴───────────┴──┐
           │       │ int_store_area  │
           │       └────────┬────────┘
           ▼                ▼
mart     ┌─┴────────────────┴──────────┐
         │ dim_store                   │
         └─────────────────────────────┘
```

```
staging  ┌──────────────┐  ┌──────────────┐
         │ stg_owners   │  │ stg_channels │
         └──────┬───────┘  └──────┬───────┘
                ▼                 ▼
mart     ┌──────┴─────────────────┴────┐
         │ dim_store                   │
         └─────────────────────────────┘
```

Both blocks end at the same `dim_store` model.

In the boxed style the name stays on the box's first line, the `├──┤`
separator follows, and the body is the supplied description, copied as given
and wrapped to at most three lines. In the boxed style the supplied
description overrides the `references/node-structure.md` rule to add a body
only when it adds detail. Keep an ambiguous-width symbol such as `×` out of
the column that sets the box's width, as `SKILL.md` says; reword a description only when
`align.py` fails on it. Every edge rule above still holds, so `fct_orders`
takes one `┴` per incoming line:

```
source   ┌────────────────────────┐   ┌────────────────────────┐
         │ raw_orders             │   │ raw_users              │
         ├────────────────────────┤   ├────────────────────────┤
         │ 每日匯出的原始訂單     │   │ 會員系統的原始帳號資料 │
         └───────────┬────────────┘   └───────────┬────────────┘
                     ▼                            ▼
staging  ┌───────────┴────────────┐   ┌───────────┴────────────┐
         │ stg_orders             │   │ stg_users              │
         ├────────────────────────┤   ├────────────────────────┤
         │ 統一欄位名稱與型別     │   │ 排除測試帳號           │
         │ 金額換算成新台幣       │   │ 每位會員保留一列       │
         └───────────┬────────────┘   └───────────┬────────────┘
                     ▼                            ▼
mart     ┌───────────┴────────────────────────────┴────────────┐
         │ fct_orders                                          │
         ├─────────────────────────────────────────────────────┤
         │ 每筆訂單一列，附上會員屬性                          │
         │ 訂單日期取台北時間                                  │
         │ 下游報表的唯一訂單來源                              │
         └─────────────────────────────────────────────────────┘
```

## Mermaid

```mermaid
flowchart TD
    A["A: 定義介面契約"] --> B["B: 建立 API"]
    A --> C["C: 撰寫用戶端"]
    B --> D["D: 執行整合測試"]
    C --> D
```

## Common mistakes

- Drawing B and C in a fixed sequence when they can proceed in parallel.
- Drawing a conditional choice at the split: A enables both tasks.
- Omitting one incoming prerequisite to D or treating the join as an either-or
  decision; D waits for all incoming prerequisites.
- Naming a node only "task" or "done"; each title must stand alone, with a
  body only for distinct detail per `references/node-structure.md` (in the
  boxed style, the supplied description).
- Replacing names with codes that need a separate legend, or putting several
  models in one legend cell.
- Leaving a node with no line, or ending a join on a bar between boxes, so the
  reader cannot tell which box it flows into.
