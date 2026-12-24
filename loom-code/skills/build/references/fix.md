# Fix a defect

Whatever found the defect, before deciding on, assigning or making any fix the
main agent consults `loom-code:engineering-quality` on `fixing` only, and
follows it. A decision not to fix waives nothing that §3 requires.

The main agent names the defect's class and searches for other instances in the
whole content of every file the change touches
(`git diff --name-only <base>...HEAD`, where `<base>` is the branch base §1
reads) and every surface named by the Acceptance line the finding maps to, and
nowhere else. The hand-off lists every instance, the flagged one included; it
and the fix's commit message state the class, the places searched, and the fix
level (1 Requirements / 2 High-level design / 3 Detailed design and
construction, per `fixing-standard.md`), even for one instance.

Repeat the end-of-Build checks after every fix: commit, re-run the
existing adversarial programs and kept cases, then the complete package suite.
When every program and case still passes after a fix, or fails only for a product
defect, do not dispatch the adversary again.
