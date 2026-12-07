---
name: a-symlinked-fake-runtime-loses-the-venv-it-points-into
description: A test that fakes a loom runtime by symlinking `<runtime>/bin/python` to `sys.executable` loses the venv that interpreter belongs to — Python looks for `pyvenv.cfg` beside the symlink's parent, not the target's — so under `uv run --isolated` (the KICKOFF package-tests command) the fake runtime sees only the base interpreter's site-packages and the launcher's PyYAML validation fails, on untouched main too, while CI's non-venv interpreter stays green; build fake runtimes through `link_runtime_python` in `loom-code/tests/loom_runtime_link.py`, which also carries `pyvenv.cfg` and `lib` when `sys.prefix` is a venv
type: gotcha
sources:
  - resource: branch feat/2026-11-20-land-keep-worktree (2026-11-21) — complete suite failed 38/2920 on the change and the same files failed on untouched origin/main b2c4bdc8 while its CI passed; uv had picked an active conda base without PyYAML; rerun with UV_PYTHON set to an interpreter with PyYAML passed
  - resource: change 2026-12-07-package-suite-passes-on-current-uv (2026-12-07) — 44 tests in 9 files failed locally under uv 0.13.7 on main while CI passed; root cause the symlinked venv python; fixed by carrying pyvenv.cfg and lib into the fake runtime, squash-merged to main as 27273d0 (PR #210)
---

**Trigger:** a test builds a fake runtime directory whose `bin/python`
points at the interpreter running the test, or the complete package suite
fails locally in launcher, hook, agy-adapter or opencode-loader tests with
"installed runtime failed Python/PyYAML validation" while CI is green.

**Correct path:** create the fake interpreter with
`link_runtime_python(<runtime>/bin/python)` from
`loom-code/tests/loom_runtime_link.py`. Tests outside `loom-code/tests`
(the root install-layout test) and the generated fake uv script in
`loom-code/tests/test_loom_python_runtime.py` cannot import it and inline
the same few lines; a change to the venv handling edits all three sites.
Do not reach for a `UV_PYTHON` workaround: the fake runtime no longer
depends on the base interpreter's site-packages.

**Why:** a venv interpreter finds its environment through `pyvenv.cfg` one
directory above the executable it was started as. A bare symlink placed in
another directory has no `pyvenv.cfg` beside it, so Python falls back to the
base install, and the launcher validates with `-E -s`, which hides user
site-packages too. `uv run --isolated` always runs inside a venv; CI
pip-installs the lock into a plain setup-python base, so it never hits this.
Copying `pyvenv.cfg` and linking `lib` next to the fake runtime restores the
venv; outside a venv the helper creates only the symlink, as before.

**Limits:** the fix relies on the venv's `pyvenv.cfg` + `lib` layout; a uv
release that changes that layout needs the three sites updated together.
