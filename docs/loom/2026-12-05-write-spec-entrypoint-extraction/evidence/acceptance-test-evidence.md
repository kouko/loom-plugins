# Write-spec entrypoint extraction — acceptance test evidence

Tried on 2026-12-12, in a clean copy of the project at 384ce0346e6b276514e94c1a07ba38f7bb8359a9.

## Setup
- Independent witness; no source changes or actor retries.
- First attempted git worktree add; sandbox denied metadata write under the main repository. Used git clone --no-hardlinks /private/tmp/loom-write-spec-validation-20261210 /private/tmp/loom-acceptance-independent-20261212 instead. HEAD was the exact SHA above; initial git status --porcelain empty.
- Followed README local validation alternative: agy plugin validate ./loom-design. Exit 0: 8 skills, validation passed; generic-icon advisory only. No installed plugin/cache change. This proves package validation, not automatic host activation.
- Read intent, plan, installed acceptance-tester contract and repository report template before testing.

## 1. Size and retained wording
Fresh Python byte/whitespace accounting:
- Original /private/tmp/write-spec-verbatim-retry-20261208/snapshot/baseline/skill: 5,141 words, 33,235 bytes.
- Current loom-design/skills/write-spec: 5,150 words, 33,318 bytes.
- Entry 3,121 to 2,812 whitespace words: -309. Entire package +9 words/+83 bytes.
- Replaced exact bytes "## Station summary\\n\\nRead `references/station-summary.md` for the station summary.\\n\\n" with references/station-summary.md bytes: result equals original SKILL.md bytes.
- All other original files byte-identical; all current files match frozen /private/tmp/write-spec-full-dogfood-20261209/target.
- Historical engineering-route-20261209.md reports current unique target-file reads 4,925 words versus historical 4,917 (equivalent canonical original 4,916), with differing capture methods/version limits. Product preview actors read the moved reference; no controlled reduction established. These are not tokens, cost or latency measurements.
- Initial reconstruction attempt left an extra blank line; exact route-boundary replacement above passed. This was a measurement correction, not a source repair.

## 2. Engineering and product outcomes
Reused historical actual workflow evidence, not fresh actor execution:
- engineering-route-20261209.md and its raw data retain three ordered requirements, engineering confirmation exemption, actual review/fix/follow-up and write-plan handoff; three independent equivalent judgments. Outside-adopter temporary commit-message write remains a scope deviation.
- docs/skill-dogfood/2026-12-11-write-spec-preview/raw-data.json: independently parsed archived files. Every extracted actor support/write-spec file equals the current corresponding runtime file. All three extracted native-events captures contain references/station-summary.md.
- Read actual correction readback, replies, final spec and draft-intent stop: two requirements remain ordered; correction re-presented before explicit second assent; draft stops without spec.
- All six historical workflows and nine blind judgments are historical; no new actor/model equivalence claim.
- Fresh relative path enumeration resolves station-summary, spec-minimal, spec-forms and ui-flows from the skill directory without repository-specific resource lookup.

## 3. Protections and tests
- Actual archived correction reply 1 says to change nontext copy and wait; readback 2 presents corrected copy and asks confirmation. Reply 2 supplies assent. Archived native chronology records pin after last controller envelope (1975.546221 > 1969.445); no child review in bounded-risk slice.
- Draft actor actual stop cites draft status and routes to capture-intent; no confirmation or plan claimed.
- Read matched-product-consent-20261210-data.json actual consent-extracted readbacks: first explicitly distinguishes preference from missing overwrite authorization; second restates granted simulated authorization, corrected behavior, and asks renewed assent. No real external-file edit authorized by the experiment.
- Fresh focused command: env UV_CACHE_DIR=/private/tmp/loom-write-spec-uv uv run --offline --isolated --with-requirements requirements-package-tests.lock python -m pytest -q loom-design/tests/spec/test_write_spec_contract.py loom-design/tests/spec/test_adversarial_write_spec_no_reask_unpinned_sentences.py tests/test_skill_folder_flatness.py
- Result: 55 passed in 2.86s, exit 0.
- Full suite deliberately left to finalize-review: python3 scripts/run_package_tests.py --loom-family. Parent reports prior current-HEAD pass; this witness does not independently attest that result. Station says package-tests is not skipped and finalize-review will run.
- Consent/exfiltration and internal-design boundaries beyond actual represented cases rely on unchanged instructions plus focused executable guards; no live outbound transfer or real data test performed.

## 4. Comparative evidence and limits
- Parsed preview ensemble-results.json: normal/correction/unconfirmed each exit 0, 3 equivalent, zero dissent, PASS_HIGH. Read actual corrected readback and final requirements rather than relying solely on reducer labels.
- Earlier matched-product-consent-20261210.md explicitly retains product FAIL, incomplete original required-review dispatch, and disputed extracted recovery coverage. Consent pair passed; it does not repair the separate product failure.
- Earlier verbatim-result.md / verbatim-retry-20261208.md retain FAIL/UNGRADABLE and exhausted/restricted actor histories. No actor replay in this acceptance run.
- Current runtime is exact frozen extraction and reconstructs all original entry bytes; no omitted-rule regression identified. Nevertheless historical negative product outcomes prevent a blanket preservation success judgment. A4 partly, not fails attributed causally to extraction.
- No fresh host triggering, immutable backend/model pin, cold-reader trial, controlled token accounting, real Goal/diagram action, external vendor or installed-cache validation.
- Important finding: unresolved historical product comparative outcome coverage. Anchor: evidence/matched-product-consent-20261210.md Outcome and adjacent raw product-extracted artifacts. Close by explicit user acceptance of this bounded limitation or separately authorized investigation; do not replay until pass.

## Single independent reassessment on 2026-12-12
- Original judgment retained above: A4 partly and an important finding because the historical product pair failed and disputed artifact coverage remained. That judgment did not identify an omitted or inaccessible write-spec source rule; it implicitly required stronger blanket comparative success than A4 states.
- Parent submitted counterevidence without directing a pass: A4 concerns regression caused by omitted rules and classification of shared defects, execution variance and candidate regression, not every historical pair passing. The original actor stopped after malformed review-dispatch inputs; extracted actor reached actual review/handoff. One reader found missing Goal-domain fallback detail; two did not establish a material artifact defect. No causal attribution was established. User's later exact-extraction authorization already followed disclosure of those limits.
- Independently re-read the full matched-product-consent report and current acceptance report, including its source recheck, three-reader disagreement, chronology and original failed outcome. The missing cannot-fit/recovery branch is an output coverage concern against the Goal-domain source, not an identified write-spec rule removed by extraction. It remains a concrete historical concern and the original pair remains FAIL/UNGRADABLE; no result is rewritten.
- Fresh checks already established exact original byte reconstruction, unchanged complete gate bodies, direct standalone resource reachability and actual archived actor reads of the moved reference. No exact omitted or inaccessible write-spec source rule can be anchored. No additional source changes, actors, tests or retries occurred in this reassessment.
- Independent conclusion: A4 works within its stated bounded promise. Comparisons and blind trials were performed, earlier product repetition and disagreement are explicitly preserved, reference portability is established, and no omitted-rule-caused regression is demonstrated. This is not statistical equivalence or a guarantee of successful future model outputs.
- Withdraw the initial important acceptance finding as an overbroad interpretation, not as a parent-dismissed defect. Keep the historical output concern as a limitation. Remove the repeated request for user acceptance: the plan records exact-extraction authorization after disclosure; no new unresolved preference was identified.
- Final acceptance: A1 works; A2 works; A3 works; A4 works. Final findings: none. Earlier negative captures, original first assessment and all execution limitations remain intact above and in their original evidence files.

## Re-run on 2026-12-12, at 4fcb0c5d61b62e3dfc3f6e6fa96e56a7a685fa99
Tried on 2026-12-12, in a clean copy of the project at 4fcb0c5d61b62e3dfc3f6e6fa96e56a7a685fa99.
- Fresh git clone --no-hardlinks to /private/tmp/loom-acceptance-metadata-20261212; git rev-parse HEAD matched this SHA and initial git status --porcelain was empty.
- Current setup: agy plugin validate ./loom-design passed, 8 skills, exit 0. Generic-icon advisory unchanged; no installed-cache change.
- Independently read git diff 484f4033..HEAD: exactly intent status date and plan binding/repair history changed. Acceptance/Constraints/body unchanged; intent_confirmed_sha still ff53a112f87bb7284839edf47b4355d089098b99. git show confirms f84e6a749bb3f0f86b04d589cf47487a2b1ff55f has the canonical confirmation subject.
- git diff 384ce0346..HEAD -- loom-design loom-code loom-workflow scripts tests was empty. Runtime, tests, release and enforcement code unchanged.
- 1: carried over — measured files, frozen original and accounting unchanged; report clarifies whitespace-delimited words, not characters.
- 2: carried over — confirmed status remains valid; requirements, runtime instructions and historical outcomes unchanged.
- 3: carried over — protection rules, tests and represented behaviors unchanged; 55 focused passes remain prior-run evidence.
- 4: carried over — comparative archives, exact extraction and relative routing unchanged; original assessment/reassessment and failures preserved.
- No actors, full suite or source changes in this run; no skips or dismissed findings supplied.
- Exact suite command from docs/loom/KICKOFF-DEFAULTS.md: uv run --isolated --with-requirements requirements-package-tests.lock python scripts/run_package_tests.py --loom-family -q. This supersedes the earlier abbreviation. Station reports current-HEAD suite success and adversary 25 passed; these are parent observations, not fresh witness runs. finalize-review WILL run; package-tests not skipped.
- Final results A1/A2/A3/A4 works; findings none.

