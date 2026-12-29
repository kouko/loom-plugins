# Return findings to Build

Fix the findings of one round together, once. Before any fix begins, the main
agent collects every fatal or important finding that all the reviewers and
independent acceptance testing returned on the content the reviewers just read,
the committed acceptance test report included. A `nit` stays in the review
record, outside the fix round.

Findings that share a defect class, named in words from the findings
themselves, go to Build as one hand-off naming every instance; other findings
go as separate hand-offs. All go in the same fix round, before the reviewers
resume; then all the same reviewers confirm at the same time.

## A lone important finding in a passing verdict

A passing verdict does not settle its important finding. Take one of two ways:

- **Fix it** through Build, within the episode's rounds. This is the default.
- **Leave it unfixed and write the reason** in the acceptance test report. Do
  this only when the fix would cost more than the harm, lies outside the
  confirmed scope, or you rebutted the finding and its reviewer still holds it.
  A finding you rebutted that its reviewer still holds counts as left unfixed:
  write the rebuttal as the reason in the report and give the same text as
  `unfixed`. Writing the reason is a publication-only edit, so it needs no new
  round.

When the checker's narrow-change rule left the change without a report, the
second way first needs §3's acceptance testing to produce one; when the user
skipped acceptance testing, no report can hold a reason, so fix the finding.
