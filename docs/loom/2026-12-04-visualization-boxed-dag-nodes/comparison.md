# Comparison: auto-layout generator vs hand-drawn template (W2-01)

Both approaches drew the anonymized lineage fixture
(`docs/loom/2026-12-03-visualization-dag-drawing/lineage-fixture.md`:
29 models, 35 edges, descriptions from its Purpose column) in the boxed
style. This record covers intent Acceptance 6 (REQ-6) and supplies the
Acceptance 5 numbers (REQ-5) for each side.

**Winner: the hand-drawn template (template 12).** Both approaches pass every
measurable criterion, so the call rests on readability, and that part is a
judgment (see [Winner](#winner)).

## Inputs and how each number was measured

| Item | Path (under `evidence/`) | Produced by |
|---|---|---|
| Payload | `fixture-dag.json` | the fixture's Models table (id = Code, title = Model, body = [Purpose]) and its 35 Edges rows, unchanged |
| Generated diagram | `generated.md` | `python3 gen_dag_spike.py < fixture-dag.json` from `evidence/`, default width 180, exit 0; output unedited, one code block |
| Hand-drawn diagram | `hand-drawn.md` | one fresh agent drawing from `loom-workflow/skills/loom-visualization/templates/12-task-dependencies.md`; reply unedited |
| Edge tracer | `evidence/probes/trace_edges.py` at commit `96307f5b5` (removed afterwards: a measurement tool that guards no later regression) | stdlib only; restore with `git show 96307f5b5:docs/loom/2026-12-04-visualization-boxed-dag-nodes/evidence/probes/trace_edges.py`, run as `python3 probes/trace_edges.py <diagram>.md fixture-dag.json` from `evidence/` |

- **Edges**: `trace_edges.py` finds every box, follows the line from each `┬`
  on a box's bottom edge to the `┴` it reaches, and compares the recovered
  upstream→downstream pairs (union over all code blocks) with the 35 payload
  edges. Tracing was fully automated for both diagrams; no edge was traced by
  hand.
- **Tracer can fail**: two mutated copies, each confirmed to differ from the
  original, both made it exit 1. Removing the `┬` of
  `int_xx_ad__store_address` → `int_xx_ad__new_customer_profile` in hand-drawn
  block 4 gave "34 correct, 1 missing (A1 → NEW)" plus an unreached `┴`.
  Blanking one `│` under `int_xx_lnitem` in the generated block gave
  "missing R → P1" and "line … breaks at row 7".
- **Names, description lines, widest line, line count, turns, crossings**:
  also from `trace_edges.py` (display width via the skill's `width.py`).
  A turn is one corner a traced line passes; a jog is two turns.
- **align.py**: each code block piped alone to
  `python3 loom-workflow/skills/loom-visualization/scripts/align.py -`.

## Results

| Criterion | Generator spike | Hand-drawn template |
|---|---|---|
| Edges correct / missing / extra (of 35) | 35 / 0 / 0 | 35 / 0 / 0 (union of 5 blocks) |
| Models drawn, names in full (of 29) | 29 | 29 |
| Description lines per box | ≤2 (26 boxes 1 line, 3 boxes 2) | ≤2 (in every block) |
| Descriptions verbatim from Purpose | yes (all 29) | no: 3 edited (below) |
| Widest line (display columns, ceiling 180) | 178 | 172 (block 5) |
| Diagram lines | 198 | 123 (37 + 29 + 29 + 17 + 11) |
| Code blocks | 1 | 5 |
| `align.py` exit per block | 0 | 0, 0, 0, 0, 0 |
| Turns taken by traced lines | 240 (about 120 jogs) | 0 |
| Crossings | 0 | 0 |
| Boxes drawn more than once | none | `int_xx_ad__new_customer_profile` ×5, `int_xx_lnitem` ×2 |

Hand-drawn blocks:

| Block | Topic | Boxes | Widest | Lines | align exit |
|---|---|---|---|---|---|
| 1 | contract plan chain | 9 | 101 | 37 | 0 |
| 2 | contract length and subsidy | 9 | 145 | 29 | 0 |
| 3 | revenue | 6 | 99 | 29 | 0 |
| 4 | address and campus | 4 | 83 | 17 | 0 |
| 5 | direct attribute tables | 6 | 172 | 11 | 0 |

### Readability notes

Generator spike:

- **Long parallel lanes**: the 15 lines into `int_xx_ad__new_customer_profile`
  arrive as a 15-lane bundle; a lane such as
  `int_xx_ad__sales_channel` → `int_xx_ad__new_customer_profile` runs about
  155 rows down column 0 before it turns in.
- **Jogging lanes**: 240 turns. Lanes shift one column step per layer as the
  set of lanes in each gap changes, so a reader cannot follow a line by
  keeping to one column.
- **Layers do not mean depth**: the longest path in the fixture is 5 edges,
  but width-capped layering drew 11 box rows. Sources such as
  `int_xx_ad__sales_channel` sit in the third row, below boxes they do not
  depend on.
- No crossings and no repeated boxes: every model and edge appears once in a
  single block.
- These are the ceilings the spike's own docstring names (lanes not counted
  while layering, boxes packed left); its stated upgrade path is to count
  lanes while layering and place boxes under their upstreams.

Hand-drawn template:

- **No jogs**: every line runs straight down from its `┬` to its `┴`.
- **Long parallel lanes**: short ones only, e.g. block 2's two
  length-change lines run past the subsidy column for one layer; block 1's
  `int_xx_acd__contract__plan` → `int_xx_ad__new_customer_profile` runs
  beside the plan-change box.
- **Repeated boxes**: the sink appears in all 5 blocks, and `int_xx_lnitem`
  starts both block 1 and block 2. The reader must join five pictures to see
  the whole DAG; the reply says in prose that the repeats are the same model.
- **Descriptions edited** (fidelity against Acceptance 5's "descriptions
  from the Purpose column"): `int_xx_ad__near_campuses` dropped "reads A1 and
  A3" because the lines already show it; `×` became `x` in two descriptions
  because the drawer judged `×` ambiguous-width. `align.py` measures `×` as 1
  column and passes the generator's verbatim `×`, so the edit was not needed
  for the check; whether a terminal set to treat ambiguous-width characters as
  wide would misalign it was not tested.
- One drawing by one agent (n = 1); another agent may split differently.

## Template ambiguities the hand-drawer reported

| # | Ambiguity | Where | Recommended template fix |
|---|---|---|---|
| a | "each layer row fits within the width ceiling" — measured before or after splitting into sub-diagrams? | template 12, boxed-style condition | Say the condition is checked after any fan-in split: the boxed style applies when every sub-diagram's rows fit the ceiling. |
| b | The upstream `int_xx_lnitem` was repeated across sub-diagrams, but the template only allows repeating the downstream box | template 12, fan-in split paragraph | Allow any box to repeat across sub-diagrams (never twice inside one block; a template rule, since `align.py` does not reject it, verified in W2-02), and require one line naming each repeated box as the same model. |
| c | Layer labels when every model is in one layer (all 29 are `int_`) | template 12, "label each layer at the left" | Say: label layers only when the diagram holds more than one layer; when all models share one layer, state the layer once in the prose and draw no row labels. |
| d | node-structure's "add a body only when it adds detail" vs the user's request for a description in every box | `references/node-structure.md` content rule vs template 12 boxed style | Say in template 12 that in the boxed style each body is the supplied description (copied verbatim, at most three lines), and that a user's request for descriptions overrides the node-structure content rule. |

A related observation, not reported by the drawer: the edited descriptions
above suggest template 12 should also say to copy descriptions verbatim; the
fix for (d) covers it.

## Winner

**The hand-drawn template.**

1. Measurable criteria, in the order judged: edge correctness is 35/35 for
   both; widest line is within 180 for both (178 vs 172); `align.py` exits 0
   on every block of both. No measurable criterion separates them.
2. Readability decides, and **this is a judgment**, not a measurement. The
   generator's single block costs 240 turns, a 15-lane bundle and rows that do
   not track dependency depth; following one edge by eye means tracking a
   jogging lane for up to about 155 rows. The hand-drawn reply has no turns
   and groups the DAG into five chains a reader can take in one at a time,
   at the cost of five blocks, a repeated sink and repeated `int_xx_lnitem`.
   I judge straight, grouped chains easier to read than one correct but
   tangled picture.
3. Points against the winner, for W2-02 to carry: the three edited
   descriptions (template fix (d)), the upstream repeat the template does not
   yet allow (fix (b)), and a sample of one drawing. The generator's
   advantages — deterministic output, verbatim descriptions, one block — do
   not offset its readability on this fixture; its upgrade path (lane-aware
   layering) was not tried here.

W2-02 acts on this result: per the plan, a template win deletes the spike
only.

`evidence/gen_dag_spike.py` was removed in the W2-02 commit per the
keep-the-winner decision; its source stays in git history at `9a2a5317a`.
