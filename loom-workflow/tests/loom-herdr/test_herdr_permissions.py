"""Permission recovery contract; prose checks do not reproduce host execution."""
# concern: Permission recovery must retain denial, scope, and mutation-state safeguards.
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "loom-code/scripts"))
from prose_pin import affirms, flat_prose


def test_affirmative_pin_rejects_negation():
    assert affirms("Request one retry.", "Request", "one retry")
    assert not affirms("Request no one retry.", "Request", "one retry")


def test_native_recovery_contract():
    text = flat_prose(ROOT / "loom-workflow/skills/loom-herdr/SKILL.md")
    for verb, literal in [
        ("Request", '`sandbox_permissions: "require_escalated"`'),
        ("Stop", "already-escalated"),
        ("Preserve", "original user-authorized scope"),
        ("Report", "explicit denial"),
        ("Inspect", "ambiguous mutation"),
        ("Keep", "global settings unchanged"),
        ("Consult", "live tool schema"),
        ("Use", "OpenCode"),
        ("Treat", "unverified"),
    ]:
        assert affirms(text, verb, literal), (verb, literal)
