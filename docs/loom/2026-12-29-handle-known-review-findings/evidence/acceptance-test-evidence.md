# Handle known review findings before merge — acceptance test evidence

Tried on 2026-12-29, in a clean copy of the project at 319cf14.

Full tested commit: `319cf14b3800618bbb0e764ba59c4ba64d574ca1`. The copy was made with
`git clone --no-hardlinks <worktree> <scratch>/at-clone`; `git status --short` in it was empty
after all runs. `<scratch>` below is the session's temporary directory.

Setup check:

- `claude plugin validate <scratch>/at-clone/loom-code` -> `Validation passed`; it lists 10 skills
  and 4 agents. One directory warning, `ICON_MISSING`, unrelated to this change.
- `python3 <scratch>/at-clone/loom-code/scripts/loom_checker.py finalize-review --help` runs and
  documents the `unfixed` field.
- The README's marketplace install was not run, so the user's installed plugins stayed untouched.

Tests run (all in the clone, prefix
`uv run --isolated --with-requirements requirements-package-tests.lock python -m pytest`):

- T1: `loom-code/tests/test_verdict_content.py -v -k "lone_important or milder or not_passing or resumed" --basetemp=<scratch>/at-tmp -o tmp_path_retention_policy=all`
  -> `21 passed, 35 deselected in 27.16s`
- T2: `loom-code/tests/test_reviewer_mechanical_evidence.py loom-code/tests/test_acceptance_test_report_shape.py -v -k "finding_destination or tells_the_user"`
  -> `9 passed, 20 deselected in 0.05s`

The full package suite was not run here. Its command, which `finalize-review` runs, is
`uv run --isolated --with-requirements requirements-package-tests.lock python scripts/run_package_tests.py --loom-family -q`.

Checker runs C1 to C5 used the clone's own checker, not the installed plugin, inside sample
repositories that T1 built and kept:
`python3 <scratch>/at-clone/loom-code/scripts/loom_checker.py finalize-review 2026-09-14-example --input <sample>/review-input.json`.
A first attempt at C1, C3, C4 and C5 used a wrong change id (`2026-09-08-example`) and was refused
with `finalize.acceptance: the acceptance test report is missing`. That was the tester's typing
error; the runs below use the right id.

## 1. 帶有單一 `important`、既沒修也沒寫理由的審查結果，無法完成結案；寫明理由後可以完成。
- How I tried it: T1, then C1 and C2 on one sample repository. C1 used `"unfixed": {}`. For C2 the
  only edit was `"unfixed": {"ann": "Left for later: the guide is a stub until the release."}`, a
  reason already present in that repository's committed report.
- What came back:
  - C1, exit 1: `BLOCK finalize.verdicts: reviewer 'ann' has an important finding at docs/guide.md:1 with no reason in `unfixed`; fix the finding through Build, or write the reason for not fixing it in the acceptance test report, commit it and give the same text in `unfixed` under this reviewer`
  - C2, exit 0: `wrote docs/loom/2026-09-14-example/attestation.json for 6dadf6a4c5f1127fdb8e2d460ee35461bf256ce9`;
    `git status --short` then showed the new `attestation.json`.
- Evidence: output above, and these passing T1 cases of
  `test_lone_important_finding_needs_its_reason_in_the_report`:
  `important-with-reason-in-report-finalizes`, `important-without-reason-refused`,
  `reason-absent-from-report-refused`, `reason-in-comment-refused`, `blank-reason`,
  `non-string-reason`, `not-an-object`, `unknown-reviewer`, `leftover-reason`,
  `wrapped-cjk-reason-finalizes`; also
  `test_lone_important_finding_without_a_report_is_refused_once_returned`.

## 2. 審查規則寫明：已重現的功能損壞，不論等級都必須修掉或寫明理由。
- How I tried it: T2 for the severity floor. No T2 case pins the "fix it or write the reason" text,
  so I read that part in the reference files a reviewer and the main agent are given.
- What came back:
  - `loom-code/skills/closing-review/references/lenses.md`: "A malfunction the reviewer reproduced
    (ran it and saw the wrong result) is at least `important`, which rules out `nit` whatever the
    reviewer would otherwise call it."
  - `loom-code/skills/closing-review/references/fixes.md`: "A passing verdict does not settle its
    important finding. Take one of two ways: Fix it [...] Leave it unfixed and write the reason in
    the acceptance test report."
- Evidence: quotes above; T2 cases `reproduced-malfunction-at-least-important` and `never-nit`; the
  checker enforces the `important` half, see section 1.

## 3. 審查規則寫明：變更前就存在的缺陷不造成退回，並且必須列進驗收報告；報告範本有放它們的位置。
- How I tried it: T2, which covers all three parts.
- What came back: all passed. The rule text they check:
  - `lenses.md`: "An older defect stays out of `findings`, the scores and the verdict".
  - `acceptance.md`: "the main agent must add to the report whatever it still lacks: [...] each
    older defect that a reviewer, a tester or Build's adversarial step reported in any round."
  - `acceptance-test-report.md` template: section "Problems that were there before this change".
- Evidence: T2 cases `older-defect-not-a-finding`, `older-defect-in-report`,
  `report-has-older-defects-section`. The report beside this file was written from that template.

## 4. 審查規則寫明：同一回合的問題收齊後一次修完，且不順手修 `nit`。
- How I tried it: T2 for collecting the findings and for `nit`. No T2 case pins "once", so I read
  that part in `loom-code/skills/closing-review/references/fixes.md`.
- What came back: "Fix the findings of one round together, once. Before any fix begins, the main
  agent collects every fatal or important finding that all the reviewers and independent acceptance
  testing returned [...] A `nit` stays in the review record, outside the fix round."
- Evidence: quote above; T2 cases `round-batches-all-reviewers` and `nit-not-fixed-in-round`.

## 5. 一個 `fatal`，或同一位 reviewer 的兩個 `important`，仍然會退回。
- How I tried it: T1, then C3 to C5, each with a valid reason supplied in `unfixed`.
- What came back:
  - C3, one `fatal`, exit 1: `BLOCK finalize.verdicts: every reviewer verdict must pass; not passing: reviewer 'ann'`
  - C4, two `important` in one result, exit 1: `BLOCK finalize.verdicts: every reviewer verdict must pass; not passing: reviewer 'ann'`
  - C5, one reviewer returning two results with one `important` each, exit 1: `BLOCK finalize.verdicts: reviewer 'ann' has 2 important findings, at docs/guide.md:1, docs/guide.md:2; two or more from one reviewer send the change back whatever `unfixed` says, so fix them through Build`
- Evidence: output above; T1 cases `fatal-refused-despite-reason`,
  `two-important-refused-despite-reason`, `same-reviewer-two-rows-one-reason-refused`, and
  `test_verdict_may_be_stricter_than_its_findings_never_milder` (a milder verdict than its findings
  is refused).

## Not tried by the tester
- The older problem in the report (inline comment opener or inline triple backticks hiding later
  text) was handed over by the station as already reproduced; it was not reproduced again here.
