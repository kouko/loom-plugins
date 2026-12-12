# concern: relocating connectivity recovery must not permit unauthorized retries, conceal failures, or bypass platform denial.
"""Connection recovery obligations through their owned procedure."""
import re
from prose_pin import affirms, split_sentences
from test_ship_station_text import SHIP, _recovery_text, _ship_text


def test_ship_bounds_execution_context_network_recovery() -> None:
    text = " ".join(_ship_text().split())
    recovery = " ".join(_recovery_text(SHIP.parent, "connectivity").split())
    for verb, literal, extras in (
        ("Apply", "`github-rules`", ("`open-pr` (including CI checks), `land`, and `delivery`",)),
        ("identifies", "known sandbox network restrictions", (
            "policy permits recovery", "authorization applicable to that operation",
            "retry the same authorized Loom command once",
            "host's permitted execution or approval mechanism")),
        ("ends", "recovery", ("Explicit platform denial", "unavailable permission mechanism", "failed retry")),
        ("Preserve", "original and retry outputs", ("stop automatic retries",)),
        ("Inspect", "partial PR-opening state", ("canonical Loom route",)),
    ):
        assert affirms(recovery, verb, literal, *extras), literal
        sample = f"{verb} {literal} {' '.join(extras)}."
        assert affirms(sample, verb, literal, *extras)
        assert not affirms(f"Do not {sample}", verb, literal, *extras)
    # Check the prohibited inference and actions in their own clauses;
    # surrounding prose and conjunctions may change without changing the rule.
    sentences = split_sentences(recovery)
    assert any(
        "connection" in s and re.search(r"\bproves neither\b.*\bDNS\b.*\bnor\b.*\bcredentials\b", s)
        for s in sentences
    )
    assert any(
        "Authentication" in s and "repository-permission" in s
        and re.search(r"\brequire\b.*\bremedy\b.*\bnot\b.*\bexecution-permission retry\b", s)
        for s in sentences
    )
    assert any(
        re.match(r"Never substitute\b", s) and "raw Git push" in s
        and "GitHub CLI" in s and "PR-opening/merge" in s
        and "alter credentials" in s and "bypass a denial" in s
        for s in sentences
    )
    assert "follow the applicable recovery procedure before stopping" in text
    assert "Other observation errors stop immediately." not in text

