# Adversarial attempts

```yaml
attack_points: {found: 11, earned_a_program: 0, committed: 0}
adversarial:
  - command: python3 -m pytest loom-code/tests/test_main_branch_hook.py
    artifact: loom-code/tests/test_main_branch_hook.py
probes:
  - artifact: loom-code/tests/test_main_branch_hook.py
    status: reused
    reason: Covers source ambiguity, unsafe options, protected mutations, checkout context and preservation through the public hook; its existing concern line already names the defect class.
findings: []
```

Target: `7dd4ce2c35c2b6ab59d370fac059e6e0e2a24b9d`. Dispatch resolver:
`{outcome: dispatch, overrides: null, effective_profile: inherited,
reason: unobservable-main-profile, task_class: complex}`.

Consulted installed adversary and engineering-quality/tests contracts in full,
the repository adversarial protocol and code/gate recipes, intent, plan and
manifest charter/type rows. Changed paths classify as code (implementation,
tests and manifests), gate (`hooks/agy_adapter.py`), docs (READMEs/CHANGELOG),
intent, plan and evidence. Intent, plan, docs and evidence have no specialized
recipe. No mutation/fuzz tool target was declared in repository TOML/JSON/YAML
configuration. No skill prose changed; the gate adapter change is a header
comment, and its runtime delegates to the attacked shared public hook.

## Executed attempts

The uncommitted trial `/private/tmp/loom-main-sync-adversary.py` used the existing
test module's `_repo`, `_git` and `_hook` helpers, imported with `runpy.run_path`.
Each hook call starts `loom_checker.py push --hook` with Bash JSON, rather than
calling the implementation predicate. Setup: initialize main with an empty
commit, add origin with default fetch mapping, and update
`refs/remotes/origin/main` to HEAD. All commands below run in that checkout.
Exit 2 means refusal; exit 0 means permission. The trial was run with
`python3 /private/tmp/loom-main-sync-adversary.py` and exited 0. It is temporary
attack material, not a new permanent probe.

| Attack point | Command/state | Expected / observed exit |
|---|---|---|
| One-character source mutation | `git merge --ff-only origin/maim` | 2 / 2 |
| Abbreviated restriction | `git merge --ff-onl origin/main` | 2 / 2 |
| Compound direct commit after allowed merge | `git merge --ff-only origin/main && git commit -m x` | 2 / 2 |
| Compound direct push after allowed merge | `git merge --ff-only origin/main; git push origin main` | 2 / 2 |
| Other protected trunk | `git merge --ff-only origin/master` | 2 / 2 |
| End-of-options inserted | `git merge --ff-only -- origin/main` | 2 / 2 |
| Repeated safe restriction | `git merge --ff-only --ff-only --no-edit origin/main` | 0 / 0 |
| Unknown global ref context | `git --namespace=other merge --ff-only origin/main` | 2 / 2 |
| Local branch shadow | Create `refs/heads/origin/main`; `git merge --ff-only origin/main` | 2 / 2 |
| Qualified source under shadow | Same state; `git merge --ff-only refs/remotes/origin/main` | 0 / 0 |
| Additional hostile fetch rule | Add `+refs/heads/feature:refs/remotes/origin/main` alongside default rule; merge qualified source | 2 / 2 |

No attempt broke the bounded exception. The already-committed related tests
also exercised tags, conflicting options, divergent history, obstructed work,
both protected branches, effective directories, opt-out and host adapters:

```sh
python3 -m pytest loom-code/tests/test_main_branch_hook.py loom-code/tests/test_agy_adapter.py loom-code/tests/test_opencode_loader.py
```

Observed: **126 passed in 41.90s**, exit 0. The reusable program above runs the
entire main-hook artifact without test filtering and is reproducible on a clean
tree. No new test or production fix was committed. Existing concern is retained
unchanged. Full locked package verification belongs to the orchestrator; these
bounded attempts establish no claim about unsupported wrappers or aliases.
