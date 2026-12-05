# Retire procedure

Paths are relative to this reference unless prefixed with the plugin root.

## Retire

1. Retire activates when an entry is no longer true and nothing currently
   replaces its value (a plain repeal, not a narrowing — that is
   Reconcile).
2. State the entry and why it no longer holds, in the user's language.
3. Require explicit user approval before deleting anything. Retire never
   deletes on the agent's own judgement alone, unlike Recall, Record, and
   Reconcile, which the agent may perform on its own judgement of need.
4. On approval, delete the concept file. Rely on Git history, not a
   `log.md`, as the archive of what it said and why it was retired.
5. Regenerate and validate the index after deletion; a stale link left in
   `index.md` is exactly the broken-index-target failure the validator
   already catches.
