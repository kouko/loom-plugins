"""The tests standard is the one text writer and judge read for test rules.

`loom-code/skills/engineering-quality/references/tests-standard.md` holds every test-writing rule;
engineering-baseline.md and the closing-review `tests` lens row point to it
instead of restating it. Every rule sentence and reader pointer is pinned
whole, so a negation added to one fails its pin.
"""
from __future__ import annotations

from pathlib import Path

from prose_pin import flat_prose, pins_exact_sentence, rule_prose

REPO = Path(__file__).resolve().parents[2]
STANDARD = REPO / "loom-code/skills/engineering-quality/references/tests-standard.md"
BASELINE = REPO / "loom-code/skills/engineering-quality/references/engineering-baseline.md"
BACKFILL = BASELINE.with_name("backfill-rules.md")
LENSES = REPO / "loom-code/skills/closing-review/references/lenses.md"

# One literal per moved or added rule; each lives in the standard only.
MOVED_RULES = (
    "**Tests verify intent.** A test that cannot fail for the behaviour it names is a finding",
    "one restating a constant or the implementation",
    "a mock or stub replacing the very seam it claims to cover",
    "entry is what other modules call, never whatever its tests call",
    "A new or changed test that calls an internal (non-entry) function is a finding",
    "A test through the entry is never asked to add internal tests",
    "requires an affirmative verb before the pinned literal",
    "computed the same way the code computes it",
    "verifying through a side channel instead of the public interface",
    "what distinct defect, input, state, environment or oracle is new",
    "the retained case detects the old defect",
    "distinct boundary, integration and environment coverage",
    "A test of a test is a finding",
    "adds at most one test, extending an existing test first",
    "must confirm, before counting it as evidence, that the mutation landed",
    "must lie in the code, fixture or text the test covers",
    "and that the unmutated version passes",
    "hardcoding mutable totals, unique-match counts, or single historical exceptions is a finding",
    "Locking a full-text hash of a growing dataset in a unit test is a finding",
    "A test coupled to ambient context",
)
# Every rule sentence, pinned whole: a count-only pin lets "is a finding"
# flip to "is not a finding" unseen.
RULE_SENTENCES = (
    "**Tests verify intent.** A test that cannot fail for the behaviour it names is a finding — one restating a constant or the "
    "implementation, one reading source text to assert code structure (prose-pin tests that meet §5 of "
    "this file excepted), or a mock or stub replacing the very seam it claims to cover.",
    "A tautological assertion is a finding: its expected value is computed the same way the code "
    "computes it, so it passes by construction.",
    "Expected values must come from an independent source: a known-good literal, a worked example done "
    "by hand, or the spec.",
    "A test coupled to the implementation is a finding: one mocking an internal collaborator, one "
    "testing a private method, or one verifying through a side channel instead of the public interface.",
    "The tell: a behaviour-preserving refactor breaks the test.",
    "A module's entry is what other modules call, never whatever its tests call.",
    "A task adding or changing a function's behaviour whose plan Files line marks no entry is a finding.",
    "A new or changed test that calls an internal (non-entry) function is a finding when that behaviour "
    "is reachable from the module's entry, whether or not entry tests already cover it.",
    "The fix moves the test to the entry, or deletes it when an entry test already covers that behaviour.",
    "A test through the entry is never asked to add internal tests.",
    "Logic the entry cannot reach that became its own module with its own entry, tested at that entry, is not a finding.",
    "A test that pins a sentence of prose requires an affirmative verb before the pinned literal, "
    "rejects any negation token in that same sentence, and carries synthetic self-tests validating one "
    "affirmative example and one rejected negated example.",
    "Compare tests for touched behaviour with existing cases: what distinct defect, input, state, "
    "environment or oracle is new? Ordinary consolidation or deletion requires evidence the retained "
    "case detects the old defect, not shared lines, text similarity or counts.",
    "Preserve distinct boundary, integration and environment coverage.",
    "Unnecessary helpers and harnesses are findings.",
    "A test of a test is a finding, except the synthetic self-tests §5 requires.",
    "The fix for any finding adds at most one test, extending an existing test first.",
    "Logic tests use small fixed fixtures for exact outputs (the known-good literals in §2).",
    "Tests over growing real datasets assert invariants or properties (such as referential "
    "integrity, containment, or preventing unintended deletion), and hardcoding mutable totals, "
    "unique-match counts, or single historical exceptions is a finding.",
    "Snapshot tests lock small, stable contracts with volatile fields stripped.",
    "Locking a full-text hash of a growing dataset in a unit test is a finding.",
    "A test coupled to ambient context — real system clocks, time zones, local paths, "
    "unisolated network, or shared mutable state across tests — is a finding.",
    "Inject or isolate ambient context instead.",
)
# The mutation rule's sentences, pinned in §1, the section every pointer names.
SECTION_1_SENTENCES = (
    "Whoever forces a RED by deliberately mutating code, a fixture or text must confirm, before counting "
    "it as evidence, that the mutation landed — a non-empty diff against the pristine copy, or the edit "
    "anchor matched exactly once — and that the unmutated version passes.",
    "An unconfirmed RED is not evidence.",
    "The diff or the matched anchor must lie in the code, fixture or text the test covers, and a matched "
    "anchor counts only once the edit was applied there and the text changed.",
    "A mutation tool that applies and checks its own mutants has already confirmed they landed, "
    "and its run on the unmutated code must still pass.",
)
# Readers of the mutation rule point to it; each pointer is pinned whole.
MUTATION_POINTERS = {
    BASELINE: "That failure is evidence once it meets the mutation rule in [`tests-standard.md`](tests-standard.md) §1.",
    BACKFILL: "The mutation rule in [`tests-standard.md`](tests-standard.md) §1 decides when that failure counts.",
}
ADVERSARIAL = REPO / "loom-code/skills/build/references/adversarial.md"
BASELINE_POINTER = (
    "**Test rules live in [`tests-standard.md`](tests-standard.md), prose-pin rules in its §5.** Read it before writing a test."
)
LENS_POINTER = (
    "every rule in the consulted `tests` standard — tests that cannot fail for the behaviour "
    "they name, tautological assertions, tests coupled to the implementation, module entry versus "
    "internal-function tests, prose-pin tests, new tests against existing cases, "
    "tests coupled to mutable data or ambient context — is judged here, and a breach of it is a finding;"
)


def test_standard_exists_and_lens_row_cites_it() -> None:
    """A1: the standard exists; the lens `tests` row cites the consulted topic."""
    assert STANDARD.is_file()
    tests_row = next(l for l in LENSES.read_text(encoding="utf-8").splitlines() if l.startswith("| tests |"))
    assert LENS_POINTER in tests_row


def test_moved_rules_stated_once_in_standard_only() -> None:
    """A2/A9: each rule is present once in the standard and absent from baseline, lenses and adversarial."""
    standard = flat_prose(STANDARD)
    baseline, lenses, adversarial = flat_prose(BASELINE), flat_prose(LENSES), flat_prose(ADVERSARIAL)
    for rule in MOVED_RULES:
        assert standard.count(rule) == 1, rule
        assert rule not in baseline, f"restated in baseline: {rule}"
        assert rule not in lenses, f"restated in lenses: {rule}"
        assert rule not in adversarial, f"restated in adversarial: {rule}"
    sentences = rule_prose(STANDARD)
    for sentence in RULE_SENTENCES:
        assert pins_exact_sentence(sentences, sentence), sentence
    raw = STANDARD.read_text(encoding="utf-8")
    section_1 = " ".join(raw.split("\n## 2.")[0].split("\n## 1.")[1].split("\n", 1)[1].split())
    for sentence in SECTION_1_SENTENCES:
        assert pins_exact_sentence(section_1, sentence), sentence
    assert pins_exact_sentence(rule_prose(BASELINE), BASELINE_POINTER)
    for reader, pointer in MUTATION_POINTERS.items():
        assert pins_exact_sentence(rule_prose(reader), pointer), pointer


def test_red_green_refactor_loop_unchanged() -> None:
    """A9 boundary: the baseline keeps the red → green → refactor loop, in work order."""
    baseline = flat_prose(BASELINE)
    headings = [l for l in BASELINE.read_text(encoding="utf-8").splitlines() if l.startswith("## ")]
    assert headings == ["## 1. Before starting", "## 2. Write the test", "## 3. Write the code",
                        "## 4. Refactor", "## 5. On a failure", "## 6. Report"]
    loop = [baseline.index(step) for step in ("**RED** — ", "**GREEN** — ", "**REFACTOR** — ")]
    assert loop == sorted(loop)
    assert (
        "**REFACTOR** — with every test green, improve the internal structure without "
        "changing behaviour."
    ) in baseline
