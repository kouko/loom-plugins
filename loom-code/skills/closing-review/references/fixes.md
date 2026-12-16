# Return findings to Build

Before any fix begins, the main agent collects every fatal or important
finding that the reviewers and independent acceptance testing returned on the
content the reviewers just read, including the committed acceptance test
report, into one list. Every fix starts from that
whole list. Findings that share a defect class, named in words taken from the
findings themselves, go to Build as one hand-off that names every one of their
instances; findings of different classes go as separate hand-offs. Every
hand-off from the list goes to Build in the same fix round, before the
reviewers resume. A verdict label such as `NEEDS_REVISION` names no class.

Build scopes each fix to its defect's whole class before an implementer or
the main agent makes it.
