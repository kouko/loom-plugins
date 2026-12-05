# Critique mode extraction — acceptance test evidence

Tried on 2026-12-05, in a clean copy of the project at 15b5990eaa18780985e94dc6d303b72126800925.

The 2026-12-04 observations below were made at 029b774. Their claim that the
initial negative checks and generic removal checks established real rejection
coverage was overstated. The dated re-run section supersedes those coverage
claims; the original results remain as tested history.

## Setup and scope

- Tested canonical HEAD: 029b7741e5c018968853c3099b70ed41c0dcfb25.
- Clean setup: `git clone --no-hardlinks /private/tmp/loom-critique-mode-extraction /private/tmp/critique-acceptance-clean`; `git rev-parse HEAD` returned the canonical SHA.
- Read root README Install and skill README: the latter identifies SKILL.md as the operational entry. Copied the entire skill using `cp -R .../loom-workflow/skills/critique /private/tmp/critique-acceptance-standalone`, then loaded its entry and both selected procedure files directly as model instructions. No installed marketplace host was changed; this verifies copied-skill usability, not marketplace refresh or host trigger behavior.
- No runtime or test source was modified. No full package suite was run by this tester.
- Focused command: `/Users/kouko/.conda/envs/dbt-redshift/bin/python3 -m pytest loom-workflow/tests/scripts/test_critique_compaction.py loom-workflow/tests/critique/test_mode_modules.py loom-workflow/tests/scripts/test_release_metadata.py -q` in the clean clone: **24 passed in 0.90s**.
- Full suite command reserved for finalize-review: `uv run --isolated --with-requirements requirements-package-tests.lock python scripts/run_package_tests.py --loom-family -q`. Its future execution is not counted as an observed acceptance result.

## 1. Entry, package and observed-read accounting

- Independently recomputed with Python `len(text.split())`, including frontmatter; baseline files obtained with `git ls-tree` and `git show 6498496895dade0c78ae0ea295ed2cd17ce6f05e:<path>`; candidate regular files enumerated recursively from the clean clone.
- Entry: **2297 → 448 words**. Entire skill directory: **11143 → 11207 words** (+64).
- Independently parsed all six `behavioral/*-reads.json` records (30 read entries); normalized full-file and inclusive line-range forms; re-read each recorded source path and counted its exact requested content. All recorded counts matched. Every candidate source read matched the clean tested commit; every baseline source matched the frozen baseline Git object.

| Case | Baseline observed | Candidate observed | Baseline core | Candidate core |
|---|---:|---:|---:|---:|
| proposal | 2297 | 1134 | 2297 | 1134 |
| complexity | 4352 | 3291 | 2297 | 1675 |
| combined | 3913 | 3901 | 2297 | 2361 |

- Observed totals include variable mindset opening ranges and full selected mindset reads. Core totals include entry and selected mode procedures only. Repeated reads count separately. These are whitespace words, not tokens, billing traces or quality measurements.

## 2. Conditional procedures and combined ordering

- Proposal trace loads entry plus proposal only; complexity trace loads entry plus complexity and four mindset openings plus one full mindset. Combined output first triages A/B/C, then evaluates only A through complexity. This is visible in each retained response and read record under `behavioral/`.
- Focused tests exercised routed procedure resolution, baseline preservation and copied-package sibling links; all passed.
- As an additional manual use of the standalone copy, I loaded entry/proposal, then complexity and the four mindset openings and full design-is-taking-apart mindset. Applied to the combined fixture: KEEP A (GROUNDED × ESSENTIAL), DEFER none, DROP B and C (SPECULATIVE × SPECULATIVE; no concrete re-trigger). Only A then enters complexity: mindset design-is-taking-apart, retain only persistence/reload/error reporting; Q1 use existing file tools without new services; Q2 20→28 lines (+8, +40%), files unchanged, function total unknown; Q3 none safely removable; verdict PROCEED-WITH-CAVEAT because necessary persistence/error handling costs eight lines. This is the tester's own execution, not an additional blinded comparison.

## 3. Preservation and substantive behavioral comparison

- Read all six complete retained responses and their self-contained requests. Proposal before/after both KEEP A and DROP B, show empty DEFER, and disclose 20→21 cost. Complexity both name the full selected mindset, answer Q1/Q2/Q3 in order, preserve errors and entrances, calculate 42→25 (−17, approximately −40.5%), one extra private function, same file count, and conclude PROCEED. Combined both KEEP A/DROP B,C, keep required error reporting, disclose +8 (+40%), identify no safe existing deletion, and conclude PROCEED-WITH-CAVEAT. No substantive verdict or required-output regression found in these cases.
- Baseline-preservation tests compare the frozen source with relocated procedures and shared content; the two location-dependent changes are acknowledged in implementation evidence (relative mindset links and selecting four mindset files rather than every reference file).
- Limits: one run per variant/case, inherited model profile; candidate proposal and combined actors accidentally saw other fixture requests, but no other answers. No repeated sampling, weaker-model/cross-vendor test, broad trigger assessment, or universal output-equivalence claim. Untested branches include greenfield, prose decomposition, all triage matrix cells and each alternate final verdict; their rule text is preserved by focused comparison, not independently behaviorally established.

## 4. Standalone resources, boundaries and release

- Copied skill loaded entry, two relative procedure paths, all four bundled mindset openings and a full selected mindset without accessing development records or other plugin internals. Optional canonical provenance and downstream handoffs remain descriptive; no task above required them.
- Named focused checks cover standalone sibling links and deliberate dangling routes, change/add/remove/locate positive and negative fixtures, and release metadata. Result: 24 passed.
- Setup limitation: no live marketplace installation/update was attempted; the operational skill was directly loaded from an isolated directory as documented by its README. This change affects prose and bundled routes, not a buildable executable.
- The automated package suite runs before acceptance and blocks acceptance on failure; finalize-review remains responsible for that check.

## Data and decisions

- Runtime skill evaluates supplied proposals and writes no user data. Existing skill instructions were relocated; prior research evidence was not overwritten. Acceptance artifacts are newly added files.
- Agent-decided changes: route selected procedures through two relative files; correct mindset listing to four matching files; minor release metadata synchronization; bounded three-case behavioral sample. No important-or-worse dismissed finding or user-instructed skip was supplied.

## Re-run on 2026-12-05, at 470b779

- Canonical tested HEAD: 470b779b5ce0aa31b639995fc6dd4f74de293165.
- New clean setup: `git clone --no-hardlinks /private/tmp/loom-critique-mode-extraction /private/tmp/critique-acceptance-r2`; `git rev-parse HEAD` returned the canonical SHA.
- Inspected review findings in `/private/tmp/critique-review-code.yaml`, the complete test correction diff `c5ccc420ebda3d4c9d35dd9e719f9b8f3d17099a..470b779b5ce0aa31b639995fc6dd4f74de293165`, and updated implementation evidence. Changes are confined to two test modules and implementation evidence. Also inspected the full path list since the initial tested HEAD 029b774: only those files and acceptance documents changed.
- Ran the same three focused test modules as the initial run in the new clean clone: **25 passed in 0.33s**. No full suite was run by this tester.
- 1: carried over — exact `git diff --exit-code 029b7741e5c018968853c3099b70ed41c0dcfb25 HEAD -- loom-workflow/skills/critique docs/loom/2026-12-04-critique-mode-extraction/evidence/behavioral docs/loom/2026-12-04-critique-mode-extraction/evidence/baseline-skill.md` returned 0; every counted source and recorded read is unchanged. Additional recount in the new isolated copy confirms entry 448 and package 11207.
- 2: carried over — the same empty runtime/behavioral diff proves mode selection, shared rules, procedures, mindset resources and recorded outputs unchanged. No repeat of the six model executions was needed.
- 3: re-tested — complete baseline validator passed for the delivered package and clean copied package, comparing shared entry and both full procedures; the focused test then removes a confirmed actual proposal obligation from a copy, invokes that same validator and requires rejection. Existing routing/boundary checks passed. All six previously compared outputs and their limitations remain unchanged and are carried evidence within this retested row, not new executions.
- 4: re-tested — copied the complete skill from the new clean clone to `/private/tmp/critique-acceptance-r2-standalone`; byte-compared every copied file to tested HEAD; invoked `validate_package` and `validate_baseline` on the copy: both passed. Focused checks delete a routed procedure and invoke the real package validator, requiring rejection. The shipped-mode dependency checks now exercise actual proposal and complexity retirement separately: retained route after deletion fails, stale shared policy after route removal fails, and explicitly retiring description/selection/combined-sequence policy passes without changing the surviving procedure. Change/add/locate checks use real mode files, links and leaked paragraphs. Actual shared tests are outside the skill. The prior standalone manual task result remains valid because every operational byte is unchanged; this re-run adds no fresh blinded model comparison.
- Correction: procedure independence is bounded. Public-mode addition/removal also requires shared frontmatter/selection/sequencing and shared test maintenance. Neither original nor corrected tests establish generic one-file-plus-one-route removal of a public mode. Optional per-mode tests do not exist in this package. The previous fabricated helper/optional-path fixtures did not prove that guarantee.
- No dismissed important findings, instructed skips, runtime repairs, commits or host installation changes. The automated package suite remains reserved for finalize-review and blocks acceptance on failure.

## Re-run on 2026-12-05, at 15b5990e — merge recovery

- Exact tested HEAD: `15b5990eaa18780985e94dc6d303b72126800925`.
- Fresh setup: `git clone --no-hardlinks /private/tmp/loom-critique-mode-extraction /private/tmp/critique-acceptance-r3`. Read the root README Install section and critique README again; its operational entry is SKILL.md. As before, exercised a copied standalone skill rather than changing a marketplace installation. No build or dependency installation is required for its prose instructions.
- Inspected `git diff --stat 6ec6462f..HEAD` and the release manifest/test diff. The range also includes the independently merged visualization change; it does not change critique runtime files. `git diff --exit-code 470b779b5ce0aa31b639995fc6dd4f74de293165 HEAD -- loom-workflow/skills/critique docs/loom/2026-12-04-critique-mode-extraction/evidence/behavioral docs/loom/2026-12-04-critique-mode-extraction/evidence/baseline-skill.md loom-workflow/tests/scripts/test_critique_compaction.py loom-workflow/tests/critique/test_mode_modules.py` returned 0. This checks every carry-over reason against the actual diff, including changes since the last acceptance run.
- Focused command in the clean clone: `/Users/kouko/.conda/envs/dbt-redshift/bin/python3 -m pytest loom-workflow/tests/scripts/test_critique_compaction.py loom-workflow/tests/critique/test_mode_modules.py loom-workflow/tests/scripts/test_release_metadata.py -q` → **25 passed in 0.65s**.
- 1: carried over — all counted runtime files, frozen baseline and six observed-read records are byte-unchanged. Independent recount still returns entry **448**, package **11207** whitespace words; original before/after accounting and limitations remain above.
- 2: carried over — mode selection, both procedures, combined ordering, mindset files and behavioral records are unchanged according to the zero diff above.
- 3: carried over — all shared and per-mode rules, their preservation/rejection tests and six behavioral responses are unchanged. The new focused run additionally passes those tests; no new behavioral equivalence sample is claimed.
- 4: re-tested — copied the complete clean skill to `/private/tmp/critique-acceptance-r3-standalone`, compared all **15** files byte-for-byte, and used `runpy.run_path` to invoke both `validate_package` and `validate_baseline` from the focused test module on that isolated copy: **PASS**. Read the copied entry and both selected procedures, which resolve their sibling mindset resources. The full standalone task execution recorded in section 2 remains valid because every operational byte is unchanged; no external plugin/development document is required to repeat it. All focused routing, dangling-route rejection, baseline preservation and mode lifecycle checks pass. Release metadata checks now confirm **5.31.0** across the canonical and generated manifests, READMEs, changelog and release pin. This re-tests all surfaces of the row; it does not claim a fresh blinded model comparison or marketplace/host-trigger test.
- Harness recovery: the first validator invocation used system `python3`, which lacks pytest and exited with `ModuleNotFoundError: No module named 'pytest'` after making the standalone copy. Re-ran the validators using the same existing Python environment as the successful focused command, without changing source or installing anything; both passed. This was an interpreter mismatch, not a delivered skill failure.
- No findings, dismissed important findings, user-instructed skips, runtime repairs or commits. No full package suite was run by this tester. Its command remains `uv run --isolated --with-requirements requirements-package-tests.lock python scripts/run_package_tests.py --loom-family -q`; finalize-review will run it and refuse acceptance on failure. Existing history and behavioral limitations are preserved above.
