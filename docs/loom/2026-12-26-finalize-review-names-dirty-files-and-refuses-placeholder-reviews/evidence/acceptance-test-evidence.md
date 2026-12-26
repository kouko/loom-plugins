# finalize-review names dirty files and refuses incomplete reviews — acceptance test evidence

Tried on 2026-12-26, in a clean copy of the project at b21c9e0f9.

Setup: `git clone --no-hardlinks` of the change worktree into an empty folder,
`git branch main origin/main` (a616d0f29), clean status. Every Python command ran
as `uv run --isolated --with-requirements requirements-package-tests.lock python ...`,
the form the root README gives; it worked without further setup.
The complete package suite was not run here. It is
`uv run --isolated --with-requirements requirements-package-tests.lock python scripts/run_package_tests.py --loom-family -q`,
run by the orchestrator.

Trial repositories were throwaway git repos: a `main` base, a `feature` branch with
a code change, a confirmed intent, one adversarial program and an acceptance report,
so two reviewers were required. "CLI" below is the clone's
`loom-code/scripts/loom_checker.py`, started as a separate process.

Focused tests, run once and shared by rows 1-7:
`python -m pytest loom-code/tests/test_verdict_content.py loom-code/tests/test_dirty_tree_message.py -v`
returned `41 passed in 45.92s`, none skipped.

## 1. 工作目錄有未提交內容時，`finalize-review`（含 `--check`）、`package-tests` 和 `reviewer-count` 都會拒絕，訊息包含所檢查資料夾的絕對路徑和未提交的檔案；未追蹤資料夾內的檔案逐一列出，中文檔名可讀，檔案很多時只列一部分並說明總數。
- How I tried it: modified `feature.py`, added untracked `筆記/second.md` and
  `筆記/深層/第一篇.md`, then ran `finalize-review <id> --input <file>`, the same with
  `--check`, `package-tests <id>` and `reviewer-count <id>`; repeated all four after
  adding 12 files under `many/`. Also ran `reviewer-count` from a subfolder and with
  `--json`, and `sync-trunk`.
- What came back (exit 1 for both `finalize-review` forms, exit 2 for the other two):

```text
BLOCK finalize.clean-tree: 3 uncommitted files in /private/tmp/claude-501/s/337600586149/scratchpad/trial-repos/dirty: feature.py, 筆記/second.md, 筆記/深層/第一篇.md. If this is the wrong folder, run the command again in the right one; if these changes belong to this work, commit them first.
package-tests needs a clean working tree: 3 uncommitted files in <same folder>: <same list>. ...
reviewer-count needs a clean tree with completed functional content: 3 uncommitted files in <same folder>: <same list>. ...
... 15 uncommitted files in <same folder>: feature.py, many/檔案-00.txt, ... many/檔案-08.txt, and 5 more. ...
```

- From a subfolder the message names the repository root. `--json` escapes Chinese
  as `\uXXXX`, which is ordinary JSON; the text form is readable.
- `sync-trunk` keeps its own shorter wording (five paths, then `...`, no total);
  the line does not name that command.
- Evidence: captured output above;
  `test_refusal_names_folder_nested_and_chinese_files` (4 cases),
  `test_rename_control_characters_and_over_limit_total`.

## 2. 只有 reviewer 名字和 `PASS`、lens 空白、不存在或不屬於 closing review、面向評分不完整，或審查的功能內容與目前不同的審查資料，都無法產生審查證明；訊息指出是哪位 reviewer 和哪一類問題，並要求取得真正的審查結果。
- How I tried it: `finalize-review` with the incident input
  `{"reviewer":"a123","vendor":"test","verdict":"PASS"}` and the same for `b456`;
  then one complete review by `ann` beside a defective one by `bob`.
- What came back: exit 1 and no `attestation.json` every time. Each reason below was
  followed by "get this reviewer's original output or a real review of the current
  content, and never fill in the fields yourself":

| Input | Reason after `BLOCK finalize.verdicts:` |
|---|---|
| incident shape | reviewer 'a123' lacks required reviewer YAML: a closing-review lens |
| blank lens / `vibes` / `plan` | reviewer 'bob' lacks required reviewer YAML: a closing-review lens |
| one score missing / no scores | reviewer 'bob' lacks required reviewer YAML: complete, valid dimension scores for its lens |
| target from before a code commit | reviewer 'bob' has a review target that is missing or does not have the functional content now being finalized |

- The real run stops at the first problem, so the incident shape names `a123` only.
- Evidence: captured output above;
  `test_made_up_reviewers_with_only_pass_are_refused`,
  `test_incomplete_verdict_is_refused_by_reviewer_and_kind` (8 cases),
  `test_unnamed_reviewer_is_refused_by_position`,
  `test_check_refuses_a_lens_closing_review_does_not_have` (2 cases).

## 3. 未解決發現的嚴重程度或面向評分和整體結論矛盾時，無法產生審查證明。
- How I tried it: `finalize-review` with a complete review by `ann` beside each
  review by `bob` below.
- What came back: exit 1 and no attestation every time.

| bob's review | Reason |
|---|---|
| one important, dimension PASS_WITH_NOTES, overall PASS | overall verdict milder than its scores or findings |
| one important, dimension PASS, overall PASS_WITH_NOTES | dimension score milder than its findings |
| one fatal, overall PASS_WITH_NOTES | overall verdict milder than its scores or findings |
| two important in two dimensions, overall PASS_WITH_NOTES | overall verdict milder than its scores or findings |
| a NEEDS_REVISION score with no finding, overall PASS | overall verdict milder than its scores or findings |
| overall NEEDS_REVISION | every reviewer verdict must pass; not passing: reviewer 'bob' |

- Evidence: captured output;
  `test_verdict_may_be_stricter_than_its_findings_never_milder` (7 cases, four of
  them accepted: consistent, stricter score, stricter verdict, wrapped N/A reason).

## 4. 依 reviewer 正式格式交回的完整審查可以產生審查證明，包括修正後的複審、不同 lens 的多位 reviewer、以行號範圍標示位置的發現，以及外部 CLI 審查。
- How I tried it: `finalize-review` with (a) two complete `code` reviews; (b) `ann`
  on `code` and `bob` on `docs` with a nit anchored `docs/guide.md:1-3`; (c) after a
  fix commit, a second round with everything resolved and a `notes` bullet; (d) the
  same round with one important finding left at `feature.py:1-2`; (e) a repo whose
  intent selects `claude`, with one incumbent review and one outside review.
- What came back: exit 0 and `wrote docs/loom/2026-12-26-example/attestation.json`
  for all five.
- `--check` with only `reviewer`, `vendor` and `lens` also exited 0, so planning
  still needs no scores or verdicts.
- The outside review in (e) was SIMULATED: a hand-built result with the runner's
  fields and fenced YAML output. No outside CLI ran and nothing was sent.
- Evidence: captured output; `test_mixed_lenses_and_line_range_anchors` (5 cases),
  `test_resumed_round_with_only_unresolved_findings_is_accepted`,
  `test_review_survives_report_commits_but_not_code_commits`.

## 5. 審查後只補交驗收報告或其他發布紀錄、功能內容沒變時，不需要重新審查就能再次產生審查證明。
- How I tried it, once with two native reviews and once with a native plus a
  SIMULATED outside review: finalized, committed the attestation, committed a changed
  acceptance report and an evidence file, then ran `finalize-review` again with the
  same input. Tried both with the old attestation still committed and after removing
  it. As a control, changed `feature.py`, committed, and ran the same input.
- What came back: exit 0 and a new attestation with the same content digest in all
  four reruns (native `378c3a84d`, outside `48cca2855`). Both controls exited 1:
  native "reviewer 'ann' has a review target that is missing or does not have the
  functional content now being finalized"; outside "reviewer 'bob': selected outside
  execution review target is stale or outside validation ancestry".
- Evidence: captured output;
  `test_review_survives_report_commits_but_not_code_commits` (3 cases).

## 6. 已經提交的審查證明仍然有效，不需要重做。
- How I tried it:
  1. `pr-floor --body-file <trial body> --base <commit>~1 --head <commit>` with the
     new version on three merged changes: a616d0f29, 99067bb2f, a09c78739.
  2. `validate_attestation` on all 262 attestations on `origin/main`, each at the
     commit that last wrote it, with this version and with a616d0f29.
- What came back:
  1. `::notice title=verification::valid` for all three. The a616d0f29 attestation
     has no `dimension_scores` or `review_target_sha` in either verdict. A fourth
     commit, b6659d2ed, carries two intents, so `pr-floor` could not tell which
     change it was and reached no attestation check; it is not counted.
  2. Old and new results were identical for all 262. 224 are valid, 136 of them
     without scores on every verdict. The other 38 fail in both versions.
- Evidence: captured output; `test_committed_attestation_without_scores_stays_valid`;
  `attestation.py`, `digest.py` and `verification.py` are unchanged from the base.

## 7. closing-review 說明、`finalize-review --help`、contract manifest、拒絕後的處理說明與 reviewer 格式說明，對必填內容的描述一致，複審時該交回什麼也有寫明。
- How I tried it: read `finalization.md`, `reviewer-dispatch.md`,
  `external-dispatch.md`, `refusal.md`, `finalize-review --help`,
  `contract/manifest.yaml` and `agents/reviewer.md` against each other and against
  the results of rows 2-5.
- What came back, no contradiction found:

| Topic | Where it is stated | Observed |
|---|---|---|
| every reviewer needs scores, `reviewed_sha`, `review_target_sha` | finalization, help, manifest, reviewer | rows 2 and 4 |
| copy the original output, never fill in | finalization, help, refusal, refusal message | row 2 message |
| target is HEAD or an ancestor with the same functional content | reviewer-dispatch, help | row 5 |
| stricter allowed, milder refused | reviewer | row 3 |
| line range anchor | reviewer | row 4 |
| old attestations stay valid | manifest | row 6 |
| second round: all scores, current target, only unresolved findings, resolved ones in one note | reviewer, "Fix rounds" | row 4 (c), (d) |

- Not a contradiction, but noticed: two older walkthroughs in `loom-code/docs/examples/`
  show a review from the pre-1.0 workflow with fewer scores. They were not changed
  here and are not among the five descriptions.
- Evidence: `test_documented_input_example_finalizes_once_filled_with_a_review`
  (7 cases: the documented example filled with a real-format review is accepted, and
  refused when any one of six review fields is removed).
