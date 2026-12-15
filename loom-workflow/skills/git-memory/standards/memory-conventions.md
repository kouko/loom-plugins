# Memory Conventions

Shared schema for writing and retrieving memory trailers. The selected
procedure governs placement and diagram format.

## Memory trailers

### Schema (three core + two link trailers)

| Trailer | Value shape | When to use |
|---|---|---|
| `Decision:` | Why this approach was chosen, 1-3 sentences. May mention alternatives inline. | A non-obvious design choice where the alternative was a real contender |
| `Learning:` | Something discovered during the work that a future reader would want to know. | A surprising constraint, undocumented behavior, or insight worth keeping |
| `Gotcha:` | A specific trap future self or others should avoid. | A failure mode, easy-to-miss edge case, or policy limit hit during the work |
| `Related:` | `PR #<N>` — the PR anchor used for cross-reference | When this change builds on or relates to a prior PR |
| `Supersedes:` | `PR #<N>` (preferred) or a commit SHA — the earlier decision this one retires | When this change reverses or replaces a decision recorded in an earlier commit/PR |

All five are **optional**. A typical commit message has none. Memory-worthy
commits (usually 20–30% of commits) add one or more.

### Supersession & liveness

Commit messages are **immutable** — you cannot go back and edit an
earlier `Decision:` when it turns out wrong. So supersession points
**backward from the replacement**, not forward from the original: the
*new* commit carries `Supersedes: PR #<N>` (or `Supersedes: <sha>`)
naming the decision it retires.

Liveness is then **computed, never stored**. A recorded decision is
*live* unless some **later** commit's `Supersedes:` names it — matched by
the target's PR number (from a `(#N)` in the subject) or by SHA prefix.
`scripts/memory-grep.sh` builds the superseded-set by forward-scanning
the log and, by default, **shows live records only**; pass `--history`
to include superseded ones (tagged `[SUPERSEDED by …]`).

- **One field, no lifecycle states.** There is deliberately no
  `proposed`/`deprecated` status vocabulary — `Supersedes:` plus
  computed liveness covers the retire-and-replace case without a
  half-defined state machine.
- **Caveat:** a superseding commit outside `memory-grep.sh --since`'s
  window won't be seen — widen `--since` to resurface old supersessions.

### Format rules

- **Naming**: `Hyphenated-Title-Case:` (same family as `Signed-off-by:`,
  `Co-Authored-By:`, `Reviewed-by:`). The key is case-insensitive in
  practice; use this form consistently.
- **Line length**: soft 100 chars, hard 250 chars. Values longer than
  one line use RFC 822 folding — each continuation line starts with at
  least one space:

  ```
  Decision: Chose the two-layer i18n split over a single-policy
    approach because the API surface is natively English while the
    design layer must align with user language.
  ```

- **Multiple trailers of same kind**: repeat the key on a new line.
  Order does not matter.

  ```
  Learning: gws -s is a service filter, not scope specifier.
  Learning: Google Auth Platform UI localizes to ブランディング in JP.
  ```

### Readability guardrails

The reader of a trailer is a **future developer doing `git log`
archaeology** — often you yourself months later (cold), sometimes a
teammate. Technical, shares the codebase's vocabulary, but **was not
in the session** that wrote the trailer. Two guardrails calibrate the
value's wording for that reader. They tighten how you write a value;
they never change the key vocabulary or the folding mechanism above.

1. **Scannability — lead with the point.** The **first clause** of a
   trailer value must carry its point; elaboration goes to an RFC-822
   folded continuation line (the folding documented above), not a
   breathless multi-clause run-on. This generalizes the
   `Decision:`-only "1-3 sentences" guidance into a rule across **all**
   trailer types (`Decision:` / `Learning:` / `Gotcha:`): say the
   conclusion first, fold the supporting detail beneath it. The hard
   250-char line length is a **ceiling, not a target** — if a value
   approaches 250 chars on one line it almost certainly needs folding
   or splitting into two trailers, not a 250-char run-on.

2. **Expand session-ephemeral jargon.** A trailer must be legible to a
   reader who was **not in the session**. Expand or avoid one-off
   coinages — session-local labels like `P2`, ad-hoc cluster names, or
   a shorthand minted inside a single PR — because the reader cannot
   resolve them. Shared codebase / domain terms are fine: `gws`, a
   module name, an established acronym the team already uses need no
   expansion. The test: would a teammate who never saw this session
   understand the term? If not, spell it out. This is the
   audience-calibrated form of "translate the jargon your reader does
   not share."

### Dual-consumer invariant

A trailer has **two** consumers: the human archaeologist above **and**
a future **agent** doing `git log --grep='^Decision:'` retrieval or a
Non-Loom carrier verification (`git interpret-trailers` + the PR `## Memory`
section). The guardrails must serve both — they must never degrade the
machine/agent consumer.

- **Restructure, do NOT truncate.** "Scannable" means point-first with
  elaboration folded to continuation lines — it does **not** mean
  "shorter" or "fewer facts." Every retrievable fact is preserved;
  it is reordered, never removed. Shortening a trailer by dropping
  detail violates this invariant.
- **Keep the machine contract intact.** Trailer **keys stay
  line-anchored** (`Decision:` at the start of a line, so
  `git log --grep='^Decision:'` still matches) and continuation lines
  use standard RFC-822 folding (leading space) so
  `git interpret-trailers --parse --unfold` and `%(trailers)` reconstruct
  the full value. The guardrails change wording and structure, never
  the key vocabulary or the folding mechanism.
- **Net effect on the agent is positive.** Expanding session-ephemeral
  jargon (guardrail 2) **helps** the retrieving agent, which — like the
  cold human — was not in the session and cannot resolve one-off
  coinages. Self-containment serves both consumers identically.

### Before / after — restructuring a dense, jargon-heavy trailer

```
# Before: multi-clause run-on, leads with mechanism, "(P2)" unexpanded
Learning: a 3x3 variance re-test distinguished a position-induced
  regression from generation noise on the ambiguous exemption-boundary
  prompt (P2), which is why the second-pass review was retained even
  though the first pass already looked green to the reviewer.

# After: point first, detail folded, session-local "(P2)" expanded
Learning: keep the second-pass review even when the first pass looks
  green — a 3x3 variance re-test on the ambiguous exemption-boundary
  prompt (the highest-severity reviewer finding) showed the failure
  was a position-induced regression, not generation noise.
```

The *after* form preserves every fact (the 3x3 re-test, the prompt, the
regression-vs-noise distinction) — it reorders to put the actionable
conclusion in the first clause, folds the evidence beneath it, and
expands the session-local `(P2)` into "the highest-severity reviewer
finding" so a reader who was not in the session can follow it.

### Naming notes

- **Do not** use `X-` prefix (RFC 6648 deprecated the X- convention for
  custom headers; git trailers follow the same guidance).
- **Do not** use ALL-CAPS names like `MEMORY:` — only `BREAKING CHANGE`
  earned that exception via the Conventional Commits spec.
- **Avoid** single-word trailer names that clash with email headers
  (`Subject:`, `From:`).

## Diagram accessibility

Skip diagrams for routine changes. For architecture, flow or state changes,
prefix any diagram with one sentence explaining it for screen readers.
Use Mermaid in rendered repository docs. On forges without Mermaid rendering,
use ASCII where the caller permits it.

## Retrieval expectations

These conventions make retrieval cheap, but use **git's own trailer
parser** — do not invent a custom delimiter scheme on top of
`--pretty=format:'%(trailers:...)'`, because trailer values can
contain any character (pipes in shell snippets, colons in prose,
etc.) and will collide with any delimiter you choose.

```bash
# Per commit: extract all memory trailers via git's native parser
git log -1 --format='%B' "$sha" \
  | git interpret-trailers --parse --unfold \
  | grep -E '^(Decision|Learning|Gotcha|Related):'

# All PR bodies with a ## Memory section
gh pr list --state merged --limit 50 --json number,title,body \
  | jq '.[] | select(.body | contains("## Memory"))'
```

**Avoid** patterns like
`git log --pretty=format:'%h|%s|%(trailers:...)'` followed by
`IFS='|' read`, because a trailer value containing `|` (e.g.
`` Gotcha: `wc -l | tr -d ' '` matters here... ``) will split
the record incorrectly. Always round-trip through
`git interpret-trailers --parse`.

See `scripts/memory-grep.sh` for the packaged version.

### Pull retrieval (topic recall)

Retrieval is **pull, not push**: recall the few decisions relevant to
the task at hand, rather than pre-baking every decision into an
always-loaded file. Evidence for the pull default: a 2026 ETH Zurich
study found that **auto-generated, always-loaded context files reduced
agent task success by ~3% and raised inference cost by ~20%** — worse
than shipping no file at all — because over-detailed auto-generated
context distracts the agent (InfoQ, "The Value of Context Files for
Coding Agents", 2026-03; a small human-curated file gave only a ~4%
gain). On-demand retrieval avoids that. The packaged surface is
`memory-grep.sh`'s three filters:

| Flag | Scope | Notes |
|---|---|---|
| `--match=<regex>` | commits **and** PRs | case-insensitive; searches commit subject + trailer values, PR title + `## Memory` text |
| `--path=<pathspec>` | commits **only** | "which decisions touched this file?"; PR sections cannot be path-scoped |
| `--top=<n>` | commit display cap | newest first; the suppressed count is printed, never silently dropped |

**Liveness invariant.** `--match` / `--path` narrow the *view* only —
the supersession index is always built over full history. So a
decision retired by a commit that neither matches the topic nor touches
the path is still correctly hidden by default (add `--history` to see
it). Ranking is deliberately reverse-chronological with **no fuzzy
relevance score**, preserving deterministic retrieval (same query →
same bytes).
