# Trial record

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

## Departures and notes

- Before any run, the first eight folders were found unusable: the checker refuses a
  repository without a default remote branch. `prepare.py` was corrected in `919109e6`
  and the folders rebuilt.
- `usage.py` was added after the pilot started. It only adds supplementary figures and
  lists paths used outside a run's folder; the deciding token number is still the
  completion notice.
- Run r74498727 opened two files outside its folder. They hold that run's own long
  command output, saved there by the host; no other transcript mentions them. Not a breach.
