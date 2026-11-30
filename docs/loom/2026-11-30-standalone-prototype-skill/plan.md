# Standalone prototype skill — plan
intent: 2026-11-30-standalone-prototype-skill@b75d015d
charter: 1.1

## Current State Evidence
- Forward: `loom-design/skills/capture-intent/SKILL.md` Step 1 and `write-spec/SKILL.md` Step 2 consult design-research for consequential evidence gaps.
- Reverse: `loom-design/skills/design-research/SKILL.md` excludes building/testing prototypes; no caller needs modification to make a separately discoverable prototype.
- Error: earlier isolated native CLI runs selected the prototype during write-spec; capture-intent selection differed. Description-only causality and repeatability remain unverified.
- Data: `loom-design/.claude-plugin/plugin.json` discovers the skills directory; the package contains no prototype yet.
- Boundary: `tests/test_loom_plugin_install_layout.py`, `tests/test_loom_skill_description_catalog.py` and `loom-code/contract/manifest.yaml` enumerate the plugin surface and counted tools.

## Task DAG

**W1-01 Add self-contained prototype and behavioral guidance** after: none acceptance: 1
- Files: `loom-design/skills/prototype/SKILL.md`, `loom-design/skills/prototype/references/logic.md`, `loom-design/skills/prototype/references/ui.md`, `loom-design/skills/prototype/README.md`, `loom-design/tests/test_prototype_package.py`
- Test: A1 positive: portable-discovery; negative: missing-reference.
- Risk: agent-decided — adopt tested second draft derived from Matt Pocock's MIT prototype, include pinned source and attribution; keep candidate description text in block scalar, no new callers.

**W2-01 Register existing inventory and update guard expectations** after: W1-01 acceptance: 1,4
- Files: `loom-code/contract/manifest.yaml`, `loom-code/tests/test_contract_manifest.py`, `docs/loom/evidence/mechanisms.yaml`, `loom-code/scripts/check_mechanisms.py`, `loom-code/tests/test_check_mechanisms.py`, `tests/test_loom_plugin_install_layout.py`, `tests/test_loom_skill_description_catalog.py`
- Test: A1 positive: installed-catalog; negative: unregistered-skill. A4 positive: unchanged-stations; boundary: one-extra-tool-and-description-budget.
- Risk: agent-decided — optional in-flow tool is counted, not a workflow stage; explicitly admit one skill and tool, preserve frozen historical corpus, exact one-skill ceiling increase.

**W2-02 Preserve pilot and run bounded independent host/behavior checks** after: W1-01 acceptance: 2,3,4
- Files: `docs/loom/2026-11-30-standalone-prototype-skill/evidence/pilot.md`, `docs/loom/2026-11-30-standalone-prototype-skill/evidence/behavior.md`
- Test: A2 positive: concrete-interaction-choice; negative: no-prototype-for-fixed-request. A3 positive: runnable-guided-and-free-play; negative: no-prod-writes. A4 positive: native-station-discovery; negative: no-unnecessary-prototype.
- Risk: agent-decided — preserve prior raw findings and limitations; verify isolated positive/negative cases on Codex and Claude, no claims about unavailable hosts or description-only causality.

**W3-01 Update design package release and guides** after: W2-01,W2-02 acceptance: 5
- Files: `loom-design/.claude-plugin/plugin.json`, `loom-design/.codex-plugin/plugin.json`, `loom-design/plugin.json`, `loom-design/package.json`, `loom-design/CHANGELOG.md`, `loom-design/tests/spec/test_capture_intent_contract.py`, `.claude-plugin/marketplace.json`
- Test: A5 positive: design-release-pin-and-manifest-sync; boundary: no-station-changes.
- Risk: agent-decided — minor release for new skill; changelog entry, pin test and canonical manifest first, generated manifests sync.

**W3-02 Update code registration release and shared guides** after: W3-01 acceptance: 5
- Files: `loom-code/.claude-plugin/plugin.json`, `loom-code/.codex-plugin/plugin.json`, `loom-code/plugin.json`, `loom-code/package.json`, `loom-code/CHANGELOG.md`, `loom-code/tests/test_write_plan_station_text.py`
- Test: A5 positive: counted-admission-and-code-release-pin; boundary: no-new-gate.
- Risk: agent-decided — minor release for contract registration and budget; explicit budget exception, pin test rewrite, sync generated manifests.

**W3-03 Synchronize catalog documentation** after: W3-02 acceptance: 5
- Files: `README.md`, `loom-design/README.md`, `loom-design/README.zh-TW.md`, `loom-design/README.ja.md`, `loom-code/README.md`, `loom-code/README.zh-TW.md`, `loom-code/README.ja.md`
- Test: A5 positive: catalog-and-release-navigation; boundary: no-router-mandate.
- Risk: agent-decided — document prototype as optional capability independent of discovery router; no edits to existing SKILL.md files.

## Simplicity check
- Keep W1 structural and put A2/A3 behavior evidence only in W2 — taken

## Questions asked
① — what — 請確認這份正式實作範圍。

## Risks
1. user-decided — independent skill, directly reference Matt Pocock's prototype for v1, retain previously tested decision-first adaptation.
2. agent-decided — no new mandatory station, explicit cross-skill call, or production promotion; no inferred user preference from runnable prototype.
3. agent-decided — prior native observations are not proof of description causality or broad reliability; report actual activation and failures independently of simulated behavior.
