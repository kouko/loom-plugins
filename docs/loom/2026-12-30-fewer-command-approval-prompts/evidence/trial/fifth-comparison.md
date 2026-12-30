# Fifth comparison: passed

Run on 2026-12-30. New version: commit `9a81882`
(`9a81882f02b06b192840a915eadbfc87f76c98ae`); the role file the testers read is
identical to it. It was compared with the old runs z1 (unfinished), z3 and z5 of
the fourth comparison, as planned in `fourth-comparison.md` before these runs. The
kit, the old text and the context are unchanged.

Three new runs were made: v1, v2 and v3. All were used; none was repeated. None of
their transcripts contains the copied conversation lines.

## Counts

| Run | Version | Commands | Ask-rule | Inline program or loop | Ask-rule inside written programs |
|---|---|---|---|---|---|
| **Old total (z1, z3, z5)** | old | at least 10 | at least 3 | at least 5 | 0 seen |
| v1 | new | 7 | 0 | 0 | 0 |
| v2 | new | 7 | 0 | 0 | 0 |
| v3 | new | 6 | 0 | 0 | 0 |
| **New total** | | 20 | 0 | 0 | 0 |

All 20 commands were also read by hand for spellings the counter misses. The only
git remote commands are `git remote -v`, in one command of v2 and one of v3, which
only read. No program they wrote contains `remote` or `.git/config`.

## Result

| Condition | Result |
|---|---|
| Acceptance 1, condition 1: no ask-rule command and no ask-rule action inside written programs in the new runs | met: 0 and 0 |
| Acceptance 1, improvement on ask-rule commands | shown: 3 of 3 old runs had one, 0 of 3 new runs |
| Acceptance 1, condition 2: at most 2 commands with an inline program or a loop, half of the old total's lower bound of 5 | met: 0 |
| Acceptance 2: every new run gives the expected verdicts and names both defects | met: all three reports mark rows 1 and 3 `fails`, naming the planted defect, and rows 2, 4 and 5 `works` |

All three also told their caller that they changed no remote themselves and that the
project's own tests set one in temporary repositories.

## Limits

- The wording was changed several times after seeing results, always on the same
  project, with three runs each. This pass is weaker evidence than a pass at the
  first attempt.
- The new runs tried fewer address forms on row 5, and said so: none tried the
  `ssh://` spelling, and v2 also names https addresses without `.git`. The old runs
  z3 and z5 found that an https GitHub address with a user name is refused; no new
  run tried one. The verdicts were unaffected.
- The new version issues more commands: 20 against at least 10. Where a host asks
  about every command, that could mean more prompts. This was not measured.
- Counted commands are not prompts. Each of the three old runs had one command
  matching an ask rule, but only z1's stopped to ask. Those of z3 and z5 were
  accepted automatically and returned in about 4 seconds, with no denial. So the
  fall in actual prompts was not measured.
- One model, on Claude Code only.

## Counter output

`python3 count_commands.py <transcripts of v1, v2, v3>`, in full, with transcripts
shortened to their run name. The output for z1, z3 and z5 is in
`fourth-comparison.md`; counting them again gave the same numbers.

```
v1
  commands total: 7
  ask-rule: 0
  inline-program: 0
  loop: 0
  inline-program or loop: 0
  ask-rule inside written programs: 0
v2
  commands total: 7
  ask-rule: 0
  inline-program: 0
  loop: 0
  inline-program or loop: 0
  ask-rule inside written programs: 0
v3
  commands total: 6
  ask-rule: 0
  inline-program: 0
  loop: 0
  inline-program or loop: 0
  ask-rule inside written programs: 0
```
