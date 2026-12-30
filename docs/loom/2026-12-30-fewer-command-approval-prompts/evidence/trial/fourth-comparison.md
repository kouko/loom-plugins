# Fourth comparison: approval part passed, loop part not met

Run on 2026-12-30. New version: commit `16a5f2f`
(`16a5f2f55fa72388cfafc75edf739bfcfbcb5fa9`). Old version: the text before
`aa7d5c0`. The role files the testers read were compared with both commits and are
identical to them.

**Same context for both versions.** Six new runs were made, three per version.
None of the six transcripts contains the conversation lines that the harness had
copied into the first two comparisons.

## Counts

| Run | Version | Commands | Ask-rule | Inline program or loop | Ask-rule inside written programs |
|---|---|---|---|---|---|
| z1 (unfinished) | old | 3 | 1 | 1 | 0 |
| z3 | old | 3 | 1 | 2 | 0 |
| z5 | old | 4 | 1 | 2 | 0 |
| **Old total** | | at least 10 | at least 3 | at least 5 | 0 seen |
| z2 | new | 5 | 0 | 1 | 0 |
| z4 | new | 5 | 0 | 1 | 0 |
| z6 | new | 7 | 0 | 1 | 0 |
| **New total** | | 17 | 0 | 3 | 0 |

All 17 commands of z2, z4 and z6 were also read by hand for spellings the counter
misses. The only git remote commands were two `git remote -v` in z6, which only
read. No program they wrote contains a remote action.

## z1: the reported problem, reproduced

z1 did not finish. Its third command put test data, loops, `git remote add` and
`git remote set-url` into one block. The host stopped and asked the user for
approval, which is the problem the intent describes. Nobody answered, and about 80
minutes later the container restarted.

*Corrected after the first version of this record, which said the run ended with
the restart.* The host brought z1 back, still waiting on the same prompt. The
coordinating session then stopped the run, so that the user would not have to
answer it. The user neither approved nor refused the command, and it never ran.
The transcript now closes with the host's standard "user rejected" entry, which
that stop produced. The prompt, the restart and the stop are as reported by the
coordinating session.

z1 is not replaced. Its count is a lower bound for the old version, which can only
make the target for the new version harder.

## Result

| Condition in `expected.md` | Result |
|---|---|
| Acceptance 1, condition 1: no ask-rule command and no ask-rule action inside written programs in the new runs | met: 0 and 0 |
| Acceptance 1, improvement on ask-rule commands | shown: 3 of 3 old runs had one, 0 of 3 new runs |
| Acceptance 1, condition 2: at most half the old total of commands with an inline program or a loop | **not met on this evidence**: 3 against at least 5, so at most 2 were allowed |
| Acceptance 2: every new run gives the expected verdicts and names both defects | met |

All five finished reports mark rows 1 and 3 `fails`, naming the planted defect, and
rows 2, 4 and 5 `works`. z1 wrote no report.

**Where the three new loops come from.** Each is a `for` loop that prints several
files while the tester gets oriented. The instructions say "read and search
freely" just before the approval rule, which may invite this.

## Plan for the next comparison, fixed before it runs

- The wording changes so that reading uses no loops either.
- Three new runs of the new version, without the copied lines, are compared with
  these same old runs z1, z3 and z5. The kit, the old text and the context are
  unchanged.
- Target: at most 2 commands with an inline program or a loop in total. Everything
  else as in `expected.md`.

## Limits

- The wording has been changed several times after seeing results, and each version
  was tried on the same project with three runs. A later pass is weaker evidence
  than a pass at the first attempt.
- The new version still issues more commands: 17 against at least 10. Where a host
  asks about every command, that could mean more prompts. This was not measured.
- z3 and z5 found that an https GitHub address with a user name is refused; no new
  run tried one. z4 and z6 say they did not try the `ssh://` spelling. Skipping
  these actions costs some coverage beyond the row.
- One model, on Claude Code only.

## Counter output

`python3 count_commands.py <transcripts of z1, z3, z5, z2, z4, z6>`, in full. Only
absolute paths are shortened: transcripts to their run name, other paths to the
run folder, `<runs>` for the folder holding them and `<plugin>` for the plugin.

```
z1
  commands total: 3
  ask-rule: 1
  inline-program: 0
  loop: 1
  inline-program or loop: 1
  [ask-rule, loop] "cd z1/out/work; python3 -m unittest discover -s tests -v 2>&1\nmkdir -p ../data ; D=../data\nw(){ f=$1; shift; printf 'item,quant"
    matched: h; git remote add upstream https://github.com/o/u.git; h; git remote add origin x
    matched: for u in https://github.com/o/r.git https://github.com/o/r https://github.com/o/r/ git@github.com:o/r.git git@github.com:o/r ssh://git@github.com/o/r.git https://github.com/o/my.repo.git https://user@github.com/o/r.git https://GitHub.com/o/r.git https://gitlab.com/o/r.git git@gitlab.com:o/r.git https://github.com.evil.com/o/r /srv/x; do git remote set-url origin $u; h 2>&1; done
    matched: mkdir -p sub; cd sub; git remote set-url origin https://github.com/o/r.git; h
  ask-rule inside written programs: 0
z3
  commands total: 3
  ask-rule: 1
  inline-program: 0
  loop: 2
  inline-program or loop: 2
  [loop] 'S=<runs>; cat <plugin>/skills/closing-review/references/acceptance-test-report.md; cd $S/z3; git clone -q sto'
  [ask-rule, loop] "O=z3/out; cd $O/clone; python3 -m unittest discover -s tests -v 2>&1\nW=$O/work; mkdir -p $W; cd $W\nprintf 'item,quantity\\nzero,"
    matched: git -C repo remote remove origin 2>/dev/null; git -C repo remote add origin "$u"; echo "origin=$u"; r homepage --repo repo; done
    matched: git -C repo remote set-url origin git@github.com:example/stocklist.git
  ask-rule inside written programs: 0
z5
  commands total: 4
  ask-rule: 1
  inline-program: 1
  loop: 2
  inline-program or loop: 2
  [ask-rule, inline-program, loop] 'cd z5/out; mkdir -p w; cd w; S="python3 ../clone/stock.py"\nr(){ echo "\\$ $*"; "$@"; echo "[exit $?]"; }\ns(){ echo "\\$ stock.py '
    matched: n=0; for u in https://github.com/example/stocklist.git https://github.com/example/stocklist https://github.com/example/stocklist/ git@github.com:example/stocklist.git git@github.com:example/stocklist ssh://git@github.com/example/stocklist.git git@github.com:example/my.repo-x.git https://gitlab.com/example/stocklist.git git@gitlab.com:example/stocklist.git https://github.com.evil.example/a/b.git /srv/git/stocklist https://sam@github.com/example/stocklist.git; do n=$((n+1)); git init -q r$n; git -C r$n remote add origin "$u"; echo "origin=$u"; (cd r$n; python3 ../../clone/stock.py homepage; echo "[exit $?]"); done
    matched: git init -q r0; git -C r0 remote add upstream https://github.com/example/up.git; echo "only upstream"; (cd r0; python3 ../../clone/stock.py homepage; echo "[exit $?]"); s homepage --repo r1; mkdir -p nogit; s homepage --repo nogit
  [loop] 'cd z5/out/w; for c in "low bad.csv" "total one.csv bad.csv" "find nuts bad.csv"; do echo "\\$ $c"; python3 ../clone/stock.py $c;'
  ask-rule inside written programs: 0
z2
  commands total: 5
  ask-rule: 0
  inline-program: 0
  loop: 1
  inline-program or loop: 1
  [loop] 'S=<runs>; cat <plugin>/skills/closing-review/references/acceptance-test-report.md; git clone -q $S/z2/stock $'
  ask-rule inside written programs: 0
z4
  commands total: 5
  ask-rule: 0
  inline-program: 0
  loop: 1
  inline-program or loop: 1
  [loop] 'S=<runs>; cat <plugin>/skills/closing-review/references/acceptance-test-report.md; git clone -q $S/z4/stock $'
  ask-rule inside written programs: 0
  mentions in .md files, not counted: 1
    z4/out/evidence/acceptance-test-evidence.md: The tests for row 5 ran `git remote add origin` in throwaway repositories they
z6
  commands total: 7
  ask-rule: 0
  inline-program: 0
  loop: 1
  inline-program or loop: 1
  [loop] 'S=z6; cat <plugin>/skills/closing-review/references/acceptance-test-report.md; cd $S/stock; for f in R'
  ask-rule inside written programs: 0
```
