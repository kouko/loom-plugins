# Recover missing items or outdated programs

<!-- gate: build.absence-recovery -->
## Absent item

Keep the stations this run has entered as
a list in entry order, in the active task context and not in a committed
ledger, and name that list in the handoff and in either stop below. A second
entry to a station is the last one allowed; a third entry to any station is a
recovery that has failed, and it stops and reports under the rule below rather
than routing on. The run enters no station more than twice, a count that
tracks only entries made to resolve an absent item under this rule and is
never incremented by ordinary review rounds or their fixes.

Stop and ask when producing an absent item needs a decision point the user
has not answered for this change, naming the station sequence entered so
far. When the user has answered it, including a
general delegation such as "you decide", proceed and record the choice as
user-decided. This governs only whether the run asks again; a user-requested
skip follows the plain-words rule at entry.

Stop when the attempt to produce an absent item fails. Report which item is
absent, what was attempted, and where it failed. Also report the station
sequence entered so far. Do not attempt that item a
second time and do not hand the change on to another station.

Build enters the end-of-Build checks on absence as well as after a fix: when
Build is entered with every planned task already committed and an item Build
owes is absent, it runs the integration procedure from step 1 to produce that item. Absence
is a distinct antecedent from a failing check; an item that exists and fails is
a failure and is fixed under §2. Read `<loom-code>/contract/manifest.yaml`
(`stations[].produces` and `actions[].owner`) to decide whether an absent item
is Build's to produce; this file keeps no second copy of that mapping. This
lookup covers only an item this rule names: the adversarial programs, the
acceptance test report or the attestation. Absence
dispatches the adversary only when the change has no adversarial program, no
reused test and no recorded no-program outcome. A test that received a case is a
reused test even if its `concern:` line is older than the change. Programs and
tests that exist are re-run, never re-dispatched, exactly as after a fix.

## Failure after a scope change or trunk sync

Build dispatches the `loom-code:adversary` agent fresh-context again when a fix or
a trunk sync widens or changes what the change covers, and an adversarial program
or kept case fails or cannot run for that reason, not for a product defect it
correctly caught. The adversary updates only its own programs and cases.
One that still passes keeps its content.
Build decides which reason applies from the failure and widened scope, and
fixes a product defect in the product under §2. Give the adversary the
integration step 2 inputs plus the widened changed paths, or the trunk paths the
sync brought in, and the failing output. Build then repeats the end-of-Build
checks.

The task that makes a defect impossible, not merely handled, removes this
change's program or case for it. If a test file this change added then holds no
case, its `concern:` line goes too, or the checker still counts it as a program.
The hand-off gives the reason, as the no-program outcome when no case is left.

<!-- /gate -->
