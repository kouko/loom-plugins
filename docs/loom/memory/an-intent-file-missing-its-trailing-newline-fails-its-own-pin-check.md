---
name: an-intent-file-missing-its-trailing-newline-fails-its-own-pin-check
description: An intent file that does not end with a trailing newline defeats its own confirmation pin — the checker's Python content identity hashes the stripped bytes as-is while the documented grep recompute terminates the final line, so a pin recorded via the grep command on a newline-less file is rejected by finalize-review as an invalid intent pin; append the newline rather than recomputing the pin
type: gotcha
sources:
  - resource: change 2026-12-05-boxed-dag-followups (2026-12-05) — finalize-review BLOCK intake.intent-version "confirmation commit 9a169e1 has an invalid intent pin; re-confirm the intent"; the intent file ended "- none" without a newline and the recorded pin 3567bf1a… matched the grep recompute but not the checker's Python identity (loom-code/scripts/loom_checker/rule_checks/intent_version.py, _content_identity vs recompute_command); after appending the newline both computations yield the unchanged pin 3567bf1a3c2e60c06776b578f671a9cc8cf74b38
---

The `intent_confirmed_sha` pin has two computations that must agree. The
checker's content identity strips the `status:` and
`intent_confirmed_sha:` lines and hashes the remaining bytes exactly
(`_content_identity` in loom-code's `rule_checks/intent_version.py`);
the checker's own documented recompute command pipes the same file
through `grep -v`, and grep terminates the file's last line with a
newline even when the file lacks one. For an intent file that does not
end with a newline the two consume different bytes, so a pin recorded
via the grep command — the byte evidence for change
2026-12-05-boxed-dag-followups: the recorded value matches the grep
recompute and not the Python identity — is rejected by the checker's
Python identity, and finalize-review blocks with `intake.intent-version:
confirmation commit <sha> has an invalid intent pin`.

Appending the missing trailing newline makes both computations agree on
the already-recorded pin value; no confirmed word changes and the pin
itself is untouched (verified 2026-12-05: both computations yield
3567bf1a… for the repaired file).

**Why:** The divergence is invisible until finalize-review runs — the
pin matches the documented grep recompute exactly, so the intent reads
as correctly pinned while the checker's internal computation disagrees.
Reaching the diagnosis cost a blocked finalize, a comparison of two
hashing conventions, and a second confirmation commit; a one-byte EOF
defect should never travel that far.

**How to apply:** End every intent file with a trailing newline. When
finalize-review reports an invalid intent pin, compare the two
computations first (`grep -v -e '^status:' -e '^intent_confirmed_sha:'
<file> | git hash-object --stdin` vs the Python identity): if they
differ by the final newline, append the newline — do not recompute or
replace the pin value. A 2026-12-05 repo sweep found five older intent
files still lacking the newline (2026-09-17-fix-artifact-types-pointer,
2026-09-19-add-table-guidance-to-ship-skill,
2026-09-19-publication-hook-false-positives, 2026-09-21-versioning-rule,
2026-10-19-loom-memory-auto-create-and-station-wiring); all are merged
and not re-finalized, and a future change touching any of them should
add the newline then.