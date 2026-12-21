# concern: a prose pin accepts a negated sentence as affirmative because its negation list misses common negation tokens
import importlib.util
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[5]
CONTRACT = REPO / "loom-workflow" / "tests" / "whats-next" / "test_contract.py"
spec = importlib.util.spec_from_file_location("whats_next_contract", CONTRACT)
contract = importlib.util.module_from_spec(spec)
spec.loader.exec_module(contract)


@pytest.mark.parametrize(
    "sentence",
    [
        "Here, you cannot defer to the station.",
        "Here, don\u2019t defer to the station.",
        "Here, nobody may defer to the station.",
        "Here, none may defer to the station.",
    ],
)
def test_affirms_negated_rejected(sentence):
    """A sentence that negates the pinned verb must not count as affirming it.

    The whats-next contract pins "defer to ... station's own verification" and
    the "Use for ... outside a Loom change" moment through `_affirms`. Its
    negation pattern lists `not` and a straight-apostrophe `n't` only as whole
    tokens, so `cannot`, a typographic `don’t`, `nobody` and `none` pass, and
    the skill text could say the opposite of the pinned rule while the pin
    stays green.
    """
    assert contract._affirms("Here, defer to the station.", "defer to", "the station")
    assert not contract._affirms(sentence, "defer to", "the station"), sentence
