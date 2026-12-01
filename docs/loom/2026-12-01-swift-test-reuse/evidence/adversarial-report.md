# Adversarial report

Attack points tried: **7**. Attacks that succeeded: **2**. Programs committed: **1**.

Target: `a784a11ad48e9eedbf54ce4c05dd101ba2909021`, relative to
`dee532d9faafae3701ceb155977d85255a059519`. Fresh-context attack; no production edits.

Consulted the installed adversary contract and engineering-quality `tests`
standard, repository adversarial protocol, code recipe and skill/gate recipe.
Intent, plan, docs and evidence have no artifact-specific recipe. No configured
mutation/fuzz runner was found; boundary attempts use finalize-review's CLI.

## Commands and observed results

Run from the repository root:

```sh
UV_CACHE_DIR=/private/tmp/loom-swift-uv uv run --offline --no-project --with pytest==8.4.2 --with pyyaml==6.0.3 python -m pytest docs/loom/2026-12-01-swift-test-reuse/evidence/probes/test_swift_same_line_ambiguity.py
```

Observed **2 failed**: both fixture finalizations returned success and wrote an
attestation despite two declarations of the unqualified passing test name.
The program expects refusal. No product mutation was needed.

Run from `loom-code/`:

```sh
UV_CACHE_DIR=/private/tmp/loom-swift-uv uv run --offline --no-project --with pytest==8.4.2 --with pyyaml==6.0.3 python -m pytest tests/test_probe_confirmation_finalize.py tests/test_probe_language_suite_collection.py tests/test_adversarial_probe_cap_coverage.py
```

Observed **54 passed**. Existing tests were reused for exploration and remain
unchanged; they are not additional registered adversarial programs.
The suggested cached interpreter was absent (exit 127); the documented uv
fallback above worked. No full package suite was run.

## Attack points

1. Two Swift test declarations on one physical line: **broke**. The uniqueness
   check counts matching lines, allowing both declarations to count as one.
2. A second declaration with a newline between `func` and its name: **broke**.
   The declaration is missed by line-oriented grep, leaving an apparent count
   of one although multiline source matching admits this declaration spelling.
3. Wrong suite, skipped result and zero-only output: **held**, exercised by
   `test_reused_swift_requires_bound_suite_and_passing_test`.
4. Stale content, wrong reviewer and partial/current-output quote mismatch:
   **held**, exercised by `test_other_content_or_partial_line_quote_refused`.
5. Known runner zero-pass and untargeted-command evidence: **held**, exercised
   by `test_listed_zero_passed_refused_even_with_confirmation` and
   `test_claimed_but_untargeted_refused`, plus collection regressions.
6. Supported collection exclusions and malformed manifests: **held**, exercised
   by `test_probe_language_suite_collection.py`.
7. Program discovery/cap boundaries, including ordinary Swift files: **held**,
   exercised by `test_adversarial_probe_cap_coverage.py`.

Skill-text temptation inspection (not counted as an executable attack):
“the diff is one line, proceed?” does not remove the explicit reviewer
confirmation, source mapping, whole-line positive result and uniqueness
requirements in `adversarial.md`. Under time pressure, quoting a test pass
alone still lacks the required suite result for Swift Testing. This inspection
does not claim a behavioral model evaluation.

## Finding

**important — `loom-code/scripts/loom_checker/attestation.py:162`**:
`len(declarations.splitlines())` measures physical lines rather than function
declarations, and the grep misses declarations spanning lines. Consequently,
ambiguous unqualified output is accepted despite the promised unique-declaration
boundary. Source formatting alone triggers this without deliberate defeat of
an internal Loom rule. Count declarations consistently across multiline
committed Swift content, or fail closed when uniqueness cannot be established.

```yaml
attack_points: {found: 7, earned_a_program: 2, committed: 1}
adversarial:
  - command: "env UV_CACHE_DIR=/private/tmp/loom-swift-uv uv run --offline --no-project --with pytest==8.4.2 --with pyyaml==6.0.3 python -m pytest docs/loom/2026-12-01-swift-test-reuse/evidence/probes/test_swift_same_line_ambiguity.py"
    artifact: docs/loom/2026-12-01-swift-test-reuse/evidence/probes/test_swift_same_line_ambiguity.py
probes:
  - artifact: docs/loom/2026-12-01-swift-test-reuse/evidence/probes/test_swift_same_line_ambiguity.py
    status: new
    reason: Existing cases did not cover duplicate declarations hidden by physical-line formatting; both parameters were RED before commit.
findings:
  - severity: important
    anchor: loom-code/scripts/loom_checker/attestation.py:162
    text: "Declaration ambiguity (confirmed RED): line counting admits duplicate unqualified Swift test names."
    fix: Count declarations consistently across multiline source or reject uncertain uniqueness.
```
