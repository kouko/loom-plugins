# W1-02 final application

Applied the sealed v3 candidate after the direct-route test failed against the
old entry. Candidate files remain unchanged for provenance. Two bounded prose
adaptations preserve obligations: Reconcile's affirmative trigger and its ban
on separate discovery are separate sentences; entry fallback says “on any
other host” instead of “elsewhere” to satisfy the existing portability guard.
The latter guard first failed, then passed after that wording correction.
Record remains byte-identical to the actual cold-reader C input packet.

Final whole-package accounting includes every previously tracked bundled file
and all four new procedures, including unchanged scripts, templates, schemas,
README, case JSON and historical eval text: 12,571 → 11,291 words, reduction
1,280 (10.1822%); 95,266 → 87,437 bytes. Entry and selected-procedure reading
remain distinct from package accounting; no token, price or latency claim.

Focused verification: 128 memory tests (including migration) and 27 root
flatness tests passed together; charter shell check passed both assertions;
contract-citation guard and git diff whitespace check passed. Full package
suite and release/version changes are deferred to the owning later tasks.
Existing init integration needed route-aware adaptation in test_loom_memory.py;
both absent and empty-directory CLI cases and their data-preservation checks
remain. Net test lines: +83. No permanent harness was added.

Module checks mutate actual procedures and resources: isolated Record edits
leave siblings unchanged; moving its paragraph into entry fails; deleting
Reconcile fails, even after removing its route; restoring its file and route
passes; dangling Record-to-Reconcile and compatibility-to-Recall links fail.
These checks expose fixed-four/shared-policy dependencies, not generic public
operation add/remove independence. Shared tests remain outside the skill.

The exclusion-override defect is bounded: searching the entry and all changed
references finds the exclusion-priority filter only in Record. Cold reader C
rejects candidate 8 but records none, missing ground truth 1, 4, 12; baseline A
records only 12 and misses 1, 4. Each text has one sample. Timing, exception
and scarcity checks pass; classifier improvement and twelve correct outcomes
are not established. The eval preserves all older runs and failures.

Prose self-review checked dropped sentences, numbers, names, obligation words
and cross-references against the original full paragraphs and all changed
paragraphs. The 47-paragraph baseline map remains the original evidence;
the two sentence/fallback wording adaptations above are additional to v3.
No validator, migration, schema, template, trigger description, version,
installed cache, real memory store, sibling plugin or parent plan was changed.
This is implementation evidence, not a formal readiness verdict.
