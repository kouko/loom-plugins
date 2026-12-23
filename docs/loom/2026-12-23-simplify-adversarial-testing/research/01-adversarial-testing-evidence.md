---
title: "Which parts of adversarial testing guidance earn their place?"
type: loom-research
status: concluded
created: 2026-12-23
updated: 2026-12-23
change: 2026-12-23-simplify-adversarial-testing
tags:
  - loom/research
---

# Which parts of adversarial testing guidance earn their place?

## Question and scope

Pending decision: whether and where to simplify adversarial testing in loom-code 3.113.0. Needed: (1) does the attack find real problems, at what cost; (2) which recording rules are used; (3) what published norms ask for.

## Method and rationale

History inspection of local session logs and committed attestations, plus original documents. No experiment: no alternative text was tried.

## Findings

- Supported: the attack finds problems. 34 of 50 full reports held a fatal or important finding. Median 2.9 minutes and about 102,000 tokens per run.
- Supported: the recording rules dominate the text. "Probe evidence" (662 words) and "Reuse first" (469) are 55% of the main guide (2,063 words by wc). The attack recipes total 435 words.
- Supported: the language runner table is unused here. In 362 attestations every recorded command was pytest, a Python file, shell, `make test` or unittest. No go, node, deno, bun, jest, vitest, mocha, cargo, nextest, rspec, minitest or phpunit.
- Supported by sources: independence helps (ISTQB CTFL 1.5.3); attack from a list of likely faults (4.4.1); a mission, a bounded session and a reviewable report (Bach); a found defect becomes an automated test (SWE at Google ch. 14); limit what is shown (Petrovic et al.: at most 7 reported mutants per file).
- Not found in the sources read: a fixed number of tests to keep per change, or a norm written for AI attack agents. Preprints exist.
- Unresolved: whether kept tests later caught a regression; how many findings reviewers would have found anyway; use by other people of the public plugin.

## Evidence

- Scripts and extracted reports: `extract.py`, `findings.py`, `usage.py`, `runs/` in the session scratch folder, not kept in the repository. 57 dispatches found, 50 with a full report, 2026-11 to 2026-12.
- Attestations: 313 under ~/GitHub, 49 in the dotfiles repository.
- [ISTQB CTFL v4.0.1](https://istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf)
- [Session-Based Test Management, Jonathan Bach](https://www.ida.liu.se/~TDDD04/labs/2019/exploratory_testing/stqe-sbtm.pdf)
- [Practical Mutation Testing at Scale](https://arxiv.org/pdf/2102.11378)
- [Software Engineering at Google, ch. 14](https://abseil.io/resources/swe-book/html/ch14.html)
- [OWASP Abuse Case Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Abuse_Case_Cheat_Sheet.html)

## Decision impact

Keep the independent attack. Simplify what happens after it: load runner rules only when a non-Python runner is used, and shorten the update and mutation rules. Removing runner support from the checker would change what other users can do and needs a separate decision.

## Limitations and open questions

Severity is the adversary's own rating. Local logs cover one person's projects. Swift and Xcode changes ran the adversary, but their recorded commands were not found in committed attestations.

## Addendum: can one test cover many situations?

- Method: one rule ("a report whose rendered Verdict is not `works` must be refused") with generated reports, run by `one_rule.py` against commit 3bdebfcca, where four faults were present. Judge: markdown-it, independent of the code under test.
- Observed: 20,000 reports in 4.4 s. Three of the four faults were found by one rule (column order, HTML table, repeated section), first in isolation at reports 626, 1509 and 26. The backslash fault was not isolated: the generator always writes every cell, and that fault needs a row with one cell missing.
- Limit: the generator was written after the faults were known. This shows one rule can cover them, not that it would have found them blind.
- Sources: [LLM-written property vs example tests](https://arxiv.org/html/2510.25297v1), 16 problems: 68.75% each, 81.25% combined, no significant difference. [Agentic property-based testing](https://arxiv.org/html/2510.09907v1): 56% of reports valid. [NIST](https://csrc.nist.gov/projects/automated-combinatorial-testing-for-software): most failures come from one or two parameters. [Hypothesis](https://hypothesis.readthedocs.io/en/latest/): 100 cases by default; `@example` keeps a specific case.
- Decision impact: prefer one rule per behaviour; keep a specific failing input as data of that rule. No source supports replacing all example tests.

## Addendum: blind trial, generated rule tests vs the current recipe

- Method: two past changes (8bcf2996d main-branch guard, c510f4354 ASCII connector check), two fresh agents each, same model and brief except the method paragraph. Success was fixed beforehand: at least as many known important faults as the current recipe, with fewer tests. Logs show no path outside the trial folders.
- Known important faults, guard (3): rules 1 full + 1 half (subshell, let-through direction only); recipe 2 full. Both missed the absolute `cd` after a failed `cd`. Diagram (4): both reached all 4 causes, but neither tried a correct diagram beside a table.
- Causes reported: rules 13 + 9; recipe 12 + 13. A replay of 26 inputs (`replay.py`) reproduced every one; not every reported cause was replayed.
- Kept tests, functions/lines/seconds: guard rules 3/235/31, recipe 14/100/3 plus an imported 110-line helper; diagram rules 3/278/7, recipe 2/67/0.04 (37 cases in tables).
- Agent time: rules 284 s and 215 s; recipe 166 s and 108 s. Tokens: 104k and 120k; 104k and 104k.
- Conclusion: criterion not met. Generated tests are not adopted as the default. A table of cases in one test function gave the smallest result.
- Limits: two cases, one run each. The "change the design first" and "delete by default" rules were not tested here.
