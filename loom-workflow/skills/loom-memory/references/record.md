# Record

## Record

Record before the branch closes: facts observable while open belong in that
branch, never a separate post-merge branch/PR just to record known facts.
Only facts confirmable through real post-merge or installed behavior warrant
follow-up branches; batch them, never one PR per discovery. Lessons surfacing
after closing review exhausts its reviewed content instead ride the next
change's branch batched, never a recording-only branch; keep them in host
memory until that branch records them.

Almost nothing qualifies; zero to one durable lesson per change is normal.
Classify one candidate at a time; wanting eight records means the filter
has not been applied.

1. Classify before anything else: durable repository knowledge useful beyond
   this change. Reject open tasks/TODOs (use intent), session change narratives,
   verification/test-run records (use change evidence), one-off implementation
   slips (use commit messages), commit/PR-bound decisions (`git-memory`),
   personal preferences, machine-only facts (local paths/environments/installed
   versions), and unrelated single-host/tool behavior. Reject any excluded
   category before the repo-wide test: unfinished or unscoped work remains a
   task even if useful across the repository; repo-wide usefulness never
   overrides an exclusion. Would this still hold
   and help another contributor cloning this repository on a different machine
   with different tools? Failed candidates stay only in host memory: do not
   record them, and explain why.
2. Inspect the configured store before index access/writes. Initialize absent
   or empty directories with `init <store>`: bundled templates create README
   and index. Preserve populated stores; skip init. Apply entry legacy detection
   and stop for explicit migration; otherwise `validate <store>` first,
   stopping on every violation including missing index. Continue only if valid.
3. Read index matching/nearby live entries for equivalent, contradictory or
   narrowing knowledge. A match routes to `reconcile.md`, read in full;
   never create a second concept for the same subject.
4. Read `okf-profile.md`; write exactly one concept. Frontmatter: `type`,
   `name` equal to filename stem, `description` (one standalone durable
   relevance rule), `sources` with at least one `resource`. Body: `Trigger`,
   `Correct path`, `Why`; `Limits` only for real non-applicability boundaries.
5. Regenerate/validate per entry; Record is incomplete until validation is clean.
