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

Repeat the end-of-Build checks after every fix, in this order: commit, re-run the
existing adversarial programs and kept cases until they pass, attack the fix when
the next section requires it, then run the complete package suite.

## Attack an important fix

Dispatch the `loom-code:adversary` agent fresh-context again, to attack only that fix,
when the fix closes a finding rated `important` or `fatal`, whoever reported it, or
a failed check that exposed an equally serious product defect, and the fix changes
executed code or rules that agents follow. Skip the attack when the fix changes only
tests, records, version files or general descriptive text. The user's
`adversarial` skip waives it.

Attack once per fix round, covering all of the round's fixes together. A fix round is
every fix for the findings returned together, plus any fix for what the attack on
them finds. When that attack finds another important problem, fix it and re-run
the programs and cases, but do not dispatch again in that round. A dispatch that
the recovery procedure requires is separate from this limit.

Give the adversary the integration step 2 inputs, the fix's commit range and
the defect it fixed.
