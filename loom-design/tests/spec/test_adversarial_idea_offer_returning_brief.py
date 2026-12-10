# concern: re-entry loop - a request that carries a finished try-out brief is re-offered the try-out
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
INTERVIEW = ROOT / "loom-design/skills/capture-intent/references/interview.md"
AFFIRMATIVE = re.compile(r"\b(carries|carry|returns?|brings?|goes|go|proceeds?|starts?|skips?|continues?|drafts?)\b", re.I)
NEGATION = re.compile(r"\b(not|no|never|without|n't)\b|n't", re.I)


def _new_idea_section(text):
    return text.split("## New idea", 1)[1].split("\n## ", 1)[0]


def _affirms_returning_brief(section):
    for sentence in re.split(r"(?<=[.;])\s+", " ".join(section.split())):
        match = re.search(r"\bbrief\b", sentence, re.I)
        if match and AFFIRMATIVE.search(sentence[: match.start()]) and not NEGATION.search(sentence):
            return True
    return False


def test_affirms_returning_brief_synthetic_affirmative_accepted():
    """An affirmative sentence about a returning brief is recognised."""
    assert _affirms_returning_brief("A request that already carries a try-out brief goes straight to drafting.")


def test_affirms_returning_brief_synthetic_negated_rejected():
    """A negated sentence about the brief is not accepted as the exemption."""
    assert not _affirms_returning_brief("A request that carries a try-out brief does not skip the offer.")


def test_new_idea_offer_returning_brief_skips_offer():
    """The New idea offer must exempt a request that returns with a try-out brief, else intake loops."""
    assert _affirms_returning_brief(_new_idea_section(INTERVIEW.read_text(encoding="utf-8")))
