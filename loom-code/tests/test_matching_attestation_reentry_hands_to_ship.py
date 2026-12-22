"""A publication-only Closing Review re-entry must continue to Ship."""

# concern: a matching attestation on re-entry can trigger a progress-only stop before Ship

from pathlib import Path
import re

from prose_pin import affirms


ROOT = Path(__file__).resolve().parents[2]
REVIEW = ROOT / "loom-code/skills/closing-review/SKILL.md"


def test_matching_attestation_reentry_calls_ship_in_same_turn() -> None:
    content = REVIEW.read_text(encoding="utf-8")
    entry = content.split("## 1. Establish the content", 1)[1].split(
        "## 2. Compute review depth", 1
    )[0]
    branch = re.search(
        r"If only publication metadata changed and a matching\s+"
        r"attestation already exists,.*?(?=\n\n|$)",
        entry,
        re.DOTALL,
    )
    assert branch, "matching-attestation re-entry route is missing"
    route = " ".join(branch.group(0).split())
    assert re.search(r"call `loom-code:ship` in (?:the|this) same turn", route), route

    # A Ship close-out sent here for its missing report must not bounce back without one.
    pin = ("When a Ship close-out lacks its required acceptance test report", "continue to §3",
           "instead", "commit the report", "rerun `finalize-review`")
    sample = ("When a Ship close-out lacks its required acceptance test report, continue to §3 "
              "instead, commit the report and rerun `finalize-review`.")
    assert affirms(sample, *pin)
    assert not affirms(f"Never assume: {sample}", *pin)
    assert affirms(route, *pin), route
