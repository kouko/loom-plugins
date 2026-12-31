## Station summary

| station | artifact | who decides |
|---|---|---|
| capture-intent | `docs/loom/intent/<change-id>.md`; tools it calls also write root `PRINCIPLES.md` and `DESIGN.md` | user, decision point ① |
| write-spec | `docs/loom/<change-id>/spec.md` | user, decision point ②, product only; agent declares pre-build risk |
| write-plan | `docs/loom/<change-id>/plan.md` | agent; runs ① itself without loom-design |
| build | commits on the change branch | agent |
| closing-review | `docs/loom/<change-id>/attestation.json`; an acceptance test report unless the user skipped it or the checker exempts the change | fresh-context reviewers; the Review policy sets their number |
| ship | pushed change branch and pull request | automatic for canonical intent authorization; one user decision for a legacy intent; merge is separate |
| maintain | new `docs/loom/intent/<change-id>.md` | agent (dedupe is mechanical) |
