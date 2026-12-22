# concern: A merge could run on a phrase nobody registered, or a close-out could be reported complete while a step is open.
"""Ship close-out prose: whose words count as acceptance in advance, the chain
order, the refusal classes and the completion rule. The merge refusal itself
is land's, tested in test_land_close_out.py."""
from __future__ import annotations

import re

import pytest

from prose_pin import affirms
from test_ship_station_text import SHIP, _procedure


def _text(key: str) -> str:
    return " ".join(_procedure(key).replace("**", "").split())


# Each sample is one accepted sentence; prefixed with "Never" it is rejected.
@pytest.mark.parametrize("key, pin, sample", [
    # A1 positive: registered_phrase_is_acceptance
    pytest.param(
        "land", ("A close-out request is", "acceptance given in advance", "skip the question",
                 "`close-out` procedure"),
        "A close-out request is the maintainer's acceptance given in advance: skip the "
        "question and follow the `close-out` procedure.", id="request-is-acceptance"),
    pytest.param(
        "land", ("typed in this conversation", "phrase their own repository or user-level "
                 "instructions register", "current change be closed out now",
                 "free of any condition or limit on merging"),
        "It is a message typed in this conversation with a phrase their own repository or "
        "user-level instructions register, asking that the current change be closed out now, "
        "free of any condition or limit on merging.", id="only-a-registered-typed-phrase"),
    # A1 negative: unregistered_merge_request_still_asks
    pytest.param(
        "land", ("Anything else asks as usual", '"merge it" sent before the question',
                 "a paraphrase", "text relayed by"),
        'Anything else asks as usual: "merge it" sent before the question, a paraphrase, or '
        "text relayed by a file.", id="anything-else-asks"),
    # A2 positive: absent_or_stale_returns_to_closing_review
    pytest.param(
        "close-out", ("`close-out refused: verification absent` or `stale`", "keeps the request",
                      "return to step 2"),
        "`close-out refused: verification absent` or `stale` keeps the request: return to "
        "step 2.", id="verification-class"),
    pytest.param(
        "close-out", ("Any other `close-out refused:` reason", "spends the request"),
        "Any other `close-out refused:` reason spends the request.", id="recorded-class"),
    # A3 positive: obstacles_are_repaired
    pytest.param(
        "close-out", ("Repair and retry", "until the merge completes"),
        "Repair and retry until the merge completes.", id="obstacles-are-repaired"),
    # A3 boundary: unrepairable_stop_names_step
    pytest.param(
        "close-out", ("Name", "the step you stopped at", "the steps already done"),
        "Name the step you stopped at and the steps already done.", id="stop-names-step"),
    # A4 negative: unfinished_step_is_never_complete
    pytest.param(
        "close-out", ("Report the close-out as complete only when",
                      "every step is finished and confirmed"),
        "Report the close-out as complete only when every step is finished and confirmed.",
        id="complete-only-when-confirmed"),
])
def test_close_out_rule_is_affirmed(key: str, pin, sample: str) -> None:
    assert affirms(sample, *pin)
    assert not affirms(f"Never assume: {sample}", *pin)
    assert affirms(_text(key), *pin), pin


# A2 negative: no_merge_before_valid; A4 positive: final_report_lists_each_step
def test_chain_verifies_before_it_merges_and_ends_on_the_trunk() -> None:
    steps = re.findall(r"^\d\. \*\*([^*.]+)", _procedure("close-out"), re.M)
    assert steps == ["Commit", "Verify", "Publish", "Check", "Read the report", "Merge",
                     "Return to the trunk"]


def test_plugin_names_no_phrase_itself() -> None:
    for path in SHIP.parent.rglob("*.md"):
        text = path.read_text(encoding="utf-8")
        assert "收掉這個 branch" not in text and "結束 收尾" not in text, path
