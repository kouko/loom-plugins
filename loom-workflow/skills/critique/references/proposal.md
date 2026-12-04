## Mode: proposal

An untriaged list, plan, or prose recommendation is a draft: every item must
earn its place through evidence grounding and necessity.

```
NO MULTI-ITEM PROPOSAL SHIPS WITHOUT TRIAGE
```

Do not call every item a good idea or hide unneeded work behind priorities.
The output is a decision surface, not the original proposal annotated in
place.

### Gate function

Run these five steps in order:

1. **ENUMERATE-OR-DECOMPOSE.** Surface every concrete item.
   - **List or plan:** each numbered item, bullet, or P0/P1/P2 entry is one
     target.
   - **Prose:** extract the recommendation and each supporting claim. The main
     verb phrase is usually the recommendation; clauses introduced by
     "because," "since," "given," or "so that" are supporting claims. Split
     compound claims before judging them.

2. **GROUND.** Assign one evidence-grounding value to every item:
   - `GROUNDED` — supported by a citation, measurement, or documented failure
     mode.
   - `HEURISTIC-OK` — uncited, but its mechanism is industry-known.
   - `SPECULATIVE` — intuition or a novel claim without support.

3. **ESSENTIAL?** Assign one necessity value:
   - `ESSENTIAL` — load-bearing for the stated goal; removal breaks the
     proposal.
   - `SPECULATIVE` — future-proofing, "nice to have," or optimization for a
     hypothetical case.

4. **TRIAGE.** Map the two values through the matrix below, then apply the
   DEFER fall-through rule.

5. **PRESENT.** Show three buckets — KEEP, DEFER, DROP — with a one-line
   reason per item. Put `KEEP-WITH-CAVEAT` items in KEEP and state the caveat.
   Do not intermix the full original list with verdicts.

### The triage matrix

| Grounding | ESSENTIAL | SPECULATIVE necessity |
|---|---|---|
| **GROUNDED** | KEEP | DEFER |
| **HEURISTIC-OK** | KEEP-WITH-CAVEAT | DEFER |
| **SPECULATIVE** | KEEP-WITH-CAVEAT | DROP |

- **KEEP** — ship as-is.
- **KEEP-WITH-CAVEAT** — ship, but expose weak grounding such as "n=1,"
  "industry intuition," or "no benchmark yet."
- **DEFER** — exclude from the current proposal and record the event that
  would make it relevant.
- **DROP** — remove it; the assumption does not justify the cost.

**DEFER fall-through.** DEFER is valid only with an **articulable re-trigger
condition**: a concrete observation or event that could change the verdict. If
none exists, **fall through DEFER to DROP**. "Do it later," a lower priority,
gradual ecosystem change, or an unspecified future need is not a re-trigger.
This keeps DEFER from becoming a parking lot that disguises "ship everything."

### Judgment rules

- "Future-proofing," "in case we need it," and "nice to have" are
  `SPECULATIVE` necessity unless tied to the present goal.
- A weak source does not automatically mean DROP: an essential item may be
  KEEP-WITH-CAVEAT.
- A grounded item is not automatically necessary: GROUNDED × SPECULATIVE maps
  to DEFER and still needs a re-trigger.
- P0/P1/P2 ranks do not replace triage. A low-priority promise remains work
  unless it becomes DEFER with a re-trigger or DROP.
- Judge each claim of compound prose separately. One grounded clause lends no
  evidence to its neighbors.
- If five or more items survive without a DROP, recheck whether necessity
  judgments were too charitable; this is a diagnostic, not a quota.

### Output contract

```markdown
## KEEP
- Item — verdict inputs and why it is load-bearing.
- Item (caveat: weak grounding) — why it still survives.

## DEFER
- Item — re-trigger: <observable condition>.

## DROP
- Item — unsupported, unnecessary, or no valid re-trigger.
```

Name both the grounding and the necessity result in the reason whenever
ambiguity matters.

**Compact example.** For "rewrite auth to JWT because it is stateless, scales
better, and is the industry standard," first decompose the recommendation and
its three claims. A cited statelessness claim may be GROUNDED × ESSENTIAL →
KEEP. The rewrite may be HEURISTIC-OK × ESSENTIAL → KEEP-WITH-CAVEAT. A
scalability claim may be GROUNDED × SPECULATIVE → DEFER with "when this
workload is benchmarked" as its re-trigger. An uncited "industry standard"
claim is SPECULATIVE × SPECULATIVE → DROP. The example illustrates the
process; do not copy its verdicts when the evidence or stated goal differs.

Automatic self-triggering on the assistant's own proposed backlog is deferred.
Reconsider only after at least ten successful user-triggered audits and an
explicit user request for self-firing.
