"""Adversarial probe: the close-out gate's verification input must exist.

The marked gate `ship.close-out-verified-before-merge` decides whether to
merge from "the verification status the read-only `delivery` observation
computes for the current content". An executor under time pressure runs that
observation, sees `published` and `complete: true`, finds nothing reported as
missing or stale, and merges. This probe feeds the observation the case the
gate was written to catch: a matching Ready PR, passing checks, and no
attestation at all.
"""
# concern: A merge gate that names an input its source never emits lets an unverified change merge while every step looks followed.
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "loom-code/scripts"))
sys.path.insert(0, str(ROOT / "loom-code/tests"))

from loom_checker.verification import verification_status  # noqa: E402
from prose_pin import split_sentences  # noqa: E402
from test_delivery import delivery  # noqa: E402,F401  (pytest fixture)
from test_loom_publish import git  # noqa: E402

CLOSE_OUT = ROOT / "loom-code/skills/ship/references/close-out.md"


def _sentences_naming_delivery_as_verification_source() -> list[str]:
    text = " ".join(CLOSE_OUT.read_text(encoding="utf-8").split())
    return [s for s in split_sentences(text)
            if "`delivery` observation" in s and "verification status" in s]


def test_delivery_unattested_published_reports_verification(delivery) -> None:  # noqa: F811
    """While close-out reads verification from `delivery`, an unattested branch is not silently complete."""
    repo, _, _, _, observe = delivery
    git(repo, "tag", "feature")
    code, result = observe()
    assert code == 0 and result["state"] == "published" and result["complete"]
    assert verification_status(repo, result["evidence"]["change_id"]) == "absent"

    named = _sentences_naming_delivery_as_verification_source()
    reported = re.search(r"verif|attest", json.dumps(result), re.IGNORECASE)
    assert not named or reported, (
        "close-out reads its verification input from the delivery observation "
        f"({named[0]!r}), but that observation reported an unattested branch as "
        f"{result['state']!r}, complete={result['complete']}, and its output says "
        f"nothing about verification: {json.dumps(result)}"
    )
