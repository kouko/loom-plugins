# Exclusion precedence repair — isolated v3

Status: DONE_WITH_CONCERNS. Prepared only; no application, commit, judge,
full suite or claim that the classification defect is fixed behaviorally.

Observed RED: frozen 12-case Record cold-reader, original reader A rejects
candidate 8 as unfinished/unscoped work while v2 reader B records it by
extracting a repo-wide constraint. This is an exclusion-precedence defect:
repo-wide usefulness was treated as overriding an explicit exclusion.
No test fixture, ground truth or expected answer was edited.

Search scope: v2/v3 SKILL.md plus every references/*.md. Classification filter
has one authoritative owner, references/record.md; entry routes classification.
Fix there now explicitly rejects excluded categories before the repo-wide
test, says unfinished/unscoped work remains a task even if repo-wide useful,
and says usefulness never overrides exclusion. No case-specific blacklist or
new category; positive durable knowledge remains eligible.

Only references/record.md differs from v2, checked bytewise over all files.
All baseline protected README/scripts/schema/templates/evals remain unchanged.
Record timing, scarcity and all other filters are unchanged from v2.

Account integrity PASS: 12,571 -> 11,073 package words (-1,498, 11.9163%);
95,266 -> 86,084 bytes (-9,182). Entry unchanged: 1,508 -> 525 words,
10,251 -> 3,980 bytes. Baseline manifest verified during account.
Direct-route static proof GREEN; it is not classification-fix proof.

Artifacts: /private/tmp/loom-memory-v3-account.json;
/private/tmp/loom-memory-v3-fix.diff (v2 delta);
/private/tmp/loom-memory-v3.diff (full baseline delta);
/private/tmp/loom-memory-v3-obligation-map.json (all 47 original paragraphs);
/private/tmp/loom-memory-v3-invariants.json.

Five edit sweeps for the changed classification paragraph: no sentence/filter
dropped; no numbers changed; names unchanged; exclusion polarity remains
reject with clarified conjunction/precedence; no references changed. The
inserted words preserve original exclusion-first intent and do not change
timing or permit new records. Prior v2 sweep remains relevant only to the
byte-identical parts, not behavioral success of this repaired paragraph.

Pending: fresh cold-reader and affected Record operation trials. Prior task
judges do not cover all 12 classification cases and cannot establish this fix.
Preserve both original negative outputs as history. Future commit explanation
should name the exclusion-precedence defect class and full entry/reference
search scope, not claim a single fixture-specific issue.
