# Keep a review after a trunk update

When the trunk moves again, start from step 1. Never ask the user in this
procedure.

1. Run `"<loom-code>/scripts/loom-python" --repair sync-trunk`. When only release
   version numbers or the changelog conflict, merge the trunk yourself, taking its
   text there, and put this change's changelog section back on top. When the
   trunk has since released this change's number or a higher one, move the release
   to the next free number above every trunk release wherever the change set it;
   otherwise restore this change's release version in those places. Regenerate
   derived files and change nothing else, the plan and acceptance test report
   included. Any other conflict goes to `loom-code:build`, then the complete
   closing review (§1–5).
2. Commit, then run `finalize-review <change-id> --after-sync --check` through
   the same launcher. If it refuses for anything but uncommitted files, run the
   complete closing review.
3. Start `package-tests <change-id>`; step 4 reuses its run. Meanwhile give one
   fresh-context `loom-code:acceptance-tester` that took no part in the change
   the repository, the commits the check printed, the intent, any spec and
   acceptance test report, `attestation.json`, and the section below. Until the
   suite ends, write nothing in the worktree.
4. Put the answer in a JSON file outside the repository, fill in who ran it, run
   `finalize-review <change-id> --after-sync --input <temporary-json>`, commit
   the attestation and call `loom-code:ship` in the same turn.
5. When the suite fails, the agent reports a `fatal` or `important` finding, or an
   Acceptance line fails, return the problem to `loom-code:build`, then run the
   complete closing review. When the only problem is a `not_verified` line, run
   that review directly.

## What the agent does

This section replaces your steps and report, except your rules for writing files
and running commands.

Does the change still do what its intent says, and does everything the trunk
brought in still hold, now that both are together? Passing tests do not answer
this; look for what they cannot see.

- With the trunk and reviewed commits you were given, read this change in full,
  `git diff <trunk>...<reviewed>`, and what came in,
  `git diff <reviewed>...<trunk>`. If the second is large, list every file, then
  read each that states a rule, name, default, limit, interface or order this
  change states, uses or assumes.
- For each that either side adds or changes, search the whole combined tree for
  text or code of the other side that contradicts it, repeats it, depends on it or
  still uses its old form. Documents, skills, prompts and configuration count as
  code.
- In a clean copy, re-test on the real thing every Acceptance line the incoming
  content could affect; one you cannot re-test is `not_verified`. Mark the rest
  `unaffected`, whatever their recorded status, and also a re-tested line that is
  still the recorded `partly`. Also run there each adversarial program the
  attestation records that the package suite does not already run; a failing one
  is `important`.
- A contradiction between the two sides is at least `important`, whichever side
  is right. A problem already in one side alone is a `nit`.

Write nothing in the repository. Return only this object. Also name in `summary`
any action needing the user's approval that you skipped, were refused or ran.
`acceptance` lists exactly the lines in the attestation's `acceptance_status`. The
verdict is `NEEDS_REVISION` when a finding is above `nit` or a line is `fails` or
`not_verified`.

```json
{"agent": "<id>", "vendor": "<vendor>", "model": "<model>",
 "checked_commit": "<head commit>", "verdict": "PASS",
 "summary": "<what you compared>",
 "findings": [{"severity": "fatal|important|nit", "anchor": "<where>", "text": "<what>", "fix": "<how>"}],
 "acceptance": [{"acceptance": 1, "status": "works|unaffected|fails|not_verified"}]}
```
