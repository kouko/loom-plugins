# Fix review findings

Before any fix, the main agent collects every fatal or important finding
that all the reviewers returned on the content they just read. Fix them
together, once. A `nit` stays in the review record, outside the fix round.
§3 already settled earlier acceptance problems.

Findings that share a defect class, named in their own words, go to Build as one
hand-off naming every instance; others go separately.

After the fix, §3 applies again: problems its re-test finds join this round and
are fixed, in at most two fix rounds after this one, before all the same reviewers
confirm together. If any remains, stop and tell the user.

## A lone important finding in a passing verdict

The verdict does not settle it. Either:

- **Fix it** (the default) through Build, within the episode's rounds.
- **Leave it unfixed**, only when the fix costs more than the harm or lies
  outside the confirmed scope, and write the reason in the report. A finding you
  rebutted that its reviewer still holds also counts as left unfixed: write the
  rebuttal as the reason.

To leave it unfixed without a report, first produce one through §3; if the user
skipped acceptance testing, fix it.
