# concern: the shortened dispatch guide lists a field, failure kind or trigger
# that the resolver does not accept, or omits one that it does.
"""One-home, gate-registration and packaging checks for Loom's shared dispatch profile.

The profile's routing wording is review-only; its behaviour is proven by
test_dispatch_profile_resolver.py and test_claude_reviewer.py.
"""

from __future__ import annotations

import re
import shutil
import sys
from pathlib import Path


PLUGIN = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PLUGIN / "scripts"))

import dispatch_profile  # noqa: E402


PROFILE = PLUGIN / "skills" / "write-plan" / "references" / "dispatch-profile.md"
MECHANISMS = PLUGIN.parent / "docs" / "loom" / "evidence" / "mechanisms.yaml"
STATIONS = (
    PLUGIN / "skills" / "build" / "SKILL.md",
    PLUGIN / "skills" / "closing-review" / "SKILL.md",
)


def _contract() -> str:
    guides = (PROFILE, PROFILE.with_name("dispatch-failure.md"))
    return "\n".join(guide.read_text(encoding="utf-8") for guide in guides)


def _flat(text: str) -> str:
    return " ".join(text.split())


RESOLVER_INVOCATION_PHRASES = (
    "classify the task from its evidence",
    "resolve the atomic model-and-effort profile",
    "active task context only",
    "static model or effort pin",
    "python3 <loom-code>/scripts/dispatch_profile.py",
    "pass the resolver's deterministic JSON result to the host-native spawn",
    "apply both fields from `overrides`, or apply neither when it is `null`",
    "apply the resolved overrides at invocation time",
    "feed every completed result back as an `after-execution` event before any redispatch",
    "post-execution capability-quality failure",
    "as a pre-execution host rejection",
    "selects the one atomic fallback instead of model escalation",
)


def test_stations_do_not_restate_the_resolver_invocation() -> None:
    for phrase in RESOLVER_INVOCATION_PHRASES:
        for station in STATIONS:
            flat = _flat(station.read_text(encoding="utf-8")).lower()
            assert phrase.lower() not in flat, f"{station.parent.name} restates: {phrase}"


def test_external_dispatch_gate_is_registered_with_executable_eval() -> None:
    gate_id = "review.external-dispatch"
    review = (PLUGIN / "skills" / "closing-review" / "SKILL.md").read_text(encoding="utf-8")
    mechanisms = MECHANISMS.read_text(encoding="utf-8")

    assert review.count(f"<!-- gate: {gate_id} -->") == 1
    assert review.count("<!-- /gate -->", review.find(f"<!-- gate: {gate_id} -->")) >= 1
    assert f'- id: "{gate_id}"' in mechanisms
    assert (
        "eval: loom-code/tests/test_loom_attestation.py::"
        "test_external_dispatch_gate_integrates_runner_verdict_and_attestation"
    ) in mechanisms


def test_packaged_station_reference_resolves_after_isolated_install(tmp_path: Path) -> None:
    for station in STATIONS:
        isolated = tmp_path / station.parent.name
        shutil.copytree(station.parent, isolated, symlinks=True)
        source = isolated / "SKILL.md"
        for link in ("references/dispatch-profile.md", "dispatch-failure.md"):
            assert f"]({link})" in source.read_text(encoding="utf-8")
            source = (source.parent / link).resolve()
            assert source.is_relative_to(isolated.resolve())
            assert source.is_file()


def test_shared_routing_gate_is_registered_once_with_executable_eval() -> None:
    gate_id = "dispatch-profile.relative-routing"
    marker = f"<!-- gate: {gate_id} -->"
    profile = _contract()
    mechanisms = MECHANISMS.read_text(encoding="utf-8")

    assert profile.count(marker) == 1
    assert f'- id: "{gate_id}"' in mechanisms
    assert (
        "eval: loom-code/tests/test_dispatch_profile_resolver.py::"
        "test_mechanical_route_computes_each_model_tier"
    ) in mechanisms


def test_documented_values_equal_the_values_the_resolver_accepts() -> None:
    """The last code span of a list's intro names it; items read "- `value`" or "- `value` — meaning"."""
    lists = re.findall(
        r"((?:^(?!- ).+\n)+)\n((?:^- `[^`]+`(?: — .+)?\n(?:^  .+\n)*)+)", _contract(), re.M
    )
    listed = {
        re.findall(r"`([^`]+)`", intro)[-1]: sorted(re.findall(r"^- `([^`]+)`", items, re.M))
        for intro, items in lists
    }

    assert listed == {
        "mechanical": sorted(dispatch_profile.MECHANICAL_FIELDS),
        "complex": sorted(dispatch_profile.COMPLEX_FIELDS),
        "failure_kind": sorted(dispatch_profile.FAILURE_KINDS),
        "frontier/medium": sorted(dispatch_profile.HIGH_TRIGGERS),
        "frontier/high": sorted(dispatch_profile.XHIGH_TRIGGERS),
    }
