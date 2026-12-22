# concern: a shortened deletion rule that orders removal of an existing repository test
"""The graduation rule deletes programs that caught no defect.

When every attack is survived, `adversarial.md` makes an existing repository
test "this change's program", and that test caught no defect either. The rule
must therefore keep it out of the deletion it orders.
"""
import re
import sys
from pathlib import Path

ROOT = next(p for p in Path(__file__).resolve().parents if (p / "loom-code/skills").is_dir())
sys.path.insert(0, str(ROOT / "loom-code/scripts"))

from prose_pin import flat_prose, has_negation, split_sentences  # noqa: E402

RULE = ROOT / "loom-code/skills/closing-review/references/graduation.md"
KEPT = re.compile(r"\b(?:keep|leave|stays?|remains?)\b.*\brepository tests?\b"
                  r"|\brepository tests?\b.*\b(?:stays?|remains?|is kept|are kept)\b", re.I)
STORE_ONLY = re.compile(r"\bdeletes?\b.*\bonly\b.*(?:evidence/probes/|\bstore\b)", re.I)
CLOSED_CASES = re.compile(r"\breached in two cases and no others\b", re.I)


def spares_named_test(text: str) -> bool:
    """A sentence keeps the repository test, or bounds what is deleted."""
    return any(CLOSED_CASES.search(s)
               or ((KEPT.search(s) or STORE_ONLY.search(s)) and not has_negation(s))
               for s in split_sentences(text))


def test_graduation_named_repository_test_is_spared() -> None:
    """A repository test named as this change's program survives the deletion rule."""
    assert spares_named_test(flat_prose(RULE)), (
        "graduation.md deletes any program not shown catching a defect, which "
        "includes an existing repository test named as this change's program")


def test_matcher_synthetic_examples_separated() -> None:
    """Affirmative wordings pass; a negated or unbounded one is rejected."""
    assert spares_named_test("An existing repository test named as the program stays in place.")
    assert spares_named_test("Delete only programs in the change's store.")
    assert not spares_named_test("An existing repository test never stays in place.")
    assert not spares_named_test("Delete any program that caught nothing.")
