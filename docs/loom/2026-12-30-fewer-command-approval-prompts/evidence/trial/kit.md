# The comparison kit

The records in this folder name two programs that are no longer kept here. A change
store may hold programs only under `evidence/probes/`, which is for adversarial
probes. These two were not probes, and all runs that needed them are done.

| Program | What it did | sha256 |
|---|---|---|
| `count_commands.py` | Counted, in agent transcripts, the commands matching the host's ask rules, those with an inline program or a loop, and the ask-rule actions inside programs the agent wrote. Its docstring lists what it cannot see. | `ba7c78a6908ccdcb2cddcf2e126ae5fdbba41d59e04b05e1743d6faa73554a49` |
| `make_fixture.py` | Created the test project: a small command-line tool with five Acceptance rows and two planted defects. Every run made the same commit, `a89acab`. | `aaf98e8605eb358f3bdaa4f748c0a2947d6071fac6c17907026a6e211881ed22` |

`python3 count_commands.py --self-check` last reported 36 of 36 samples correct,
run on the version with the checksum above just before it was removed.

## Reading the source

Commit `46ad27d` of this change's pull request still holds both programs, exactly
as the second to fifth comparisons used them:

```
git show 46ad27d:docs/loom/2026-12-30-fewer-command-approval-prompts/evidence/trial/count_commands.py
git show 46ad27d:docs/loom/2026-12-30-fewer-command-approval-prompts/evidence/trial/make_fixture.py
```

The main branch receives the change as one squashed commit, so a normal clone does
not contain `46ad27d`. Fetch the pull request's head first:
`git fetch origin pull/<number>/head`.

The first comparison was counted with the earlier `count_commands.py` of commit
`39b7f61`, reachable the same way.
