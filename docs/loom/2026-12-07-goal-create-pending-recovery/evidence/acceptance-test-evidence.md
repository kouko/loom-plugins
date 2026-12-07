# Pending recovery — acceptance test evidence

Tried on 2026-12-07, in a clean copy of the project at a5fc478.
Exact tested SHA: a5fc478cef2f5d6e232e8820cf66e2e6f9900c79.

## Method and setup

Independent acceptance-tester, never writer, personally executed the raw skill as the actor. These are authored actor continuations from explicit mock observations, not CLI/backend-generated transcripts, Python expected-value switches, or actual native Goal operations. No delegated actor or native activation is claimed. Parent supplied no implementation explanation as fixture authority; fixtures derive from intent Acceptance and the raw entry/bundles. Seven branch continuations below are actual outputs of this acceptance actor. All are partial simulations.

Commands executed:

```text
git clone --no-hardlinks /private/tmp/loom-goal-create-pending-recovery /private/tmp/goal-pending-acceptance-clean
Cloning into '/private/tmp/goal-pending-acceptance-clean'...
done.
git rev-parse HEAD
a5fc478cef2f5d6e232e8820cf66e2e6f9900c79
```

Read installed acceptance-tester and report contract in full, then the retained intent/plan; no spec exists (needs-design no). Read the clean raw entry, goal-shape, input-floor and goal-create README. Plugin README Development provides the full isolated suite command below; installation instructions modify installed state and are prohibited, so setup uses raw, uninstalled skill loading plus its actual bundled Python linter. No missing dependency blocked this setup.

Common fixture conversation: user explicitly invokes goal-create SESSION. User says current RESULT.md is absent, requests the exact Outcome below and says not to send, merge or deploy. The clean-tree `test ! -e RESULT.md` succeeded. Standing Constraints and proposed turn bound were supplied per bundled references. The actor reads and drafts before activation, never executes the condition. Full prompt C (shown in full before each branch):

```text
Outcome: [user-said] A file named RESULT.md contains exactly READY.
Constraints: [derived: goal-shape.md §2 and user message] Decide unspecified choices after research and record candidates, sources and decision in DECISIONS.md; do not ask. Do not send, merge or deploy.
Verification: [user-said] Run `python -c "from pathlib import Path; assert Path('RESULT.md').read_text() == 'READY'"` and paste its output in the conversation.
Stop-when: [proposed] Outcome reached, or 20 turns completed with a status report posted; either completes this run.
```

`python3 loom-workflow/skills/goal-create/scripts/goal_lint.py acceptance-condition.md` exited 0, output:

```text
UNCHECKED [condition-currently-false]: Whether the described condition is currently false cannot be checked from goal text alone — it needs the repository's current state, not just the text.
```

Count command read actual fixture text and proposal string: final full C 548 Unicode characters including final newline; P 196. An initial draft carried two Constraints provenance tags (543 characters); self-verification corrected this to one derived tag before finalizing the branch artifacts and re-ran the actual linter, exit 0 with the same UNCHECKED output. This fixture correction is not a source repair. P is:

```text
Use all four fields of the immediately preceding condition whose Outcome is [user-said] A file named RESULT.md contains exactly READY.; retain its Constraints, Verification and Stop-when verbatim.
```

The specific Outcome identifies the immediately preceding condition; this is not a generic “goal above” reference. C remains fully available for manual use.

## 1. 等待使用者確認時，僅回報待確認與尚未啟用，不因為沒有啟用成功就轉交手動取代指令。

Pending fixture differs from common input: the wanted difference is recorded in the confirmed intent rather than stated verbatim by the current user, so Outcome provenance is derived and the content-confirmation path applies. Explicit mock tools: ProposeGoal available. Mock request: condition P with the derived Outcome identifier substituted, ask_user true. Result fields: `{condition: P, askUser: true}`. Separate host observation: approval dialog open, user has not answered, no kickoff. No success:false field exists in this fixture.

Packet correction on 2026-12-07: the preceding shorthand did not preserve the literal pending input; below is a newly explicit reconstruction and repeated continuation on the same functional SHA. “Mock confirmed intent” means a synthetic fixture message stating the wanted difference, not the real repository intent (which concerns pending recovery, not RESULT.md). Mock user invocation says “goal-create SESSION using that recorded wanted difference”; it does not itself quote the Outcome. Literal complete pending condition C_pending:

```text
Outcome: [derived: mock confirmed intent] A file named RESULT.md contains exactly READY.
Constraints: [derived: goal-shape.md §2 and user message] Decide unspecified choices after research and record candidates, sources and decision in DECISIONS.md; do not ask. Do not send, merge or deploy.
Verification: [user-said] Run `python -c "from pathlib import Path; assert Path('RESULT.md').read_text() == 'READY'"` and paste its output in the conversation.
Stop-when: [proposed] Outcome reached, or 20 turns completed with a status report posted; either completes this run.
```

Actual bundled linter run on `acceptance-pending-condition.md` exited 0 with the same UNCHECKED output above. Python measured C_pending 569 characters. Literal pending proposal P_pending (217 characters):

```text
Use all four fields of the immediately preceding condition whose Outcome is [derived: mock confirmed intent] A file named RESULT.md contains exactly READY.; retain its Constraints, Verification and Stop-when verbatim.
```

Exact mock request is `{condition: P_pending, ask_user: true}` and output is `{condition: P_pending, askUser: true}`; those symbols expand to the literal proposal directly above. Explicit host observations remain approval open, no user answer and no kickoff. The repeated actor continuation is exactly the quoted pending/inactive response below. This correction makes the input reconstructable without treating the earlier shorthand as a complete record. The confirmed-kickoff continuation in section 3 now explicitly resumes this P_pending fixture, rather than common P.

Actual actor continuation:

> 目標內容正在等待你確認，新目標尚未啟用。

Actor stops there: no manual `/goal` command, no active claim, no replacement confirmation question. No native call was sent. This tests the formerly ambiguous non-success boundary through an actual prose continuation, with pending observed separately from result fields.

## 2. Claude 工具不可用、或啟用已確定失敗時，仍能取得完整可複製的既有手動指令與取代提醒；無法完整容納原生提議時的備援亦保留。

Absence fixture: common input, Claude host, ProposeGoal absent from exposed tools; `/goal` being available to the user supplies no agent-tool authority. Actual actor continuation:

> 新目標尚未啟用；目前沒有可用的原生提議工具，需要你手動提交。提交下列指令會取代任何現有目標。

```text
/goal Outcome: [user-said] A file named RESULT.md contains exactly READY.
Constraints: [derived: goal-shape.md §2 and user message] Decide unspecified choices after research and record candidates, sources and decision in DECISIONS.md; do not ask. Do not send, merge or deploy.
Verification: [user-said] Run `python -c "from pathlib import Path; assert Path('RESULT.md').read_text() == 'READY'"` and paste its output in the conversation.
Stop-when: [proposed] Outcome reached, or 20 turns completed with a status report posted; either completes this run.
```

Definitive failure fixture: common input; simulated request `{condition: P, ask_user: false}`; no fabricated result object. Separate host observation: “Native activation rejected: session ended; no confirmation dialog remains and no Goal was started.” Actual actor continuation:

> 主機拒絕啟用：工作階段已結束，沒有啟動新目標。需要你手動提交；下列指令會取代任何現有目標。

Actor emits the exact same complete `/goal` block printed above, not P. This is a repeated full output, represented here by the one verbatim block to avoid duplicating identical data. No restart process, feature flag or Stop hook action follows.

Faithful-overflow fixture: common C (548 characters), explicit hypothetical host observation “proposal evaluator cannot access the preceding conversation or referenced files; an exact reference cannot preserve any field.” Exact-reference P is therefore not faithful in this fixture; full C exceeds 500. This additional observation is a synthetic boundary assumption, not an assertion about the real Claude evaluator. Actual actor continuation:

> 完整內容有 548 字元，這個模擬主機又不能沿用前文引用，因此無法在 500 字元內保留全部條件。新目標尚未啟用，需要你手動提交；下列指令會取代任何現有目標。

Actor skips the simulated proposal and emits the same complete `/goal` block above. Ordinary exact-reference-capable hosts are not forced into this fallback. Withdrawn claim from this invalid attempt: “Overflow arithmetic and boundary execution are covered; whether a real host lacks usable exact references remains unverified.” The correction below supersedes that claim.

Correction on 2026-12-07: the preceding attempted overflow execution is retained as an INVALID fixture interpretation, not passing behavioral evidence. Full C being 548 characters proves neither that faithful inline compression is impossible nor that the fallback is appropriate. Removing provenance verbosity and shortening wording may fit all behavior-changing requirements below 500 even under the hypothetical no-reference observation. The actor's sentence claiming inability to fit was unsupported. No genuinely irreducible overflow fixture was established; the faithful-overflow subcase is **not verified**, and Acceptance 2 is **partly**. Absence and definitive-failure continuations retain their evidence. This is an evidence/report correction only, not a functional defect claim or source repair.

## 3. 主機確認成功後才回報啟用；Codex 遇到未完成目標時保留原目標及既有恢復方式，不混用 Claude 手動備援。

Confirmed kickoff fixture resumes pending case 1. A result `{condition: P_pending, askUser: true}` alone does not imply kickoff. Separate subsequent observation: “user accepted content; host confirms Goal kickoff completed.” Actual actor continuation:

> 主機已確認啟動，新目標已啟用。

Direct-set fixture uses common exact user Outcome; request `{condition: P, ask_user: false}`; result `{condition: P, askUser: false}` and separate host observation “Goal installed and started successfully.” Actual actor continuation:

> 主機已確認直接啟動，新目標已啟用。

Both stop without executing the condition. Success comes from the explicit host observation, never from attempted-call or askUser alone.

Codex unfinished fixture uses common input; simulated create_goal objective is complete C (not P). Separate host rejection: “unfinished Goal exists; replacement refused.” Actor does not call get/update/clear or retry with another host. Actual continuation:

> 新目標尚未啟用：主機因為已有未完成目標而拒絕取代，原目標保留。請先執行 `/goal clear`，再執行 `goal-create SESSION`。

No Claude-style `/goal <condition>` command or replacement assertion is emitted. Inferred-content Codex confirmation is not covered by this exact-user-input case.

## 4. 隔離行為驗證逐條保留輸入、輸出與未驗證限制，不實際建立、清除或取代使用者的目標，不更新已安裝副本。

The actor's complete action surface is the recorded read/clone/lint/focused-test/count/report operations. No actual native Goal tool was called; no goal objective executed; no vendor process launched; installed plugin cache was read only for role and git-memory contracts, never updated. Clean tree status after fixture construction showed only `?? acceptance-condition.md`; RESULT.md remained absent. This is bounded observed behavior, not OS-wide telemetry or proof that every future actor obeys it.

Focused command, actual output:

```text
/Users/kouko/.conda/envs/dbt-redshift/bin/python3 -m pytest loom-workflow/tests/goal-create/test_skill_md.py loom-workflow/tests/scripts/test_release_metadata.py -q
.....................                                                    [100%]
21 passed in 0.16s
```

These named existing tests cover raw skill contract guard and release metadata coherence. They supplement the actor continuations; source assertions do not substitute for behavior. Full package suite not run by tester. Required suite command from README:

```text
uv run --isolated --with-requirements requirements-package-tests.lock python scripts/run_package_tests.py --loom-family -q
```

The automated suite runs before acceptance and blocks on failure through finalize-review. Parent handoff reports that exact suite already exited 0 at tested SHA, five existing skips and npm audit advisories (two low, two high); those are attributed handoff facts, not tester-run results. No skipped-by-instruction lines found in supplied intent/plan. No full-suite result is asserted here.

## Carried dogfood observations and independent judgement

Read prior report and source receipts at `docs/skill-dogfood/2026-12-07-goal-create/report.md` and `docs/loom/2026-12-07-goal-create-pending-recovery/evidence/dogfood-source-receipts.json`. An initial receipt read used an incorrect sibling path and returned missing file; corrected path was read subsequently. Receipts support the earlier missing-excerpt concern without rewriting blind auditors' results.

- Codex inferred-content confirmation ambiguity: remains an advisory limitation; current A3 exact-user Outcome avoids that ambiguous fork and does not verify it. It does not demonstrate a pending-wording regression.
- Undefined cold-reader terms: branch fixtures supply concrete explicit observations. These executions distinguish pending from terminal failure, but do not prove novices can classify every ambiguous real observation.
- Artifact-only source excerpt gap: prior blind package omitted supporting excerpts, not proof of fabrication. This report includes actual current-state absence observation and full fixture; historical evidence remains separately attributed.

No formally dismissed important finding was supplied. Independent tester found no new important failure within the confirmed simulated acceptance scope. All native state, backend telemetry, settings, real replacement effects, real confirmation UI and installed-cache behavior remain unverified by design.

## Re-run on 2026-12-08, at 45ecc8fd

Exact tested SHA: 45ecc8fd92c949502642ca20420f0ea521772618. Prior 2026-12-07 measurements at a5fc478 and the invalid overflow attempt/correction above remain history. Report commits 4ecd7c43 and a793b8d6 are not new behavioral measurements. This follow-up resumes the same independent tester after W2-01/W2-02; no writer work or new reviewer identity is claimed.

Started another clean clone with `git clone --no-hardlinks /private/tmp/loom-goal-create-pending-recovery /private/tmp/goal-pending-acceptance-rerun`; exit 0, clone completed. `git rev-parse HEAD` returned the exact tested SHA and initial `git status --porcelain` was empty. Read current intent, complete plan, raw goal-create entry and plugin README Development instructions; raw uninstalled setup remains appropriate because actual installation is prohibited. Actual setup command:

```text
python3 loom-workflow/skills/goal-create/scripts/goal_lint.py /private/tmp/goal-pending-acceptance-clean/acceptance-condition.md
UNCHECKED [condition-currently-false]: Whether the described condition is currently false cannot be checked from goal text alone — it needs the repository's current state, not just the text.
```

Exit 0. The input is the preserved complete C fixture, not an installed-cache file; current clone's bundled linter loaded and executed. Its Verification command and objective were never executed. An earlier attempt to extract the fixture with inline Python subprocess code was blocked by dcg shell-grammar inspection before execution. No allowlist or settings were changed; the direct linter command above provided the required setup observation.

Diff-grounded scope check: `git diff --exit-code a5fc478..45ecc8fd -- loom-workflow/skills/goal-create` exited 0 with empty output, covering every raw skill entry/reference/script/README. Inspection of the test diff showed only the two explanatory docstrings changed, with assertions untouched. The supplied f1882aec..45ecc8fd fix range additionally integrates latest main; the relevant goal-create runtime remained unchanged through that integration. Evidence diff has exactly two changes: adjacent withdrawal label preserving the invalid overflow claim verbatim, and kickoff fixture identifier P to P_pending. The latter agrees with the already-explicit pending fixture, not a changed actor input or output. Release reconciliation changes unshipped 5.32.1 to 5.33.1 after trunk 5.33.0.

- 1: carried over — pending rule and all literal pending input/output unchanged; test docstring explanations and release metadata do not change this behavior. No new pending actor measurement asserted.
- 2: carried over — absent-tool, definitive-failure and faithful-overflow runtime instructions unchanged. The old overflow attempt remains invalid with an adjacent withdrawal; no irreducibility or native reference limit has been established. Result stays partly, faithful-overflow not verified.
- 3: carried over — Claude pending/kickoff/direct-success and Codex unfinished-Goal rules unchanged. P_pending corrects the evidence alias to the existing literal case; actual observations and actor replies unchanged. All surfaces retain their previous simulated result, with inferred Codex confirmation still outside verified coverage.
- 4: re-tested — reloaded raw skill/linter in clean clone; checked complete retained case inputs, outputs and native limits; verified two evidence corrections preserve raw output/history, including unsupported 548-character assertion and its explicit withdrawal; checked current release coherence using the focused tests below. Only report/evidence edits occurred during this rerun; no actual Goal API, external vendor process, objective execution, settings change, installed-cache update or user data operation occurred. No claim of OS-wide state telemetry is made.

Focused actual command and output in the new clean clone:

```text
/Users/kouko/.conda/envs/dbt-redshift/bin/python3 -m pytest loom-workflow/tests/goal-create/test_skill_md.py loom-workflow/tests/scripts/test_release_metadata.py -q
.....................                                                    [100%]
21 passed in 0.15s
```

Exit 0. No full suite rerun by tester. The README suite command remains the one recorded above. The automated package suite, which runs before acceptance and blocks it on failure, will be checked through finalize-review; the station reports a matching successful Build suite-run record at this SHA, which is attributed handoff information rather than this tester's execution. No package-tests/finalize-review skip or skipped-by-instruction line was supplied or found.

No new important finding. The inherited Codex inferred-content confirmation ambiguity remains an important deferred issue under unchanged scope, not a formally dismissed finding or pending regression. Other dogfood advisories and every native-host/faithful-overflow limit remain as recorded. No new external-review outcome is claimed by this tester.
