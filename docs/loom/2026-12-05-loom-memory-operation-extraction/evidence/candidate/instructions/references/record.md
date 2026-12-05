# Record procedure

Paths are relative to this reference unless prefixed with the plugin root.

## Record

**When:** before the branch closes. A fact already known while the branch
is still open — one that did not require the merge to observe — belongs in
that same branch, never a separate post-merge branch: a branch and a pull
request opened only to write down something already known is pure overhead
the close-out should have absorbed. The one exception is a fact only
confirmable by observing real post-merge or installed behavior; that
genuinely needs a follow-up branch, and those are batched rather than one
pull request per discovery. A lesson that surfaces only after a closing
review has spent its last reviewed content is the same case: it rides the
next change's branch batched, which is still not a branch opened to record.
Such a lesson stays in host memory until the next change's branch records it.

**How much:** almost nothing qualifies. Most of what a change surfaces is
not a durable lesson — a one-off implementation slip belongs in its commit
message, a verification result belongs in the change's evidence, an
unfinished item belongs in an intent. Zero to one
durable lesson per change is the normal outcome. The filter below judges
one candidate at a time, so it cannot see the other signal: wanting to
record eight things at once means the filter has not been applied yet.


1. Classify the candidate against this filter before anything else. It
   must be a durable repository lesson — knowledge that stays true and
   useful after this change is long forgotten. It fails the filter, and
   is not recorded here, when it is instead:
   - an open task or TODO,
   - a narrative of what changed in this session,
   - a verification or test-run record,
   - a decision whose relevance is bound to one commit or PR (`git-memory`
     owns that),
   - a personal preference unrelated to the repository,
   - a fact true only on one machine (local paths, local environments,
     installed tool versions), or
   - behavior of one agent host or tool unrelated to the repository.

   Then apply the repo-wide test: would this still hold and help another
   contributor who clones this repository on a different machine with
   different tools? A candidate that fails it stays only in host memory;
   say why it was not recorded.
2. Inspect the target store (default `docs/loom/memory/` at the repository
   root unless the repository already keeps its store elsewhere) before index access or concept writes.
   Initialize an absent or empty directory with `init <store>` using
   `${CLAUDE_PLUGIN_ROOT}/skills/loom-memory/scripts/loom_memory.py`;
   this creates `README.md` and `index.md` from the bundled templates.
   Preserve existing populated stores: skip initialization, detect legacy
   README-indexed stores as described in the entry’s **Legacy stores** section and stop
   for explicit migration. For other populated stores, run
   `validate <store>` first and stop on any violation, including a missing
   index; continue only with a valid store.
3. Read `index.md` and search matching or nearby entries for one that
   already says this, or says something this would contradict or narrow.
   A match routes to Reconcile: read `reconcile.md` in full first — never create a second concept for the
   same subject.
4. Choose `type`, a filename (the concept's `name` must equal its stem),
   and write the frontmatter: `type`, `name`, `description` (one
   standalone durable relevance rule), `sources` with at least one
   `resource`.
5. Write the body: `Trigger`, `Correct path`, `Why`, and `Limits` only
   for a real non-applicability boundary — see `okf-profile.md`.
6. Run `${CLAUDE_PLUGIN_ROOT}/skills/loom-memory/scripts/loom_memory.py
   regenerate-index <store>` then `validate <store>` (that script is
   `skills/loom-memory/scripts/loom_memory.py` inside this skill's own
   directory). Do not consider Record complete until validation is clean.
