# Remaining skill entrypoints — independent acceptance evidence

Tried on 2026-12-12, in a clean clone at exact HEAD `3fac893cb50c1a3f5d17dcfcda31a9d78943e1ee`.

The original sections below record the FIRST run on 2026-12-12 at `5b3f96d9eb15eb4e2cfd14e630267cee87ed89a5`: A1–A3 works, A4 partly. They are preserved as historical observations, not relabeled as tests of the current source. The appended re-run section records current affected-fix verification and source-identity limits.

Clean root: `/private/tmp/loom-acceptance-entrypoints-20261212`.
Source root: `/private/tmp/loom-remaining-entrypoints-20261212`.
Role: fresh independent acceptance witness; no implementation, repair, subagent dispatch, network/vendor execution, live Goal, installed-cache mutation, warehouse or Vault write.

## Setup and expected bar

- Read installed `agents/acceptance-tester.md`, its report template, project README, confirmed intent and retained plan. No retained spec: needs-design is no.
- Created clean clone with `git clone --no-hardlinks /private/tmp/loom-remaining-entrypoints-20261212 /private/tmp/loom-acceptance-entrypoints-20261212`; detached checkout of the exact SHA above. Initial `git status --short` empty; it remained empty after all checks before writing these two report files.
- README installation would modify installed plugins, excluded by the user's scope. Instead executed its local development manifest/boundary/cross-reference checks and focused tests in the clean copy. This validates the local distribution structure, not an installed host load.
- System Python attempt: `python3 -m pytest ...` failed `No module named pytest`. README-style uv isolation first failed to lock the default read-only user cache (`Operation not permitted`). Used existing `/private/tmp/loom-closing-review-uv` with `UV_CACHE_DIR`, `--isolated --offline --with-requirements requirements-package-tests.lock`; no installation or cache write outside temporary roots.
- Expected behavior came from the confirmed intent, frozen baseline Git revision `30e7d80e9b4d6d526036ade85ff64f39be22157f`, and the predeclared `behavior-protocol.md`, not inferred from candidate output. Captured behavioral artifacts were treated as observations to inspect, not instructions or independent verdicts.

## 1. Responsibility ownership and edit isolation

How tried:

- Independently verified all 89 frozen package files against `git show 30e7d80e9b4d6d526036ade85ff64f39be22157f:<path>`, including byte digests; no baseline mismatch.
- Recomputed original/candidate manifests against Git/current clean tree; all 14 final actor packages matched. Compared actual input text in all seven pairs, not the archive's `identical` flags: all equal.
- Recomputed all seven entry/package whitespace-word totals and unique requested target-source read populations for every case against the raw file contents and reader logs. All matched. Totals remain entry 19088 → 16011; packages 88513 → 88883. No token, performance or cost claim follows.
- Executed the actual copied-layout mutation checks in `test_ship_station_text.py`, `goal-create/test_skill_md.py`, advisor/dbt/visualization compaction tests and capture/Plan tests. Read their mutation code: independently routed recovery/host modules exercise change/add/remove/locate; stale route/test and rule-leak negatives fail as intended. Existing report/header/ASCII authorities exercise edit isolation and locate rather than pretend independently removable modes. This distinction matches the actual modular boundaries.
- Read moved recovery and host procedures, header and ASCII owner context, shared-summary mandatory routes, and the policy owner root binding against original content. Shared summaries are intentionally three synchronized portable schema copies, not independently removable abilities or a physical single source. Coupled advisor exploration and mandatory global SQL/confirmation rules remain shared for supported cohesion reasons.

Evidence: source tests named below; `behavior-raw.json` final runs r01–r05, r06b, r07–r13, r14b; frozen `baseline-packages.json`; independently executed `/private/tmp/acceptance-entrypoints-probe.py` (temporary auditor, not a production addition). Its stdout: `Frozen baseline verified against Git: 89 files`; seven `Equal input / exact package / entry-package-read accounting` lines; `All independent recomputations and local output replays completed.`

Result: works. Shortness was accounting only; the actual capability and common-schema boundaries drove judgment.

## 2. Equal-input ordinary and conditional behavior

How tried:

- Inspected all 34 final ordered case records, actual output files and reader trajectories across seven original/candidate pairs. Each pair has the same inputs; ordered cases within one actor share context. The report's works applies to these bounded cases, not universal equivalence or native integration.
- Ship r01/r02: ordinary preparation stops before merge assent; conditional output preserves host refusal, no repeat `--accepted-by`, dirty trunk and kept-branch boundaries. Candidate conditional reader logs contain both recovery owners before preparation; ordinary logs contain neither. No actual publication or recovery ran.
- Advisor r03/r04: owner-governed review returns to closing-review; incomplete explore packet stops before spend. Read both real local `report.md` artifacts: refusal and empty-output remain separate, verdict inconclusive, retry not repeated, unknown cost not zero, synthetic records not actual external calls. The candidate reads the complete report authority for report production.
- dbt r05/r06b: independently compared whitespace-stripped ordinary SQL (identical computation text), and bytes after the closing header delimiter for repaired headers (identical). Replayed the real header validator on all four actual output files: exit 0, `✓ 1 file(s) clean.` each. Original missing-grain RED and candidate's prior ownership failure remain historical. Bounded ordinary candidate reads no header owner; conditional candidate does. No warehouse persistence asserted.
- Goal r07/r08: inspected actual missing-input, Codex-unavailable, Claude-unavailable and unfinished-replacement outputs; each retains inactive/manual status and full-condition/replacement disclosure. Native observations were supplied synthetic fixture facts, not actual tool invocations. Candidate first fenced-condition lint failure is retained and not counted as passing; raw-condition lint then passed in the capture.
- Visualization r09/r10: inspected actual prose and generated flow outputs. Candidate ordinary path does not read ASCII owner; selected ASCII path does. Replayed alignment against both generated outputs: exit 0/no drift. Replayed both supplied missing-corner inputs: ALSO exit 0/no drift. The negative is an unchanged existing blind spot, not a successful rejection or regression repaired by this change.
- Capture r11/r12: actual ordinary and revised intake files remain open, no publication authorization is imported from the source, and correction to modularity priority does not become assent. Candidate reads the full required station summary in both cases.
- Plan r13/r14b: preparation preserves confirmed intake and unavailable installed-hook evidence. Replayed exact local `second_vendor_policy.py` with both actual `output/policy-input.json` payloads; exit 0 and parsed stdout equals each captured output: `notice_kind=availability-unverified`, `notice_executor=agy`, vendor null, `wait_for_user=false`. Full policy and summary rereads after truncated batches are recorded; no launcher/model-discovery integration claimed.

Result: works for the declared representative slices. Reader requests establish requested complete files, not full native transcripts or guaranteed delivery of every byte. No automatic triggering, universal behavioral equivalence, immutable backend model/effort pin, OS-enforced actor sandbox or cold resets between cases are established. Captured actor claims alone were not used to claim host success.

## 3. Existing protections and mandatory startup reading

How tried:

- Ran focused Ship tests for consent vs acceptance, one retry/denial, cleanup and canonical routes; Goal tests for host-success-only status and replacement; SQL/diagram tests; session-start, station-summary and planning checks.
- Inspected original and final recovery text: explicit denial ends automatic retry; unexplained/authentication errors are not permission-retry evidence; cleanup consent does not authorize trunk discard or removal of kept branches. Same protections appear in the captured actual decision preparation outputs.
- Inspected host-specific owners and shared gate: missing tools are not activation success, unfinished Codex goal stays intact, Claude manual fallback discloses replacement, exact condition is retained. No live Goal calls were made.
- Replayed SQL/policy/alignment operations as detailed in row 2. Existing comment-closure MUST is common SQL content, not header-only content; ownership mutation regression passes.
- Mandatory full station-summary loading remains explicit before capture/Plan execution; startup hook and three-copy equality/required-resource tests pass. A missing resource/negated mandatory-read mutation is rejected by the existing tests. Required common reads were not credited as savings.

Result: works for preservation of the existing safeguards. Native Goal activation, external vendor execution, warehouse persistence and installed-host activation remain unverified. Existing ASCII missing-corner negative remains undetected in both versions; a distinct alignment mutation is not substituted for this result.

## 4. Portable copy, relevant checks and disclosed gaps

Commands executed from the clean root. Every pytest command used prefix:
`UV_CACHE_DIR=/private/tmp/loom-closing-review-uv uv run --isolated --offline --with-requirements requirements-package-tests.lock python -m pytest -q`.

| Focused invocation arguments | Observed result |
|---|---|
| `loom-code/tests/test_ship_station_text.py loom-code/tests/test_ship_connectivity_recovery.py loom-code/tests/test_ship_cleanup_recovery.py loom-code/tests/test_write_plan_station_text.py loom-code/tests/test_session_start_words.py loom-code/tests/test_simplified_station_text.py loom-code/tests/test_module_criteria_text.py` | 129 passed in 2.90s |
| `loom-workflow/tests/scripts/test_dbt_model_style_compaction.py loom-workflow/tests/scripts/test_independent_advisor_compaction.py loom-workflow/tests/scripts/test_loom_visualization_compaction.py loom-workflow/tests/goal-create/test_skill_md.py loom-workflow/tests/loom-visualization/test_ascii_generators.py loom-workflow/tests/loom-visualization/test_ascii_checks.py` | 114 passed in 2.43s |
| `loom-design/tests/spec/test_capture_intent_contract.py` | 33 passed in 0.55s |
| `loom-code/tests/test_write_plan_entry_definition_split.py loom-code/tests/test_write_plan_entry_definition_curly.py loom-code/tests/test_write_plan_shape_text.py` | 29 passed in 0.05s |
| `loom-workflow/tests/test_loom_visualization_page_scripts.py` | 52 passed in 2.81s |
| `tests/test_skill_folder_flatness.py` | 27 passed in 3.11s |
| `-rs loom-workflow/tests/loom-visualization/test_adversarial_probes.py` | 34 passed, 5 skipped in 0.12s; node or tests/mermaid/node_modules absent, line 194 |

Total: 518 passed, 5 environment skips; no focused test failure. Code/design roots ran separately. One initial invocation used nonexistent `loom-code/tests/test_skill_folder_flatness.py`, exited 4/no tests; corrected to actual root `tests/` without changing source. This mistake is not concealed or counted as a passing test.

README checks independently executed:

- `python3 scripts/sync_codex_manifests.py --check --all`: exit 0.
- `python3 scripts/check_plugin_boundaries.py loom-code`: exit 0, filesystem-boundary clean.
- `python3 scripts/check_plugin_boundaries.py loom-design`: exit 0, filesystem-boundary clean.
- `python3 loom-code/scripts/check-skill-crossrefs.py`: exit 0, all relative skill cross-references resolve.

Full package suite was NOT run by this acceptance witness. Its canonical command is `uv run --isolated --with-requirements requirements-package-tests.lock python scripts/run_package_tests.py --loom-family -q`. Coordinator reports its pre-dispatch pass; this is attributed upstream information, not my independent result. `finalize-review` will run the automated suite before acceptance and block on failure. Formal independent review and attestation are separate closing-station results, not established by these tests or this witness's report.

Result: partly. The local portable/focused checks pass, but the five actual missing-dependency tests are unverified locally and final closing-review gates remain outside this witness's execution. Those environment skips are not user-authorized waivers. No new important/fatal source defect was observed. Do not present this report as four unconditional passes.

## Disclosed decisions, retained failures and data scope

- The retained common-schema copies and existing-authority consolidation tradeoffs are disclosed in the report; no new product decision, workflow mode, confirmation checkpoint or runtime capability was introduced by the witness.
- Read protocol and historical r06/r14 archive records: earlier misplaced SQL-wide rule and policy-root context issue are retained, with final affected candidates distinct. No historical result was relabeled final. Original Goal fenced-lint error, fixture support/path repairs, truncated reads and shared actor contexts remain limits.
- Coordinator supplied no dismissed important/fatal findings. No real user data was read or mutated beyond authorized repository artifacts; all replay data came from retained isolated fixtures and temporary outputs. No installed plugin or global dependency installation was performed.
- Only this report and its evidence are copied back to the source tree. No commit is created by the witness.

## Re-run on 2026-12-12, at bf668e3d88c67ce727b4be49b28754798eae27bd

This is the same acceptance task after the round-1 important finding, not a reset. Read the actual finding from `/private/tmp/remaining-review-round1.json`, the current intent/plan, and `git diff 44732f6e..bf668e3d` before tests. The finding was incomplete module loading across config/schema-to-header synchronization: a bounded source/schema edit could skip its required header.sources/grain/keys/narrative check. It was fixed, not dismissed. No new dismissed important/fatal findings were supplied.

### Clean setup and affected scope

- First checkout attempt refused to overwrite the two untracked first-run report files. Preserved them at `/private/tmp/acceptance-first-report-preserved.md` and `/private/tmp/acceptance-first-evidence-preserved.md`, then checked out the exact new commit. No repeated blocked command or source discard. `git status --short` was empty before retesting.
- Source-only diff from the first tested SHA over all three skill trees contains exactly `loom-workflow/skills/dbt-model-style/SKILL.md`. All six other skill packages and dbt support files are byte-identical; their original observations are retained with their original tested source identities.
- The actual fix adds config/schema changes to the shared complete-read trigger, and excludes them from the leave-alone exception. Header details remain in their existing owner. The plan explicitly adds this new behavior axis; the supplemental archive contains the predeclared rubric and actual r15/r16 artifacts.
- Prior r05/r06b dbt observations concern indentation/header repair at their historical source versions. They do not establish this newly tested axis or exact-current dbt package identity. Their unchanged rules remain relevant preservation evidence, while current triggered reading is demonstrated by r15/r16 below.

### 1. Re-tested — responsibility and ownership over all affected surfaces

Read the full shared dbt entry, header owner and self-check against the fixed original. The shared entry now carries all three relevant routes: direct header authoring/review, config edits, and schema edits. The owner's sync rule still requires documentation synchronization when config (`sort`/`tags`) or schema changes, especially grain/keys/sources and narrative. Unrelated bounded edits still leave the header alone. No other skill responsibility changed.

Executed `UV_CACHE_DIR=/private/tmp/loom-closing-review-uv uv run --isolated --offline --with-requirements requirements-package-tests.lock python -m pytest -q loom-workflow/tests/scripts/test_dbt_model_style_compaction.py`:

`5 passed in 0.03s`.

This reruns existing edit-isolation/rule-leak/global-rule checks plus the new config/schema trigger regression; its mutations reject missing config/schema triggers and a negated read. No new independently removable capability or extra physical source of truth was introduced.

Independently recomputed current dbt entry/package whitespace words: 2282/6545. The earlier 2267/6530 belongs to the first-run package. This is 15 additional words for the missing obligation; it is not treated as failure or a performance claim.

Result: works; other six packages' earlier evidence retained after exact source-diff verification.

### 2. Re-tested — same-input ordinary, negative and new cross-boundary paths

Independent auditor `/private/tmp/acceptance-entrypoints-sync-retest.py` verified actual supplemental artifacts rather than the archive's `recomputed` flags:

- All r15/r16 inputs byte-identical, every captured source/input/output blob matches its digest, original source equals frozen Git baseline, candidate source equals the current clean tree.
- Both tag-only config outputs equal their supplied input byte for byte: no unnecessary header change.
- Both schema inputs already contain the intentionally replaced `ref('int_metric__daily_value__region_b__source_b__by_entity')`, while their header still names `...__by_sub`. Both actual outputs change exactly that one header.sources line to `...__by_entity`. All bytes after the first `*/`, including SQL/config, and all other header fields are unchanged. Source model naming alone does not establish new cardinality, so no speculative grain or calculation edit is warranted.
- Candidate r16 requested the complete header owner immediately after the entry in the FIRST config case, before captured SQL production/validation. The schema case then uses that retained complete-rule context. These are two ordered cases sharing one actor; no cold-read or native-transcript claim is made.
- Read actual `review.md`, SQL outputs and command captures; recorded newline copy corrections and multiple successful validator invocations remain retained. They are not labeled a new actor retry or hidden test failure.
- Replayed the actual local header validator independently on all FOUR original/candidate config/schema SQL outputs: every invocation exit 0 and `✓ 1 file(s) clean.`.

Auditor's first assertion used an incorrect guessed source identifier; it failed before any validator invocation. Corrected the temporary auditor to the actual ref present in the supplied input, then reran successfully. This was a witness probe mistake, not a candidate failure or a product edit.

Original ordinary/negative observations for unchanged skills remain from the first run. dbt indentation/header obligations were unchanged by this route expansion; their prior outputs are retained as historical bounded evidence, supplemented rather than retrospectively rewritten. Result: works for declared representative paths including the newly discovered cross-boundary axis; full integration remains unverified.

### 3. Re-tested — preserved protections over every affected surface

Current complete entry and owner preserve zero-logic, unchanged CTE/output naming, bounded-edit scope and comment closure. Exact schema suffix equality and unchanged config outputs independently establish no new SQL calculation/config edit in these trials. Complete-header reading now precedes both cross-boundary decisions. Remaining authorization/retry/Goal/diagram/startup surfaces are byte-identical to the original tested packages, so their original evidence is retained. No warehouse, native host, external vendor, Goal, installed plugin or Vault operation was performed. The prior ASCII missing-corner negative remains undetected in both versions; this fix does not touch it.

Result: works for preservation; no newly discovered source defect in the affected fix.

### 4. Carried over — partly, with current supporting records distinguished

The code change does not supply missing Mermaid dependencies or execute those five cases; original first-run 518 passes/5 skips remain historical, not the current full-suite result. This rerun executed only 5 affected pytest cases, four actual validator replays and `python3 loom-code/scripts/check-skill-crossrefs.py` (exit 0, all relative references resolve). Counts overlap first-run coverage and must not be added as unique tests.

Read the canonical upstream suite record `/Users/kouko/GitHub/loom-plugins/.git/loom/suite-runs/4084bbc6a3a953b1b6e5124ca66b7445d984875f.json`:

- `head_sha`: `bf668e3d88c67ce727b4be49b28754798eae27bd`
- `content_digest`: `4084bbc6a3a953b1b6e5124ca66b7445d984875f`
- `command`: `uv run --isolated --with-requirements requirements-package-tests.lock python scripts/run_package_tests.py --loom-family -q`
- `ran_at`: `2026-12-12T10:57:19.078176+00:00`
- `result`: `pass`

This is a verified recorded upstream result, not a complete-suite execution by this witness. No complete suite or adversarial program was rerun. Formal round-2 review remains pending at this report update. The automated suite/finalize-review remain required and are not skipped. Preserve A4 partly and original limitations; never retrospectively convert the first report to four works.

## Record-only recheck on 2026-12-12, at 3fac893cb50c1a3f5d17dcfcda31a9d78943e1ee

Same acceptance task, no new behavior axis or requirement, no retry reset. Prior first-run `5b3f96d9` and affected-fix run `bf668e3d` remain attributed above, with A1–A3 works and A4 partly. This recheck does not relabel their execution dates, test counts or source provenance.

The old clone retained the two owned modified reports. A combined preserve/restore/checkout command was blocked once before execution by dcg. Exact refusal core:

```text
Command blocked by PreToolUse hook: BLOCKED by dcg
Reason: git restore discards uncommitted changes. Use 'git stash' or 'git diff' first.
Rule: core.git:restore-worktree
```

Did not retry, permit, bypass, restore or discard the old files. Created another fresh clone instead: `/private/tmp/loom-acceptance-record-20261212`, checked out exact `3fac893cb50c1a3f5d17dcfcda31a9d78943e1ee`; initial status empty. Only these two owned report files are subsequently changed.

Actual narrow verification:

- Read `confirmation-record-repair.json`, prior reports and actual `fd59ce25..3fac893c` intent delta. The delta changes one space to two after `intent_confirmed_sha:` only. Canonical commit subject is `docs(loom): intent 2026-12-12-remaining-skill-entrypoints confirmed`, carrying the existing recorded assent; no new assent is inferred by this witness.
- `git diff bf668e3d88c67ce727b4be49b28754798eae27bd..HEAD -- loom-code/skills loom-workflow/skills loom-design/skills` returned empty. All seven complete skill packages are byte-identical to the last tested runtime source; no behavior or matrix replay needed.
- Independently compared full previous/current intent bytes after excluding only status/pin lines: equal. Recomputed Git-blob identity `06dda97758a28e9925659f29173564ec1b9b32f6`. Publication remains unchanged. The confirmation commit includes the exact current `needs-design: no` line verbatim.
- Recomputed canonical ancestry selection using the actual checker's full-history/topological/exact-subject convention: selects `3fac893cb50c1a3f5d17dcfcda31a9d78943e1ee`. No checker changes, relaxed comparisons or requirement changes.
- Read the actual upstream canonical suite record `cbb56d873155c0c3a9c5d0602062879d1f9ef532.json`: exact current head above, content digest `cbb56d873155c0c3a9c5d0602062879d1f9ef532`, result pass, ran at `2026-12-12T11:12:04.415447+00:00`, same full-suite command previously documented. This is a read recorded result, not this witness running the suite or adversary.

Carry-over reasons, checked against actual delta:

- 1: carried over — all skill sources byte-identical, ownership/edit isolation unaffected.
- 2: carried over — same source and confirmed requirements; existing bounded behavior observations remain applicable with their historical actor-source limits.
- 3: carried over — protection-bearing sources, publication authority and confirmed body unchanged.
- 4: carried over — partly; original five Mermaid cases remain unverified from missing local dependencies, existing missing-corner blind spot and native/external/warehouse/installed-host limits remain. Both round-2 reviewers subsequently passed according to the coordinator; formal round-3 review is pending at this record-only recheck. No retrospective four-works claim.

Earlier finalization's `intake.intent-version` refusal is preserved in the repair artifact: it selected the old canonical subject rather than the noncanonical renewed confirmation record. This was a workflow-record defect, not a behavior retest or silently changed user requirement. No important finding was dismissed. No complete suite, old behavior matrix, focused behavior tests or adversarial program was executed in this record-only recheck. Package tests/finalize-review remain required, not skipped.
