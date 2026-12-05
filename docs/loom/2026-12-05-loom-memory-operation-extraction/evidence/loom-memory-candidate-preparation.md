# Isolated candidate preparation

Status: DONE_WITH_CONCERNS; candidate remains isolated. No repository edits,
commits, real-store operations, behavioral replay, Q1/Q3 verdict or application.

- Candidate root: `/private/tmp/loom-memory-candidate-package` (SKILL.md directly inside).
- Account: `/private/tmp/loom-memory-candidate-account.json`.
- Complete unified diff: `/private/tmp/loom-memory-candidate.diff`.
- Baseline-first full-paragraph obligation map: `/private/tmp/loom-memory-obligation-map.json` (47 blocks from both original files, including headings and frontmatter). This is an implementation crosswalk, not independent equivalence evidence.
- External proof: `/private/tmp/loom-memory-candidate-proof.py`; reuses original contract `_read`, `_section`, and operation names. Baseline RED: missing direct references/recall.md route; candidate GREEN. No permanent tests changed (net_test_lines: 0).

Account: whole package 12,571 -> 11,873 words (-698, 5.55246%);
95,266 -> 90,693 bytes (-4,573). Entry 1,508 -> 760 words (-748,
49.60212%); 10,251 -> 5,359 bytes (-4,892). Gate account PASS means
account integrity only. Whole-package Q2 is RESHAPE, below automatic PROCEED.

Changed files: SKILL.md; references/operations.md; added references/recall.md,
references/record.md, references/reconcile.md, references/retire.md.
README.md, OKF profile, all scripts, templates and historical evals checked
byte-identical. Original baseline verify PASS with the supplied external digest.

Five silent-edit sweeps, by rereading complete changed paragraphs against baseline:

1. Dropped sentences: four detailed operation sections retained; Record uses
   the original entry's full timing and scarcity paragraphs, including the
   closing-review exhaustion exception and host-memory deferral. Shared
   activation and failure clauses remain verbatim. Intro/git-memory/resource
   map compression preserves their roles and independence.
2. Numbers: OKF v0.2; four operations; three passive triggers; two-level root
   fallback; zero-to-one lesson; eight-candidate warning all preserved.
3. Names: operation identities, sources[].resource, schema/body fields,
   git-memory carriers, generated index and reserved filenames retained.
4. Obligation/polarity: index first/bounded reads, no guessing, no automatic
   legacy migration, populated-store validation, all-offenders failure,
   equivalent-content preservation, exactly one current concept and Retire
   explicit approval retain their original direction. No new deletion grant.
5. Cross-references: direct routes resolve; Record's sibling OKF and Reconcile
   paths rewritten relative to references; operations.md retains compatibility
   route. Entry defines plugin-root fallback; references retain plugin-prefixed
   script paths and explain relative-reference resolution.

Concerns for independent evaluation: existing tests intentionally pin inline
sections and the Record digest, so they need justified adaptation only after
independent behavioral evidence. Historical eval files remain unchanged and
are not claimed as fresh evidence. The entry retains some duplicated shared
legacy/failure wording; no extra compression was forced to chase 10%.
