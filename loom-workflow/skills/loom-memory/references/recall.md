# Recall

## Recall

1. Locate configured store. Report absent store or empty matches plainly as
   normal no-memory; continue the task, never create a store to fix a miss.
2. Apply entry corruption/legacy safeguards. Use `AGENTS.md` as the concise
   index and run targeted search (`grep` or single-file read) inside
   `docs/loom/memory/` to select only bounded, plausibly matching entries.
   Do not read the full `index.md` into context or open all bodies.
3. For each opened lesson, verify every file, flag, skill or command named in
   its trigger/correct path still exists in the repository before acting.
   Explicitly surface vanished references as stale evidence, never actionable facts.
4. Report findings point-first, citing concept files, not raw frontmatter.
