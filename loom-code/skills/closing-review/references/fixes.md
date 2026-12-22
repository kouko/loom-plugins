# Return findings to Build

Before any fix begins, the main agent lists together every fatal or important
finding that the reviewers and independent acceptance testing returned on the
content the reviewers just read, the committed acceptance test report included.
Findings that share a defect class, named in words from the findings
themselves, go to Build as one hand-off naming every instance; other findings
go as separate hand-offs. All go in the same fix round, before the reviewers
resume.
