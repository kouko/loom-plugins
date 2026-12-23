"""Artifact language policy (2026-09-03-artifact-language-policy): the files
under loom-code/contract/templates/ are English and carry no CJK character.
"""
from __future__ import annotations

import re
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[2]

TEMPLATES_DIR = REPO / "loom-code/contract/templates"

CJK_RANGE = re.compile(r"[一-鿿]")


# --- (a) templates carry zero CJK characters --------------------------------


def _template_files():
    files = sorted(TEMPLATES_DIR.glob("*.md")) + sorted(TEMPLATES_DIR.glob("*.json"))
    assert len(files) == 6, f"expected 6 template files, found {len(files)}: {files}"
    return files


@pytest.mark.parametrize("path", _template_files(), ids=lambda p: p.name)
def test_templates_cjk_absent(path: Path):
    """Attack: every file directly under loom-code/contract/templates/ must
    have zero CJK (U+4E00-U+9FFF) characters once the policy lands. RED
    today (at W0-01) on intent.md (76 CJK chars), plan.md (112),
    spec-minimal.md (141), PRINCIPLES-interview.md (200) — each carries CJK
    field comments; already GREEN today on KICKOFF-DEFAULTS.md,
    and attestation.json (already English/JSON-only).
    Turns fully GREEN at W1-01, which translates the four RED files — this
    test asserts only the desired end state, so it turns GREEN on its own
    once W1-01 lands, with no change needed here. (`memory-README.md` was
    retired from this directory by REQ-25 of
    2026-09-10-okf-compatible-loom-memory — the one active store template
    now lives under `loom-memory/templates/memory-store/`.)"""
    text = path.read_text(encoding="utf-8")
    hits = CJK_RANGE.findall(text)
    assert not hits, (
        f"{path.name} still has {len(hits)} CJK character(s): "
        f"{''.join(hits[:10])!r}"
    )


# --- (h) hidden CJK inside a code span / HTML comment must still count -----


def test_cjkdetector_hidden_caught():
    """Attack (attack-catalogue "forge an artifact" class, adapted to a
    text policy): a CJK character hidden inside a backtick code span or an
    HTML comment inside a template must still be caught by the same
    zero-CJK detector used in probe (a) — a naive implementer might strip
    code spans/comments before scanning (as the sentence-cap oracle in a
    prior change deliberately does for a different purpose) and thereby
    launder a leftover CJK field name past the check. Synthetic string
    only — does not touch any real repo file. GREEN now: this documents
    that CJK_RANGE, used unmodified in probe (a), has no such blind spot
    (it is a raw char-class scan with no code-span/comment stripping)."""
    poisoned = (
        "## Field\n"
        "some english text `欄位: value` more english\n"
        "<!-- 隱藏中文註解 -->\n"
        "rest of the paragraph in english.\n"
    )
    hits = CJK_RANGE.findall(poisoned)
    assert hits, "CJK hidden in a code span and an HTML comment went undetected"
    assert len(hits) >= 6, f"expected to catch all hidden CJK chars, got {hits!r}"
