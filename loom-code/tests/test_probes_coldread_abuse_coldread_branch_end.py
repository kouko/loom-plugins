"""Branch-end adversary pass for `2026-09-04-adversary-three-way-
attribution-measured`, wave 2 delta.

What remains checks two live texts against the committed measurement:
the fractions `docs/loom/README.md` quotes, and the adversary's
positioning paragraph, which arm B (leave the wording alone) kept.

Every case here is run against the real committed evidence at HEAD;
none of them mutate anything.
"""
from __future__ import annotations

import json
from pathlib import Path


def _find_repo_root(start: Path) -> Path:
    current = start.resolve()
    for candidate in [current, *current.parents]:
        if (candidate / "docs" / "loom").is_dir() and (candidate / "loom-code").is_dir():
            return candidate
    raise RuntimeError(f"could not locate repo root above {start}")


REPO_ROOT = _find_repo_root(Path(__file__).parent)
CID = "2026-09-04-adversary-three-way-attribution-measured"
EVIDENCE_DIR = REPO_ROOT / "docs" / "loom" / CID / "evidence"


def _load_summary(dirname: str) -> dict:
    return json.loads((EVIDENCE_DIR / dirname / "summary.json").read_text(encoding="utf-8"))


def test_readme_paragraph_numbers_agree_with_current_adversary_summary() -> None:
    """`docs/loom/README.md`'s three-way-attribution paragraph quotes
    "80/80" (pre-cap) and "79/80" (current, post-cap) for the adversary
    contract. This checks both numbers against the committed
    `baseline-precap-adversary` and `baseline-current-adversary`
    summaries' `three_way_correct`/`three_way_total`."""
    readme = (REPO_ROOT / "docs" / "loom" / "README.md").read_text(encoding="utf-8")
    precap = _load_summary("baseline-precap-adversary")
    current = _load_summary("baseline-current-adversary")

    precap_fraction = f"{precap['three_way_correct']}/{precap['three_way_total']}"
    current_fraction = f"{current['three_way_correct']}/{current['three_way_total']}"

    assert precap_fraction in readme, f"README does not contain the pre-cap fraction {precap_fraction!r}"
    assert current_fraction in readme, f"README does not contain the current fraction {current_fraction!r}"
    assert precap["systematic"] == [], "README claims no systematic item pre-cap, but summary disagrees"
    assert current["systematic"] == [], "README claims no systematic item current, but summary disagrees"


def _positioning_paragraph(text: str) -> str:
    """The `You own ...` paragraph of an agent contract: the blank-line
    delimited block whose first line starts with `You own`."""
    for block in text.split("\n\n"):
        if block.lstrip().startswith("You own"):
            return block.strip()
    raise AssertionError("no `You own` paragraph found")


def test_arm_b_taken_adversary_positioning_paragraph_unchanged_since_measurement() -> None:
    """The intent's `## Measurement record` concludes arm B (leave the
    wording alone) because `baseline-current-adversary`'s `systematic`
    list is empty. This checks the mechanical precondition for arm B —
    `systematic == []` — and, independently, that the positioning
    paragraph of `loom-code/agents/adversary.md` at HEAD is identical to
    the paragraph in `contract-measured-adversary.md`, the text the
    baseline was run on (the agent file at db7d44f9). The whole file is
    not compared: loom-code 1.5.0 edited two sentences elsewhere in the
    contract after the measurement, and arm B only promises that the
    attribution wording was left alone."""
    summary = _load_summary("baseline-current-adversary")
    assert summary["systematic"] == [], "arm B's mechanical precondition (systematic == []) does not hold"

    current = (REPO_ROOT / "loom-code" / "agents" / "adversary.md").read_text(encoding="utf-8")
    measured = (EVIDENCE_DIR / "contract-measured-adversary.md").read_text(encoding="utf-8")
    assert _positioning_paragraph(current) == _positioning_paragraph(measured), (
        "the adversary positioning paragraph changed after the measurement despite arm B"
    )
