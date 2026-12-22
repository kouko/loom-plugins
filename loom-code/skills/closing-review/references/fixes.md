# Return findings to Build

Before any fix begins, the main agent collects into one list every fatal or
important finding that the reviewers and independent acceptance testing
returned on the content the reviewers just read, including the committed
acceptance test report. Findings that share a defect class, named in words
taken from the findings themselves, go to Build as one hand-off that names
every one of their instances; findings of different classes go as separate
hand-offs. All of them go in the same fix round, before the reviewers resume.
