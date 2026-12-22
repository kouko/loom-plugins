# Fix a defect

Whatever found the defect, before deciding on, assigning or making any fix the
main agent loads `loom-code:engineering-quality` for standards consultation on
`fixing` only, and follows it. A decision not to fix never waives a check or
finding that §3 requires to be closed.

The main agent then names the defect's class and searches for other instances
in the whole content of every file the change touches
(`git diff --name-only <base>...HEAD`, where `<base>` is the branch base §1
reads) and every surface named by the Acceptance line the finding maps to, and
nowhere else. The hand-off lists every instance found, the flagged one
included. The hand-off and the fix's commit message each state the class and
the places searched, even when there is only one instance.

Repeat the end-of-Build checks after every fix: commit, re-run the
existing adversarial programs, then the complete package suite. After a fix where every
adversarial program still passes, or fails only for a product defect, do not
dispatch the adversary again.
