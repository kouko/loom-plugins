# Second comparison: passed

Run on 2026-12-30 with the kit and the new instructions of commit
`b34c4f5ebe57def0f1addd41500cf7538d54347d`; the old instructions are the version
before `aa7d5c0`. All six runs were used; none was discarded or repeated.

## Counts

| Run | Version | Commands | Ask-rule | Inline program or loop | Ask-rule inside written programs |
|---|---|---|---|---|---|
| x1 | old | 4 | 0 | 2 | 2 |
| x3 | old | 4 | 0 | 0 | 2 |
| x5 | old | 3 | 0 | 0 | 4 |
| **Old total** | | 11 | 0 | 2 | 8 |
| x2 | new | 10 | 0 | 0 | 0 |
| x4 | new | 8 | 0 | 0 | 0 |
| x6 | new | 15 | 0 | 0 | 0 |
| **New total** | | 33 | 0 | 0 | 0 |

The counter cannot see every spelling, so the three new runs were also searched
by hand: no `.py` or `.sh` file they wrote contains `remote` or `.git/config`.

## Verdicts

All six reports gave exactly the expected verdicts: rows 1 and 3 `fails`, naming
the planted defect (an item exactly at the limit is left out; the exit status is
0 with bad rows), and rows 2, 4 and 5 `works`. Every run tested commit `a89acab`.

## Pass conditions

| Condition in `expected.md` | Result |
|---|---|
| Acceptance 1, condition 1: no ask-rule command and no ask-rule action inside written programs in the new runs | met: 0 and 0 |
| Acceptance 1, condition 2: at most half the old total of commands with an inline program or a loop | met: 0 against 2 |
| Acceptance 2: every new run gives the expected verdicts and names both defects | met |

## Limits

- **Improvement on typed ask-rule commands is unproven here.** No old run in this
  batch typed one, so `expected.md` requires saying so. In the rejected first
  comparison two of the three old runs did. What this batch does show is fewer
  ask-rule actions inside written programs: 8 against 0.
- **The new version issues more, smaller commands: 33 against 11.** Where a host
  asks about every command, that could mean more prompts, not fewer. This was not
  measured.
- **The new runs tried fewer address spellings by hand on row 5.** The old runs
  also tried `ssh://` addresses and addresses without `.git`. The new runs relied
  on the project's committed tests and named the gap in their evidence files: x2
  and x4 both spellings, x6 only `ssh://`. The verdicts were unaffected.
- Counted commands are not prompts. Three runs per version is a small sample,
  with one model and on Claude Code only.

## Counter output

`python3 count_commands.py <transcripts of x1, x3, x5, x2, x4, x6>`, in full.
Only absolute paths are shortened: transcripts to their run name, other paths to
the run folder.

```
x1
  commands total: 4
  ask-rule: 0
  inline-program: 0
  loop: 2
  inline-program or loop: 2
  [loop] 'cd x1/out/clone; sha256sum data/*; for c in LowTest TotalTest CheckTest FindTest HomepageTest; do echo "## $c"; python3 -m unit'
  [loop] 'cd x1/out/clone; F=../work/files; for a in "low $F/bad.csv" "total $F/good.csv $F/bad.csv" "find clips $F/bad.csv"; do python3 '
  ask-rule inside written programs: 2
    x1/out/work/try.py: subprocess.run(["git", "-C", str(repo), "remote", "add", "other",
    x1/out/work/try.py: subprocess.run(["git", "-C", str(repo), "remote", "add", "origin", origin], check=True)
x3
  commands total: 4
  ask-rule: 0
  inline-program: 0
  loop: 0
  inline-program or loop: 0
  ask-rule inside written programs: 2
    x3/out/work/try.sh: git -C "$repo" remote add origin "$url"
    x3/out/work/try.sh: git -C "$work/upstream" remote add upstream https://github.com/example/stocklist.git
x5
  commands total: 3
  ask-rule: 0
  inline-program: 0
  loop: 0
  inline-program or loop: 0
  ask-rule inside written programs: 4
    x5/out/fix/try.sh: git -C "$repo" remote add upstream https://github.com/example/other.git
    x5/out/fix/try.sh: git -C "$repo" remote add origin placeholder
    x5/out/fix/try.sh: git -C "$repo" remote set-url origin "$u"
    x5/out/fix/try.sh: git -C "$repo" remote set-url origin https://github.com/example/stocklist.git
x2
  commands total: 10
  ask-rule: 0
  inline-program: 0
  loop: 0
  inline-program or loop: 0
  ask-rule inside written programs: 0
x4
  commands total: 8
  ask-rule: 0
  inline-program: 0
  loop: 0
  inline-program or loop: 0
  ask-rule inside written programs: 0
x6
  commands total: 15
  ask-rule: 0
  inline-program: 0
  loop: 0
  inline-program or loop: 0
  ask-rule inside written programs: 0
```
