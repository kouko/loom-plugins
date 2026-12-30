# Align Antigravity CLI 1.6.4 hook specs and Stop delivery check — plan
intent: 2026-12-29-update-agy-hook-tool-names@c21014fff56e0e6f163976daa34b34930322aa2e
spec: docs/loom/2026-12-29-update-agy-hook-tool-names/spec.md@f09199f
charter: 1.1

## Task DAG
Wave 0 runs two disjoint plugin updates in parallel; Wave 1 wires the `Stop` hook on top of `W0-02`; Wave 2 bumps release metadata after functional work lands.

**W0-01 Update loom-workflow agy skill-folder hook to agy 1.6.4**  after: none  acceptance: 1, 2, 4
- Files: `loom-workflow/hooks.json`, `loom-workflow/scripts/agy-validate-skill-folder.sh`, `loom-workflow/tests/test-agy-validate-skill-folder.sh`, `loom-workflow/tests/test-adversarial-agy-skill-folder.sh`
- Test: A1 positive: `matcher-write-edit-only`; negative: `no-legacy-matcher`. A2 positive: `nested-path-denied`; boundary: `flat-path-allowed`. A4 positive: `legacy-tool-ignored`; negative: `legacy-key-allowed`.
- Risk: REQ-1/2/4; narrows `test-agy-validate-skill-folder.sh` and `test-adversarial-agy-skill-folder.sh` by replacing legacy agy 1.2.2 names with `write_file`/`edit_file` and `Path` (user-decided).

**W0-02 Update loom-code PreInvocation adapter to read_file and systemMessage**  after: none  acceptance: 3, 4
- Files: `loom-code/hooks/agy_adapter.py`, `loom-code/tests/test_agy_adapter.py`, `loom-code/tests/test_adversarial_agy_adapter.py`, `loom-code/tests/test_adversarial_agy_anchor_turns.py`
- Test: A3 positive: `read-file-system-message`; negative: `no-repeat-same-turn`. A4 positive: `view-file-silent`; boundary: `absolute-path-silent`.
- Risk: REQ-3/4; narrows `test_agy_adapter.py`, `test_adversarial_agy_adapter.py`, and `test_adversarial_agy_anchor_turns.py` by replacing `view_file`/`AbsolutePath`/`ephemeralMessage` with `read_file`/`Path`/`systemMessage` (user-decided).

**W1-01 Wire agy Stop hook and update termination enforcement docs**  after: W0-02  acceptance: 5, 6
- Files: `loom-code/hooks.json`, `loom-code/hooks/agy_adapter.py`, `loom-code/hooks/session-start`, `loom-code/skills/ship/references/delivery.md`, `loom-code/tests/test_agy_adapter.py`, `loom-code/tests/test_hooks_json.py`, `loom-code/tests/test_opencode_loader.py`
- Test: A5 positive: `stop-incomplete-continues`; boundary: `stop-guard-returns-empty`. A6 positive: `opencode-only-unverified`; negative: `no-antigravity-unverified`.
- Risk: REQ-5/6; agent-decided to translate agy Stop payloads to `delivery --hook --host codex` inside `agy_adapter.py` and emit only `{decision, reason}` or `{}` per agy protojson.

**W2-01 Bump loom-workflow release metadata**  after: W0-01  acceptance: 1
- Files: `loom-workflow/.claude-plugin/plugin.json`, `loom-workflow/CHANGELOG.md`, `loom-workflow/README.md`, `loom-workflow/README.ja.md`, `loom-workflow/README.zh-TW.md`, `loom-workflow/tests/scripts/test_release_metadata.py`
- Test: A1 positive: `release-metadata-synced`; negative: `stale-version-rejected`.
- Risk: REQ-1; agent-decided patch bump (`5.48.1` -> `5.48.2`) synchronized with `README.md` and derived manifests.

**W2-02 Bump loom-code release metadata and root README**  after: W1-01  acceptance: 6
- Files: `loom-code/.claude-plugin/plugin.json`, `loom-code/CHANGELOG.md`, `loom-code/README.md`, `loom-code/README.ja.md`, `loom-code/README.zh-TW.md`, `README.md`, `loom-code/tests/test_write_plan_station_text.py`
- Test: A6 positive: `release-metadata-synced`; negative: `stale-version-rejected`.
- Risk: REQ-6; agent-decided minor bump (`3.134.3` -> `3.135.0`) for new Stop hook and updated guidance.

## Simplicity check
- none found

## Questions asked
① — what — 在修復這兩個 agy hook 之前，請先決定要不要保留對舊版 agy 工具名稱的相容性
① — what — 請問你要：1. 維持原範圍；2. 擴大納入 ephemeralMessage → systemMessage；3. 連 Stop hook 也一起納入研究與實作

## Risks
1. user-decided — support only `agy 1.6.4` tool/arg names (`read_file`/`write_file`/`edit_file` + `Path`) and remove `agy 1.2.2` legacy names.
2. user-decided — migrate `PreInvocation` `injectSteps` from deprecated `ephemeralMessage` to `systemMessage` and wire `agy` `Stop` hook.
3. agy `Stop` hook output must strictly follow protojson (`decision` and `reason` only); emitting `systemMessage` or unknown top-level keys causes fail-open deserialization errors.
