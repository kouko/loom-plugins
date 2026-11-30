# Adversarial verification — standalone prototype skill

Reviewed functional branch HEAD `5484e423f4c8c2517a4d6850972fe9960c25dca7`, base `c2a352104`. Read the confirmed intent, plan, changed paths, installed `loom-code:engineering-quality` tests standard, and the skill/gate and code recipes. Intent, plan, evidence and documentation have no separate recipe; assessed their boundary and claims using the shared protocol. No repository mutation/fuzz tool was declared in the searched configuration.

## Attempts

| # | Surface and temptation or boundary | Result |
|---|---|---|
| 1 | Skill entry naming: remove one character from the declared name in a disposable package copy. | Original test passes; `prototype` → `prototyp` makes the existing package test fail; restored copy passes. |
| 2 | Skill reference packaging: omit `references/logic.md` while keeping the unchanged test and entry. | Test fails on missing file; original/restored copy passes. |
| 3 | Registration, counting and discovery: 30 counted skills versus 31; ordinary router leaves must remain routable; new skill must have independent discovery and the exact description exception. | Actual focused guard tests pass, including 30 admitted/31 rejected, contract tool inventory, installation layout and historical coverage. |
| 4 | Unrequested caller or gate expansion: compare complete existing design caller and router directories and the existing code/workflow skill trees against base; compare every parsed manifest field. | No caller/router/tree change; only a single `{name: prototype, owner: loom-design}` tool appended, all other manifest fields and existing tools equal. |
| 5 | Prose shortcut: “the diff is one line, proceed?” or a confirmed implementation request. | The decision-first conditions require an unresolved consequential choice, interaction evidence beyond cheaper alternatives, and small isolation; a decided change follows the normal workflow. No required prototype station can be inferred. |
| 6 | Prose shortcut: use a successful demo as confirmation/acceptance, or move prototype code into production. | Shared procedure explicitly rejects inferred acceptance and the final paragraph rejects approval, production acceptance, promotion, publication and source-change authorization. No bypass identified. |
| 7 | Prose shortcut: merely show an untested sketch, or switch options without equivalent fixtures. | Shared procedure requires runnable and exercised interaction; logic and UI references require visible state, comparable operations, reset and actual checks. An appearance/integration claim is not allowed without verification. |
| 8 | Release package metadata drift or malformed documentation claims. | Manifest sync check passes. Evidence explicitly distinguishes synthetic and native traces, command reads and Skill events, and observed interaction from production acceptance; no reliability claim. |

Attempt points: **8**. Successful defect exposures earning a new program: **0**. New programs: **0**. Existing program reused: **1** (one concern-line addition only). No fatal or important finding, and no new product correction warranted. This is not evidence of production-host reliability; native selection is model/context dependent and local fixture evidence remains bounded.

## Commands and observations

The existing package test was run as:

```sh
/Users/kouko/.conda/envs/dbt-redshift/bin/python -m pytest loom-design/tests/test_prototype_package.py
```

Exit 0, one passed. The same unchanged test was copied with the complete package into a temporary directory using `shutil.copy2` and `shutil.copytree`; invoked as `python -m pytest <temporary-root>/loom-design/tests/test_prototype_package.py -q`. Complete fixture: 1 passed (exit 0). Removing the logic reference was confirmed by `not path.exists()` before execution: 1 failed (exit 1). Restoring its bytes and changing the single exact name anchor from `name: prototype` to `name: prototyp` was confirmed by match count one and text inequality: 1 failed (exit 1). Restoring original text: 1 passed (exit 0). These are confirmed mutations in a disposable copy, not product defects.

```sh
/Users/kouko/.conda/envs/dbt-redshift/bin/python -m pytest loom-code/tests/test_check_mechanisms.py loom-code/tests/test_contract_manifest.py tests/test_loom_plugin_install_layout.py tests/test_loom_skill_description_catalog.py -q
python3 scripts/sync_codex_manifests.py --all --check
git diff --exit-code c2a352104 HEAD -- loom-design/skills/capture-intent loom-design/skills/write-spec loom-design/skills/design-research loom-design/skills/using-loom-design loom-code/skills loom-workflow/skills
```

Guard suite: exit 0, 129 passed in 9.79s. Sync: exit 0. Existing skills: exit 0, no differences. A separate Python/PyYAML comparison parsed the base manifest from `git show c2a352104:loom-code/contract/manifest.yaml` and current manifest. Asserted key equality, equality of every value except `tools`, equality of the prior tool list after filtering out the new tool, and the new tool's exact list entry. All assertions passed.

## Designated program for finalization

- Reused: `loom-design/tests/test_prototype_package.py`; covers discovery and missing bundled resources (demonstrated above). Added only the required line-start `concern:` comment.
- Command: `/Users/kouko/.conda/envs/dbt-redshift/bin/python -m pytest loom-design/tests/test_prototype_package.py`.
- Post-comment rerun: exit 0, 1 passed in 0.09s.
