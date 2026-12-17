# Fix a defect

Before any fix is handed to an implementer or made by the main agent itself,
whatever found the defect (the adversary, acceptance testing, a reviewer or a
failing check), the main agent names the defect's class and searches the whole
content of every file the change touches
(`git diff --name-only <base>...HEAD`, where `<base>` is the branch base §1
reads) for other instances of it, together with every surface named by the
Acceptance line the finding maps to, when it maps to one. The search is
bounded by those files and those surfaces. The fix
hand-off lists every instance found, the flagged one included, and the
hand-off and the fix's commit message each state the class and the places
searched, even when the flagged instance is the only one found.

Repeat the end-of-Build checks after every fix: commit, run the complete package
suite through `package-tests <change-id>` and re-run the existing adversarial programs. After a fix where every
adversarial program still passes, or fails only for a product defect, do not
dispatch the adversary again.
