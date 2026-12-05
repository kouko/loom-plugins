# Recall procedure

Paths are relative to this reference unless prefixed with the plugin root.

## Recall

1. Locate the store: `docs/loom/memory/` at the repository root unless the
   repository already keeps its loom memory store elsewhere. Its absence is a normal no-memory result — report it
   and move on; never treat a missing store as an error to fix.
2. If the store exists but has concept files with no `index.md`, that is
   structural corruption, not a normal miss. Stop, name it explicitly, and
   direct the user to
   `${CLAUDE_PLUGIN_ROOT}/skills/loom-memory/scripts/loom_memory.py validate
   <store>` (the `skills/loom-memory/scripts/loom_memory.py` file inside
   this skill's own directory) or, when the store is the pre-OKF legacy
   shape, the explicit migration operation. Do not fall back to scanning
   concept files directly — that defeats the bounded-load property the
   index exists for.
3. Read `index.md`. Its grouped, one-line-per-entry shape is enough to
   decide which entries might match without opening anything else.
4. Open only the entries whose description plausibly matches the current
   need. An empty match set is a normal no-memory result.
5. For every entry opened, verify every file, flag, skill, or command it
   names by its own trigger or correct-path text still exists in the
   repository before treating the lesson as actionable. A lesson naming a
   file that is gone is stale — surface that explicitly rather than
   silently acting on outdated advice.
6. Report findings point-first, citing the concept file, not a raw
   frontmatter dump.
