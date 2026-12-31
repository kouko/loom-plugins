# Kickoff Defaults — loom-plugins

<!-- One line per key, grammar `- <key>: <value> — <reason> (<date>)`.
Keys are declared in loom-code/contract/manifest.yaml `kickoff_defaults`;
loom_checker.py reads this file. Absent key = default. -->

- second-vendor: suggest — report cross-vendor review availability without blocking; recommend it for grounded high risk and require opt-in before Closing Review (2026-09-15)
- package-tests: uv run --isolated --with-requirements requirements-package-tests.lock python scripts/run_package_tests.py --loom-family -q — the runner is the single inventory for every Loom pytest and shell-test surface; CI selects named groups from the same inventory, while the complete suite runs at the end of Build and again in finalize-review; isolated invocations preserve per-directory pytest configurations and module names; the hash-verified lock avoids host-Python drift; the code group retains pytest-xdist `-n auto`; a bare pytest at the repo root aborts on dbt-wiki collection (2026-09-15)
- test-timeout: 1200 — the complete suite needs almost 10 minutes on a 4-core container, so the default limit of 600 seconds stopped 3 of 5 runs that reported no failing test (2026-12-30)
- standing-docs: waived — DESIGN.md never applies to a plugin repo; PRINCIPLES.md exists and is ratified per change kind (2026-09-03)
- session-start-baseline: 923fb84a 5278 — measured with `bash loom-code/hooks/session-start </dev/null | python3 -c 'import sys;print(len(sys.stdin.read().split()))'` in an empty git repo, merge-base of the loom 1.0 change (Python str.split — wc disagrees between macOS and GNU) (2026-09-03)
- interface-surfaces: **/cli/**, **/api/**, **/commands/**, **/*.tsx, **/templates/** — manifest default; SKILL.md and hooks are the `skill`/`gate` artifact types, not user interfaces, so skill edits stay engineering (2026-09-03)
- docs-lint: none — no lint adopted yet; internal loom docs are English from 2026-09-05 — see intent 2026-09-03-artifact-language-policy (2026-09-05)

Removed `default-lane` — no checker code read it once the reviewer floor became path-computed, and per-change step selection replaces lanes; see intent 2026-09-14-expert-mode-step-selection (2026-09-14); step selection was itself removed by intent 2026-10-01-remove-expert-mode, so skipping a step in plain words is the only skip route (2026-10-01)

Note 2026-11-21: the package-tests entry above is kept as written on 2026-09-15. The dbt-wiki directory it names no longer exists in this repo, so its abort reason no longer applies.
