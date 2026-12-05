# W1-01 implementation evidence

## Baseline captured before editing

Baseline Git SHA: `6498496895dade0c78ae0ea295ed2cd17ce6f05e`.
The complete source oracle is `baseline-skill.md`; the BEFORE section inventory
and allowed transformations are in `before-inventory.md`. The oracle was saved
before any production edit. All shared text and frontmatter are unchanged.
Both full mode sections are compared to this baseline, allowing only the
location-dependent mindset links and the four-mindset selector correction.
The four original mindset files have no Git diff.

## Focused verification

RED (before production edits):
`python3 -c 'import runpy; m=runpy.run_path("loom-workflow/tests/scripts/test_critique_compaction.py"); m["test_mode_routing_is_declared_before_either_lens"]()'`
failed at the missing proposal/complexity route assertion.

Initial `python3 -m pytest` could not run: that Python has no pytest.
The lock-based uv command first failed writing the default cache; using a
temporary cache then failed fetching pytest because DNS was unavailable.
No environment packages were installed. An existing environment supplied pytest.

GREEN:
`PYTHONDONTWRITEBYTECODE=1 /Users/kouko/.conda/envs/dbt-redshift/bin/python3 -m pytest -q -p no:cacheprovider loom-workflow/tests/scripts/test_critique_compaction.py loom-workflow/tests/critique/`
— **9 passed initially**. Closing review subsequently found that the rule-loss
and dangling-route negatives only asserted local mutations, and the module
criteria used a fabricated third mode and fictional in-skill tests. That result
established positive baseline/routing/link checks and relocation accounting;
it did not establish the claimed negative or generic module independence.

Refactor: retained existing compaction test module, removed inline-heading
assumption and used route resolution; strengthened locate from heading-level
placement to complete mode-paragraph placement. No production parser was added.

`git diff --check` passed. Behavioral live replay is **pending independent
evidence from the orchestrator**; these source checks do not establish equal
model outputs. Full package suite and release metadata are outside this task.

## Word accounting

Method: Python `len(text.split())`, counting whitespace-delimited words,
including frontmatter. Full package = every regular file under the skill,
including LICENSE, NOTICE, READMEs, evals and test-prompts; tests and change
evidence outside the skill are excluded. Baseline files were read with
`git show <baseline>:<path>`, candidate files from the working tree.

| Population | Baseline | Candidate | Difference |
|---|---:|---:|---:|
| SKILL.md | 2297 | 448 | -1849 |
| Entire skill package | 11143 | 11207 | +64 |

Candidate procedure files: proposal 686 words; complexity 1227 words.
Unchanged mindset files: data-over-abstractions 943, design-is-taking-apart 1144,
expensive-to-add-later 1203, simplicity-vs-easy 1225 words.

Representative deterministic load accounting (not a live model read trace):

- Proposal: SKILL.md + references/proposal.md = 1134 words, versus baseline
  entry 2297. No complexity procedure is needed.
- Complexity: SKILL.md + references/complexity.md = 1675 words before mindset
  selection; the four mindset openings and at least one full selected file
  remain mandatory, with identical mindset content in both versions.
- Combined: SKILL.md + both procedure files = 2361 words before mindset
  selection, 64 more than the baseline entry. Proposal runs first; complexity
  runs separately for each survivor. Repeated reads are additional consumption.

The smaller entry is relocation with conditional loading, **not whole-package
reduction**, token savings, cost savings or proven output-quality improvement.
Independent read traces must report actual selected mindset files and openings.

## Round 1 correction: validate mutated packages

Defect class: tests asserted fabricated/local mutations instead of rerunning
the actual package validators. Searched all three changed Python test modules,
intent Acceptance 1–4, and the new implementation/acceptance evidence. Instances
were in compaction negatives, fabricated module-delta helpers and associated
coverage claims; release tests only changed a version pin. Tester-owned
acceptance evidence/report and adversary-owned concern/probe were left untouched
for independent revalidation.

The compaction validator now runs on the current source and a standalone copy.
After a confirmed single obligation deletion it reruns the baseline validator
and requires rejection. After a confirmed routed-file deletion it reruns the
package validator and requires rejection. Unmutated originals/copies pass first.

The module checks now operate on copies of the shipped proposal/complexity
files and their real links. They run the same dependency/placement validator on
the real package before each experiment. Change/add checks retain the actual
sibling bytes; negatives leak a real rule or leave a routed file absent.
Removal checks cover each shipped mode, reject a deleted file with retained
route, reject a removed route with stale shared mode policy, and accept a fully
cleaned retirement copy without changing the surviving procedure. Locate
rejects an actual rule copied into the shared entry. Every mutation is confirmed
by an exact matched anchor, missing file or changed copied bytes before checking.

This is bounded procedure independence, not generic public-mode independence:
adding/removing a public mode also changes shared frontmatter/selection/combined
sequencing. A generic English use of “proposal” in complexity prose is not an
operative mode identifier or file dependency. Real tests live under
`loom-workflow/tests/critique/` and `loom-workflow/tests/scripts/`; they are shared,
not capability-owned tests to delete with a mode. Fictional optional test paths
and the trialmode helper fixtures were removed.

During the correction the expanded tests exposed missing-file validation order
and overbroad generic-word matching (3 failed, 7 passed); file-presence validation
now precedes sibling reads and policy matching recognizes mode identifiers.
Focused command, using the existing environment:
`PYTHONDONTWRITEBYTECODE=1 /Users/kouko/.conda/envs/dbt-redshift/bin/python3 -m pytest -q -p no:cacheprovider loom-workflow/tests/scripts/test_critique_compaction.py loom-workflow/tests/critique/ loom-workflow/tests/scripts/test_release_metadata.py`
— **25 passed**. Runtime source, frontmatter, frozen candidate and release
metadata are unchanged by this correction. Full package suite remains delegated.

## Merge recovery — 2026-12-05

PR #199 landed first at d86c989f2 and consumed workflow 5.30.0. Land refused the dirty PR before merging. Preserve both changelog entries and update this change to 5.31.0; critique runtime and behavioral fixtures remain byte-identical. Existing release tests observed RED (10 failures), then rerun after synchronized metadata. This is the third and terminal functional review digest; earlier review rounds are retained. Requirements and prior human acceptance remain unchanged.
