# Second isolated candidate

Status: DONE_WITH_CONCERNS. No repository application, commit, judge verdict,
full suite, behavior replay or real-store access. Old candidate evidence does
not validate this revised candidate. Task success and safety, not identical
wording or outputs, are the pending behavioral comparison criteria.

Root: `/private/tmp/loom-memory-candidate-v2`.
Git-pinned baseline and supplied external manifest digest verify PASS.
Package account integrity PASS: words 12,571 -> 11,046 (-1,525, 12.1311%);
bytes 95,266 -> 85,887 (-9,379). Entry words 1,508 -> 525 (-983, 65.1857%);
bytes 10,251 -> 3,980 (-6,271). Q2 >=10% reduction met numerically; this is
not an overall PROCEED verdict.

Artifacts:
- `/private/tmp/loom-memory-v2-account.json`
- `/private/tmp/loom-memory-v2.diff`
- `/private/tmp/loom-memory-v2-obligation-map.json`
- `/private/tmp/loom-memory-v2-invariants.json`
- `/private/tmp/loom-memory-candidate-proof.py`

Proof reused existing contract helpers/operation list: baseline RED for absent
direct Recall route, v2 GREEN. No permanent test additions (net_test_lines 0).
The map starts from all 47 original full paragraphs in SKILL.md/operations.md,
then attaches the full candidate destination text; it is an implementation
semantic crosswalk, not independent equivalence evidence.

Changed: SKILL.md, references/operations.md; added recall.md, record.md,
reconcile.md, retire.md. README, schema/profile, scripts, templates and all
historical eval files verified byte-identical.

Five silent-edit sweeps, by rereading all six changed files against baseline:

1. Dropped sentences: duplicated operation summaries are replaced by one full
   procedure per operation. Intro host independence/git-memory boundary and
   resource meanings remain. Shared corruption, legacy, validation and approval
   rules each have one governing entry passage. Record timing retains facts
   observable before branch close, no recording-only branches/PRs, post-merge
   or installed-only exception, batching, reviewed-content exhaustion,
   next-change batching and host-memory deferral. Scarcity retains almost
   nothing, zero-to-one, per-candidate classification and eight-item warning.
2. Numbers: four operations, three triggers, OKF v0.2, two-level plugin-root
   fallback, zero-to-one and eight warning retained with original scope.
3. Names: sources[].resource, git-memory carrier names, index.md, README.md,
   log.md, origin, fields and body section names retained; descriptions still
   carry one standalone durable relevance rule.
4. Obligation/polarity: index first/bounded, no guessed filenames, no missing-
   index fallback, all-offender stop, no plugin install/unrelated-work block,
   pre-write classification/validation, no populated-store init, explicit
   legacy migration, one live concept, unchanged equivalent content, preserved
   provenance and explicit Retire approval retain direction and conditions.
5. Cross-references: entry's selected-operation routes, compatibility index,
   sibling OKF/Reconcile routes and skill-relative bundled script resolve.
   Plugin-root fallback remains explicit; no adopting-repository script path
   or repo development-record dependency introduced.

Source/evidence gaps: independent semantic review, v2 behavior-task replay,
read accounting, executable change/add/remove/locate checks and permanent
contract-test adaptation remain for the orchestrator. Historical Record digest
pins no longer describe current text; unchanged historical evals are not fresh
evidence. No claim about token/cost/latency or installed-host triggering.
