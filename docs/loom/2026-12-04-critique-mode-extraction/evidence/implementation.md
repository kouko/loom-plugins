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
— **9 passed**. This covers baseline section equivalence, single-mode routing,
copied-package sibling links, dangling routes, relocation accounting and the
four module criteria with positive and negative fixtures, including optional
capability-owned tests. A synthetic mode name was changed from sample to
trialmode because existing skill prose already used sample; production was
unaffected. The locate check rejects one leaked paragraph, not just a whole file.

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
