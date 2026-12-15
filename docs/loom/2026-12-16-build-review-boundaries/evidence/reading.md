# Reading the Build and Closing Review procedures

Both entry files shrank. The smaller change in total reading reflects
the procedures still needed to execute the work. Counts are whitespace
words (`str.split()`), including Markdown and front matter, at
`767da12e3` and the candidate `HEAD`. They estimate required reading for the
selected paths. They do not measure host tokens or actual file opens.

| File or path | Coordinator before | After | Including roles before | After |
|---|---:|---:|---:|---:|
| Build entry alone | 1911 | 1065 | — | — |
| Closing Review entry alone | 4058 | 1234 | — | — |
| Build normal | 7186 | 6814 | 16860 | 16502 |
| Build recovery | 4975 | 3458 | 9804 | 8301 |
| Review normal | 10562 | 9124 | 20244 | 18806 |
| Review recovery | 10562 | 9525 | 20244 | 19207 |
| Review with a graduated pytest program | 10562 | 10121 | 20244 | 19803 |

Each row starts cold on Codex. Count each selected guide in full once per
reader, including the dispatch profile and Review's CLI results guide.
Count the legacy Build recovery link at its explicit granularity (Review
§2). If the reader already knows exactly where the limits are, reading
only those paragraphs reduces the old coordinator figure to 3735.
No other host mappings, outside vendor, native results, failures or skips
are selected. Exclude project inputs, schema lookups, executable sources,
tool outputs and downstream stations. These rows are independent. Adding
them would charge a continuing coordinator twice for shared reading.

- Normal Build implements one code task with one implementer. Both read
  the full engineering baseline and dependencies. Recovery enters with
  tasks committed and a missing adversarial program, with no new task.
  The coordinator goes directly to Build §3 in this case, so neither
  the implementation procedure nor its baseline consultation applies.
  Both dispatch one adversary reading the protocol, code recipe and tests
  standard. In this example no new case earns a program.
- Review needs independent acceptance and completes one round. Recovery
  starts with a missing required report and completes the same work.
  Both have a justified no-program outcome. The last row instead starts
  with a passing, already graduated pytest program and includes the new
  graduation and text evidence guides. The old station's Swift or unknown
  runner lookup is inapplicable to pytest.
- Review's coordinator reads the report format and lenses in both
  revisions. The role column adds one acceptance tester and one code
  reviewer with their own report format or lenses and the reviewer's
  quality consultation. This fixes the sample size for comparison,
  independent of the checker floor on this branch. All role totals
  include each selected agent contract.

No scenario total increased. The Review recovery surcharge went from
zero to 401 words relative to normal, and its pytest surcharge went
from zero to 997. Those instructions used to be inline or conditional
on another runner. The adversary's reading grew 14 words (4829 to 4843).
No claim covers other paths or repeated dispatches.

Run from the candidate repository root with Python 3 and the base commit
available. HEAD selects the checked-out candidate even after a squash.
The first column printed per scenario covers the coordinator, the second
includes roles.

```python
from subprocess import check_output

for ref in ("767da12e3", "HEAD"):
    old = ref == "767da12e3"
    def read(path):
        return check_output(["git", "show", f"{ref}:loom-code/{path}.md"], text=True)
    def words(*paths):
        return sum(len(read(p).split()) for p in paths)
    def guides(root, names):
        return words(*(f"{root}references/{n}" for n in names.split()))

    b, r, q = ("skills/" + name + "/" for name in
               ("build", "closing-review", "engineering-quality"))
    build, review = words(b+"SKILL"), words(r+"SKILL")
    print(ref, "entries", build, review)
    profile = guides("" if old else b, "dispatch-profile")
    checks = guides("" if old else r, "dispatch-profile cli-results")
    quality = words(q+"SKILL") + guides(q,
        "engineering-baseline tests-standard docs-standard code-design-standard")
    attack = (words("agents/adversary", q+"SKILL") + guides(q, "tests-standard")
              + guides(r if old else b, "adversarial adversarial-code"))
    normal = build + profile + (0 if old else guides(b, "implementation integration"))
    if old:
        entry = read(r+"SKILL")
        section = entry[entry.index("## 2. Compute"):entry.index("## 3. Run")]
        recovery = build + profile + len(section.split())
        limits = section[section.index("Keep the stations"):section.index("<!-- /gate -->")]
        print("Build recovery, limits only", build + profile + len(limits.split()))
    else:
        recovery = build + profile + guides(b, "recovery integration")
    normal += quality
    print("Build normal", normal, normal+quality+words("agents/implementer")+attack)
    print("Build recovery", recovery, recovery+attack)
    review += checks + guides(r, "acceptance-test-report lenses")
    if not old:
        review += guides(r, "acceptance convergence reviewer-dispatch finalization")
    packet = (words("agents/acceptance-tester", "agents/reviewer") + quality
              + guides(r, "acceptance-test-report lenses"))
    for route, extra in (("normal", ""), ("recovery", "absence-recovery"),
                         ("pytest", "graduation probe-evidence")):
        count = review + (0 if old else guides(r, extra))
        print("Review", route, count, count+packet)
```
