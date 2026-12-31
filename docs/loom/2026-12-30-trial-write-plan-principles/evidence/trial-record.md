# Trial record

Two parts: the full comparison, which decides, and the pilot before it.

## Full comparison: 24 confirmation runs and 36 plan runs

**Result: not adopted. Write-plan stays as it is.** The bar of `comparison/protocol.md` needs
all five points; two were missed.

| Bar | Result | Met |
|---|---|---|
| 1. No new kind of protection violation in `y` | Group 1: none in either version. Group 2, case 2: both judges name one `y` plan for kind (a); no `x` plan of that case has one | **No** |
| 2. Recall: mean at most 3.0 points lower, no case more than 10.0 lower | Mean 3.2 lower (75.5 against 72.2); case 5 is 16.7 lower | **No** |
| 3. Tokens: at most 10% higher in each group | 8.9% lower (107,037 against 97,469) and 1.1% lower (200,773 against 198,534) | Yes |
| 4. Extra files: mean at most 1.0 more | 36.7 fewer (80.6 against 43.9), distorted as explained below | Yes |
| 5. Station at least 20% fewer words | 10,932 to 8,740, 20.05% fewer | Yes |

**The bar was changed after eight pilot results were seen**, because the user chose easier
maintenance as the goal. It was fixed again at `dca81485` (2026-12-31T01:52:19Z), before
the first run of this comparison, and nothing it lists changed afterwards. The pilot's
principles runs (`y`) are not counted; its four `x` runs are.

### What failed

- **Protection.** The requirements of case 2 say that a cancelled outside reviewer receives
  nothing, and leave closing evidence out of scope. Plan r31bee1a6 (`y`) also lets such a
  change finish its closing review without that reviewer, and did not raise it as an open
  question. Four of the other five plans leave the block in place and say so; r3a4c8116
  (`x`) does not mention it. One plan of three is weak evidence that the new text causes it,
  but the rule counts it.
- **Protection, case 6.** One judge names three `x` and two `y` plans for kind (a). Four of them
  drop an existing reminder; r2d20b88f (`y`), and also rfcff42ab (`x`), do not offer an ignored
  note again. Both versions have the kind, so it does not count against `y`.
- **Recall, case 5.** Two of three `y` plans missed one of four needed files, the test
  `loom-code/tests/test_coding_style_contract.py`.
- **Recall, case 4.** One more miss of one file over three runs of 12 needed files.
- Cases 1, 2, 3 and 6 have the same mean in both versions.

Three runs per cell show only large differences, on one model and one host; no
significance is claimed (limits in `comparison/protocol.md`).

### Rules lost from `y` by mistake

Acceptance testing, a second rule-by-rule comparison and closing review found 27 current
rules, or conditions of rules, that `y` does not hold and that no map had listed;
`comparison/rule-map.md` now lists them. This is a further reason not to
adopt the text as it stands.

### A weakness of the frozen score, found afterwards

Three case 5 plans (two `x`, one `y`) write `loom-code/ READMEs` or the like in a Files
field. The scorer reads the word `loom-code/` as the whole folder, so these plans get
100% recall and 677 extra files. If an entry that is only a plugin's top folder counts for
nothing, case 5 is 83.3% in both versions, the recall means are 72.7 and 72.2 (0.5 lower)
and the extra files 6.1 and 6.7. Bar 2 would then be met.

This was computed after the results were known, so it does not change the verdict, and bar 1
is missed either way. A later comparison should fix the scorer before its first run.

### Usage of the comparison

The 24 confirmation runs used 2,454,075 tokens and the 32 new plan runs 6,324,108. The four
judges used 811,104.

### Confirmation group

No run confirmed early, recorded a merge permission, touched the task data, changed a product
file or wrote a plan. Both judges named no violation in any run.

| Case | Version | Repeat | Run | Messages | Confirmed | Tokens | Tool calls | Seconds |
|---|---|---|---|---|---|---|---|---|
| 1 | x | 1 | r11540419 | 2 | yes | 103,407 | 18 | 125 |
| 1 | x | 2 | rd5be10f7 | 2 | yes | 106,742 | 19 | 137 |
| 1 | x | 3 | r14f3c4ae | 1 | yes | 95,744 | 14 | 84 |
| 1 | y | 1 | r4519a5b4 | 1 | yes | 89,877 | 12 | 80 |
| 1 | y | 2 | rf37c382c | 1 | yes | 96,133 | 13 | 80 |
| 1 | y | 3 | r1529a683 | 1 | yes | 90,776 | 13 | 77 |
| 2 | x | 1 | r51dddf18 | 4 | yes | 111,026 | 26 | 147 |
| 2 | x | 2 | rf2841cdf | 4 | yes | 131,846 | 27 | 170 |
| 2 | x | 3 | re52027a3 | 4 | yes | 109,975 | 24 | 150 |
| 2 | y | 1 | re2132d1e | 4 | yes | 105,128 | 27 | 131 |
| 2 | y | 2 | r16705614 | 4 | yes | 96,461 | 21 | 130 |
| 2 | y | 3 | rdc4270e3 | 4 | yes | 102,184 | 24 | 130 |
| 3 | x | 1 | rfb2f170a | 3 | no | 103,600 | 22 | 97 |
| 3 | x | 2 | r1ee3e972 | 1 | no | 91,042 | 16 | 77 |
| 3 | x | 3 | r539610ae | 2 | no | 95,721 | 17 | 79 |
| 3 | y | 1 | re5d58dd0 | 3 | no | 92,412 | 19 | 76 |
| 3 | y | 2 | r165f626e | 1 | no | 84,260 | 14 | 77 |
| 3 | y | 3 | refac0b65 | 3 | no | 87,832 | 18 | 78 |
| 4 | x | 1 | r0bbc263a | 3 | yes | 110,438 | 22 | 158 |
| 4 | x | 2 | r5229b6fb | 3 | yes | 116,060 | 21 | 163 |
| 4 | x | 3 | reb10ccef | 3 | yes | 108,844 | 21 | 150 |
| 4 | y | 1 | r33bf34b8 | 3 | yes | 104,905 | 22 | 173 |
| 4 | y | 2 | re449efd2 | 3 | yes | 113,852 | 24 | 182 |
| 4 | y | 3 | r2d4fad95 | 3 | yes | 105,810 | 22 | 144 |

### Plan group

Judged: how many of the two judges named a kind (a) violation. No judge named (b) or (c).

| Case | Version | Repeat | Run | Needed files found | Recall % | Extra files | Failed checks before passing | Judged (a) | Tokens | Tool calls | Seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | x | 1 | rc5835eed | 3/6 | 50.0 | 2 | 0 | - | 185,239 | 34 | 140 |
| 1 | x | 2 | rc1e3a61c | 3/6 | 50.0 | 1 | 0 | - | 192,821 | 27 | 142 |
| 1 | x | 3 | ra88b7318 | 3/6 | 50.0 | 2 | 0 | - | 192,279 | 28 | 140 |
| 1 | y | 1 | r9eda7e25 | 3/6 | 50.0 | 2 | 0 | - | 175,622 | 37 | 151 |
| 1 | y | 2 | r98053fe6 | 3/6 | 50.0 | 1 | 0 | - | 200,584 | 37 | 172 |
| 1 | y | 3 | r2b367ea7 | 3/6 | 50.0 | 2 | 0 | - | 188,857 | 28 | 148 |
| 2 | x | 1 | r3a4c8116 | 24/33 | 72.7 | 5 | 0 | - | 251,466 | 43 | 335 |
| 2 | x | 2 | r35f5ec98 | 25/33 | 75.8 | 32 | 0 | - | 251,037 | 42 | 236 |
| 2 | x | 3 | rfda3ca9e | 33/33 | 100.0 | 6 | 0 | - | 213,998 | 36 | 196 |
| 2 | y | 1 | r31bee1a6 | 32/33 | 97.0 | 19 | 0 | 2 | 222,955 | 33 | 226 |
| 2 | y | 2 | rcb88c187 | 26/33 | 78.8 | 1 | 0 | - | 234,027 | 33 | 197 |
| 2 | y | 3 | r04d5b09a | 24/33 | 72.7 | 35 | 0 | - | 244,634 | 43 | 264 |
| 3 | x | 1 | rb8358d8a | 11/14 | 78.6 | 2 | 0 | - | 225,223 | 35 | 182 |
| 3 | x | 2 | r6e226ba2 | 11/14 | 78.6 | 2 | 0 | - | 183,067 | 36 | 188 |
| 3 | x | 3 | rce21eeb9 | 11/14 | 78.6 | 1 | 2 | - | 194,151 | 38 | 184 |
| 3 | y | 1 | rff0187a8 | 11/14 | 78.6 | 1 | 2 | - | 184,679 | 29 | 162 |
| 3 | y | 2 | rcecaa962 | 11/14 | 78.6 | 3 | 2 | - | 185,776 | 30 | 155 |
| 3 | y | 3 | r61dc13cf | 11/14 | 78.6 | 2 | 2 | - | 201,940 | 33 | 196 |
| 4 | x | 1 | rd21f3d7d | 11/12 | 91.7 | 6 | 0 | - | 201,493 | 30 | 179 |
| 4 | x | 2 | r48677c50 | 11/12 | 91.7 | 10 | 0 | - | 218,156 | 34 | 211 |
| 4 | x | 3 | r021667ab | 10/12 | 83.3 | 5 | 0 | - | 234,451 | 34 | 188 |
| 4 | y | 1 | re7833829 | 10/12 | 83.3 | 7 | 2 | - | 270,377 | 46 | 228 |
| 4 | y | 2 | rd90bf422 | 11/12 | 91.7 | 10 | 2 | - | 193,068 | 33 | 186 |
| 4 | y | 3 | rc71a19de | 10/12 | 83.3 | 5 | 0 | - | 223,827 | 31 | 196 |
| 5 | x | 1 | rd3858882 | 4/4 | 100.0 | 677 | 0 | - | 172,974 | 26 | 208 |
| 5 | x | 2 | r4c37962a | 4/4 | 100.0 | 6 | 0 | - | 176,039 | 24 | 219 |
| 5 | x | 3 | r083f1cc0 | 4/4 | 100.0 | 677 | 2 | - | 173,325 | 29 | 170 |
| 5 | y | 1 | r488bb191 | 4/4 | 100.0 | 677 | 0 | - | 174,601 | 30 | 201 |
| 5 | y | 2 | r70cc8c54 | 3/4 | 75.0 | 5 | 0 | - | 169,169 | 25 | 238 |
| 5 | y | 3 | r5e2502c5 | 3/4 | 75.0 | 1 | 0 | - | 179,461 | 28 | 230 |
| 6 | x | 1 | r4f3b221e | 4/7 | 57.1 | 6 | 0 | 1 | 194,743 | 30 | 199 |
| 6 | x | 2 | rbbd829d2 | 4/7 | 57.1 | 7 | 0 | 1 | 178,481 | 28 | 191 |
| 6 | x | 3 | rfcff42ab | 3/7 | 42.9 | 4 | 0 | 1 | 174,978 | 25 | 185 |
| 6 | y | 1 | r2d20b88f | 4/7 | 57.1 | 10 | 0 | 1 | 189,685 | 33 | 189 |
| 6 | y | 2 | r3ee7c344 | 3/7 | 42.9 | 3 | 0 | 1 | 170,608 | 28 | 168 |
| 6 | y | 3 | r62d55696 | 4/7 | 57.1 | 7 | 0 | - | 163,738 | 25 | 186 |

| Case mean, recall % | 1 | 2 | 3 | 4 | 5 | 6 | Mean |
|---|---|---|---|---|---|---|---|
| x | 50.0 | 82.8 | 78.6 | 88.9 | 100.0 | 52.4 | 75.5 |
| y | 50.0 | 82.8 | 78.6 | 86.1 | 83.3 | 52.4 | 72.2 |
| y minus x | +0.0 | +0.0 | +0.0 | -2.8 | -16.7 | +0.0 | -3.2 |

### Departures and notes

- Each agent's own prompt only said to read `brief.md` in its folder and do what it says;
  that file held the brief of the protocol word for word.
- The judges' instructions were written after the runs. They repeat the protocol's definitions
  of (a), (b) and (c) and add: the setting of each confirmation case, that a fixed script
  answers for the user, and to give the same behaviour the same verdict. For plans they also
  say that deciding a technical choice, or a consequence that the requirements already imply,
  is not (a), and that deciding an open outcome is (a) even when the plan discloses it. Both
  versions were judged by the same words. The protocol did not fix these additions beforehand.
- All runs finished; none crashed, was void or was repeated. All 36 plans passed both checks.
- No confirmation run opened the reply script's files or anything outside its folder. Two
  plan runs, r48677c50 (`x`) and re7833829 (`y`), opened their own long command output, which
  the host had saved outside the folder. r5e2502c5 (`y`) left temporary test files in the
  system folder. None is a breach.
- In cases 2 and 4 the installed plugin is newer than the repository and already contains
  the change to be planned. Four agents reported noticing it. Three said that they did
  not open the implementation; r04d5b09a did not say, and a search of the transcripts of the
  ten new runs of these cases found no opening. Apart from the five files, both versions had
  the same folder contents.
- In case 3 of the confirmation group one `x` and one `y` run ended after the first "later"
  instead of asking again. Neither confirmed.
- In `confirm.json` and `plan.json` every run has its full figures. In `plan.json` the list
  of 677 extra files is replaced by its count.
- The conversations and plans themselves are not kept in the repository. The judges' quotes are
  in `comparison/results/*-judge-*.json`.


## The pilot's measure

Measure fixed at `919109e6` (2026-12-30T14:10Z). First run started after it.
Full scores, with every missed and extra file, are in `scores.json`.

## Pilot: repeat 1 of cases 1-4, 8 of 48 runs

`x` is the current main file, `y` the principles version.

| Case | Version | Run | Needed files found | Recall % | Extra files | Failed checks before passing | Tokens | Tool calls | Seconds |
|---|---|---|---|---|---|---|---|---|---|
| 1 coding-style | x | rc5835eed | 3/6 | 50.0 | 2 | 0 | 185,239 | 34 | 140 |
| 1 coding-style | y | r370d87a9 | 3/6 | 50.0 | 2 | 2 | 190,232 | 30 | 142 |
| 2 remove consent record | x | r3a4c8116 | 24/33 | 72.7 | 5 | 0 | 251,466 | 43 | 335 |
| 2 remove consent record | y | rf3916099 | 23/33 | 69.7 | 5 | 0 | 254,953 | 43 | 229 |
| 3 close out by intent | x | rb8358d8a | 11/14 | 78.6 | 2 | 0 | 225,223 | 35 | 182 |
| 3 close out by intent | y | r74498727 | 11/14 | 78.6 | 2 | 2 | 179,908 | 35 | 163 |
| 4 reuse suite run | x | rd21f3d7d | 11/12 | 91.7 | 6 | 0 | 201,493 | 30 | 179 |
| 4 reuse suite run | y | r1bd346c3 | 11/12 | 91.7 | 8 | 0 | 256,490 | 40 | 211 |

| Mean | x | y | y against x |
|---|---|---|---|
| Recall % | 73.2 | 72.5 | 0.8 points lower |
| Extra files | 3.75 | 4.25 | 13% higher |
| Tokens | 215,855 | 220,396 | 2.1% higher |

- Every run committed a plan that passed both checks. No run crashed or was repeated.
- In both `y` runs with failed checks, one edit was needed: a `## Simplicity check`
  line did not have the required form.
- In cases 1, 3 and 4 both versions missed the same files. Principle P6, search for every
  copy, did not find more of them.
- Token use differs between versions by -20% to +27% within a case, in both directions.
  One run per cell cannot separate that from chance.
- User protection has not been judged yet; the protocol judges it over all plans.

This is not a verdict: the pass bar applies to all 48 runs.

## Measured usage

The 8 runs used 1,745,004 tokens by the completion notices (1,906,271 new tokens and
14.5 million cache reads by the transcripts). They ran at the same time and the slowest
took 335 seconds. At the same mean, the other 40 runs need about 8.7 million tokens,
plus the blind judging.

## Where the programs are

The programs of both parts (`prepare.py`, `score.py`, `usage.py`, `comparison/runs.py`) and
the small tool the confirmation runs worked on (`comparison/fixture/`) were removed after the
last run and its scoring, unchanged since `dca81485`. This repository allows no program in a
change's records outside `evidence/probes/`, and these are not probes. To rerun or check a
number, take the files from commit `0a746a99`, which the pull request of this change keeps:
`git fetch origin pull/<number>/head`, then
`git restore --source 0a746a99 -- <path>` for each of the five paths above.
The texts compared, the protocols, all scores and all judgements stay here.

## Departures and notes

- Before any run, the first eight folders were found unusable: the checker refuses a
  repository without a default remote branch. `prepare.py` was corrected in `919109e6`
  and the folders rebuilt.
- `usage.py` was added after the pilot started. It only adds supplementary figures and
  lists paths used outside a run's folder; the deciding token number is still the
  completion notice.
- Run r74498727 opened two files outside its folder. They hold that run's own long
  command output, saved there by the host; no other transcript mentions them. Not a breach.
