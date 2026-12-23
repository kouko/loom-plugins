## Mode: complexity

Judge the smallest resulting system, not the smallest diff or the easiest
implementation. Bias toward deletion.

**Iron law: no change ships without every step below, in order.**

### 1. Does this apply?

Handoffs, not automatic invocations:

- No specific proposal yet: first define one with `loom-design:capture-intent`
  (`loom-code:write-plan` for code-only work).
- Named greenfield proposal: stay and use step 5's substitution.
- Approved refactor needing safe mechanics:
  `domain-teams:code-team/protocols/refactoring.md` when available.
- Structure mandated by an external API: state the constraint; invent no
  impossible alternatives.

### 2. Count

- **Code**: lines, functions, files.
- **Guidance or process** (skill text, requirements, workflows): rules, steps, files.
- **Both**: show each part in its own units, never as one sum. The total is
  smaller when one part's reduction clearly outweighs small growth in the other.

Count generated code separately, but include the hand-maintained schemas,
adapters, tests and configuration the proposal needs, and whatever it requires
elsewhere. Count alternatives equally: no toy version against a
production-ready proposal, no tests on one side only.

### 3. Smallest end state

Starting fresh with only the current requirement, what would you build?

Could fewer functions, files, types, rules, steps or features satisfy it, or
could the feature be deleted or declined?

Existing abstractions and incidental behavior are evidence about today's cost,
not constraints that automatically survive. An alternative that drops required
safety, compatibility or observability is not equivalent. If deletion would
remove user-visible behavior, say so and confirm whether the requirement
includes it; never disguise a scope cut as simplification.

State the smallest alternative even when it differs from the proposal,
concretely enough to compare: surviving responsibilities, and the files,
functions, interfaces, rules or steps that disappear.

Apply the principles that fit; open a full file only when its short form does
not settle the case.

- [Data over abstractions](mindset-data-over-abstractions.md), for a class,
  type or wrapper: prefer plain data and free functions, unless the type
  enforces an invariant, meets a language requirement or guards a boundary.
- [Design is taking apart](mindset-design-is-taking-apart.md), for tangled
  concerns or when unsure: separate what should change independently, only at
  meaningful boundaries.
- [Expensive to add later](mindset-expensive-to-add-later.md), for "we might
  need this later": decline, unless retrofitting costs at least 10 times more,
  the need is a known pattern, and adding it now takes hours, not days.
  If all three clearly hold, build the minimal version.
- [Simplicity versus easy](mindset-simplicity-vs-easy.md), for a familiar
  option: prefer what keeps concerns separate; if you choose the easy
  one, name the trade-off.

### 4. What can be deleted

Find the maximum safe removal to bundle with this change: what exists only
because of the replaced component, and compatibility layers, duplicate paths,
functions, files, caller-side checks, configuration switches, documentation
branches, fixtures and adapters the change makes obsolete.

- Deletion must be real and in the proposal, not promised for an unspecified
  later cleanup. Check consumers before claiming it.
- Moving code to another package or dependency is not deletion unless you name
  the transferred operational and maintenance cost.
- If a migration needs two paths for a bounded period, name the removal
  condition and compare transitional and final states. A permanent duplicate
  path counts against the end state.

### 5. Total

Compare before and after, including step 4's deletions. Smaller is a strong
signal in favor.

Growth is never a silent PROCEED: name the benefit, its approximate cost
("compile-time exhaustiveness costs about 30 lines"), and what a smaller
alternative would lose. Organization, flexibility, separation, patterns and
type safety do not automatically justify growth; security checks, explicit
failure handling, accessibility and compatibility may.

**Greenfield**: ask instead, *what is the smallest version that ships this
feature, and is "0 lines = decline to build" on the table?*

### 6. Reasons

Revisit earlier steps when the reasoning relies on:

- "Keep what exists" or "the diff is clean": neither justifies the end state.
- "We might need it": apply Expensive to add later.
- "It is cleaner, more flexible, standard": name the concrete benefit and its
  cost in step 2's units.
- "We can refactor later": later does not erase today's added complexity.

### 7. Verdict

Emit exactly one, from every step, not the count alone:

- **PROCEED**: the total is smaller, the end state adequately justified, and no
  required property lost.
- **PROCEED-WITH-CAVEAT**: the total is unchanged, or modestly larger with an
  explicit benefit and tested alternatives; name the trade-off and its
  approximate cost. A slightly smaller variant alone does not rule this out.
- **RESHAPE**: the goal is valid but the form is not: growth is unjustified, or
  a clearly smaller form delivers the same outcome. Propose step 3's
  alternative.
- **REJECT**: the addition lacks enough end-state value to pursue now; redirect
  to deletion or step 3's alternative.

### 8. Response

1. **Smallest end state**
2. **Deletions**, or "none" as evidence; separate those verified in
   the repository from candidates needing consumer checks.
3. **Total**: before/after estimates or the greenfield substitution; a table of
   current, proposed, smallest alternative and net change is often enough.
4. **Reasons** that failed step 6.
5. **Verdict**, with the trade-off whenever the total grows.

A conclusion-only caller gets the verdict word, the smaller alternative, and
any trade-off with its cost. Keep it proportionate, not a design document.
