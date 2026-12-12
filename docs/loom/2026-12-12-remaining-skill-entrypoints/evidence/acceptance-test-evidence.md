# Remaining skill entrypoints — independent acceptance evidence

Tried on 2026-12-12, in a clean clone at exact HEAD `5b3f96d9eb15eb4e2cfd14e630267cee87ed89a5`.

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
