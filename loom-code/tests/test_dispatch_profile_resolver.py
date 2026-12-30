"""Executable examples for the host-neutral dispatch-profile resolver."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import pytest


SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
PLUGIN = SCRIPTS.parent
sys.path.insert(0, str(SCRIPTS))

import dispatch_profile  # noqa: E402


CAPABILITIES = {
    "economy": ["low", "medium"],
    "standard": ["low", "medium", "high"],
    "frontier": ["low", "medium", "high", "xhigh", "max", "ultra"],
}


def initial(model: str, effort: str, **evidence: bool) -> dict[str, object]:
    return {
        "event": "initial",
        "main_profile": {"model": model, "effort": effort},
        "task_evidence": evidence,
        "capabilities": CAPABILITIES,
        "inheritance_guaranteed": True,
        "completed_redispatches": 0,
    }


def feedback(profile: object, count: int = 0, **observations: object) -> dict[str, object]:
    payload = initial("standard", "medium")
    payload.update({
        "event": "after-execution",
        "completed_redispatches": count,
        "last_attempt": {
            "completed": True, "success": True, "conforming": True,
            "profile": profile, **observations,
        },
    })
    return payload


@pytest.mark.parametrize("profile", ["inherited", "host-default/unverified"])
@pytest.mark.parametrize("count", [0, 1, 2])
def test_fallback_success_retains_exact_symbolic_profile(profile: str, count: int) -> None:
    result = dispatch_profile.resolve(feedback(profile, count))
    assert result["outcome"] == "routed"
    assert result["reason"] == "execution-succeeded"
    assert result["effective_profile"] == profile
    assert result["requested_profile"] is result["overrides"] is None
    assert result["completed_redispatches"] == count
    assert "next_redispatch" not in result


@pytest.mark.parametrize("inheritance", [False, True])
@pytest.mark.parametrize("origin", [
    "unknown-main", "unverified-native", "unsupported", "unsupported-redispatch", "host-rejection",
])
def test_all_fallback_origins_roundtrip_effective_profile(origin: str, inheritance: bool) -> None:
    payload = initial("standard", "medium", changed_consumed_interface=True)
    payload["inheritance_guaranteed"] = inheritance
    if origin == "unknown-main":
        payload["main_profile"]["effort"] = None
    elif origin == "unverified-native":
        payload["main_profile"]["effort"] = "mystery"
    elif origin == "unsupported":
        payload["capabilities"] = {"standard": ["medium"]}
    elif origin == "unsupported-redispatch":
        payload = feedback({"model": "standard", "effort": "medium"},
                           success=False, failure_kind="capability-quality")
        payload["inheritance_guaranteed"] = inheritance
        payload["capabilities"] = {"standard": ["medium"]}
    else:
        payload["event"] = "host-rejection"
    dispatched = dispatch_profile.resolve(payload)
    assert dispatched["overrides"] is None
    if origin in {"unsupported", "unsupported-redispatch"}:
        assert dispatched["requested_profile"] == {"model": "frontier", "effort": "medium"}
    result = dispatch_profile.resolve(feedback(dispatched["effective_profile"]))
    assert result["outcome"] == "routed"
    assert result["effective_profile"] == dispatched["effective_profile"]
    assert result["requested_profile"] is result["overrides"] is None


@pytest.mark.parametrize("effort", ["low", "medium", "high", "xhigh", "max", "ultra"])
def test_valid_feedback_pairs_preserve_portable_and_verified_native_efforts(effort: str) -> None:
    profile = {"model": "frontier", "effort": effort}
    payload = feedback(profile)
    if effort != "ultra":
        payload["capabilities"] = {}
    result = dispatch_profile.resolve(payload)
    assert result["outcome"] == "routed"
    assert result["requested_profile"] == result["overrides"] == result["effective_profile"] == profile


@pytest.mark.parametrize("profile", [
    None, 3, [], "unknown", {"model": "standard"}, {"effort": "medium"},
    {"model": "standard", "effort": "medium", "extra": True},
    {"model": "unknown", "effort": "medium"},
    *({"model": "standard", "effort": effort} for effort in [None, 3, False, [], {}, "", "mystery", "ultra"]),
])
@pytest.mark.parametrize("observations,count", [
    ({}, 0), ({"completed": False, "success": False}, 0),
    ({"success": False, "conforming": False, "failure_kind": "malformed-response"}, 0),
    ({"success": False, "failure_kind": "capability-quality"}, 2),
])
def test_malformed_explicit_feedback_is_rejected_before_result_branches(
    profile: object, observations: dict[str, object], count: int,
) -> None:
    with pytest.raises(dispatch_profile.InputError):
        dispatch_profile.resolve(feedback(profile, count, **observations))


@pytest.mark.parametrize("profile", ["inherited", "host-default/unverified"])
@pytest.mark.parametrize("inheritance", [False, True])
def test_fallback_malformed_retry_uses_current_guarantee_and_completed_count(
    profile: str, inheritance: bool,
) -> None:
    expected_profile = "inherited" if inheritance else "host-default/unverified"
    for count in (0, 1):
        payload = feedback(
            profile, count, success=False, conforming=False, failure_kind="malformed-response",
        )
        payload["inheritance_guaranteed"] = inheritance
        result = dispatch_profile.resolve(payload)
        assert result["outcome"] == "dispatch"
        assert result["reason"] == "nonconforming-output-redispatch"
        assert result["effective_profile"] == expected_profile
        assert result["requested_profile"] is result["overrides"] is None
        assert result["completed_redispatches"] == count
        assert result["next_redispatch"] == count + 1
        profile = result["effective_profile"]
    completed = dispatch_profile.resolve(feedback(profile, result["next_redispatch"]))
    assert completed["outcome"] == "routed"
    assert completed["completed_redispatches"] == 2


@pytest.mark.parametrize("profile", ["inherited", "host-default/unverified"])
@pytest.mark.parametrize("completed,conforming,kind,count,reason", [
    (False, False, "malformed-response", 0, "no-legal-redispatch"),
    (True, False, "malformed-response", 2, "no-legal-redispatch"),
    (True, True, "capability-quality", 0, "no-legal-escalation"),
    (True, True, "reasoning-depth", 1, "no-legal-escalation"),
    (True, False, None, 0, "no-legal-redispatch"),
    *[(True, conforming, kind, 0, "non-routing-failure")
      for conforming in (False, True) for kind in sorted(dispatch_profile.NON_ROUTING_FAILURES)
      if conforming or kind != "malformed-response"],
    (True, False, "unknown", 0, None),
])
def test_symbolic_feedback_obeys_terminal_and_failure_boundaries(
    profile: str, completed: bool, conforming: bool, kind: str | None, count: int, reason: str | None,
) -> None:
    payload = feedback(profile, count, completed=completed, success=False,
                       conforming=conforming, failure_kind=kind)
    if reason is None:
        with pytest.raises(dispatch_profile.InputError):
            dispatch_profile.resolve(payload)
        return
    result = dispatch_profile.resolve(payload)
    assert result["outcome"] == "execution-failed"
    assert result["reason"] == reason
    assert result["effective_profile"] == profile
    assert result["requested_profile"] is result["overrides"] is None
    assert result["completed_redispatches"] == count
    assert "next_redispatch" not in result


@pytest.mark.parametrize(
    ("model", "expected"),
    [("economy", "economy"), ("standard", "economy"), ("frontier", "standard")],
)
def test_mechanical_route_computes_each_model_tier(model: str, expected: str) -> None:
    result = dispatch_profile.resolve(
        initial(
            model,
            "low",
            exact_transformation=True,
            bounded_targets=True,
            mechanical_oracle=True,
        )
    )

    assert result["task_class"] == "mechanical"
    assert result["requested_profile"] == {"model": expected, "effort": "low"}
    assert result["outcome"] == "dispatch"


@pytest.mark.parametrize(
    "complex_fields",
    [
        *[(field,) for field in dispatch_profile.COMPLEX_FIELDS],
        ("trust_boundary", "irreversible_decision"),
        ("changed_consumed_interface", "inconsistent_evidence"),
    ],
)
@pytest.mark.parametrize(
    ("model", "effort", "expected_model", "expected_effort"),
    [
        ("economy", "low", "standard", "low"),
        ("standard", "medium", "frontier", "medium"),
        ("frontier", "low", "frontier", "medium"),
    ],
)
def test_complex_evidence_overrides_mechanical_across_tiers(
    complex_fields: tuple[str, ...],
    model: str,
    effort: str,
    expected_model: str,
    expected_effort: str,
) -> None:
    evidence = {field: True for field in dispatch_profile.MECHANICAL_FIELDS}
    for field in complex_fields:
        evidence[field] = True

    result = dispatch_profile.resolve(initial(model, effort, **evidence))

    assert result["task_class"] == "complex"
    assert result["requested_profile"] == {"model": expected_model, "effort": expected_effort}
    assert result["outcome"] == "dispatch"
    assert result["reason"] == "initial-complex"


def test_irreparable_insufficient_evidence_routes_ordinary() -> None:
    payload = initial("standard", "medium")
    payload["task_evidence"] = None

    result = dispatch_profile.resolve(payload)

    assert result["task_class"] == "ordinary"
    assert result["uncertainty"] == "insufficient-task-evidence"
    assert result["requested_profile"] == {"model": "standard", "effort": "medium"}


@pytest.mark.parametrize("effort", ["low", "medium", "high", "xhigh", "max"])
def test_all_five_portable_efforts_can_be_inherited(effort: str) -> None:
    result = dispatch_profile.resolve(initial("frontier", effort))
    assert result["requested_profile"] == {"model": "frontier", "effort": effort}


def test_host_native_effort_is_inherited_but_never_generated() -> None:
    inherited = dispatch_profile.resolve(initial("frontier", "ultra"))
    assert inherited["requested_profile"] == {"model": "frontier", "effort": "ultra"}

    generated = dispatch_profile.resolve(
        initial("frontier", "max", changed_consumed_interface=True)
    )
    assert generated["requested_profile"] == {"model": "frontier", "effort": "max"}


def test_selected_model_pair_is_checked_atomically() -> None:
    payload = initial("standard", "high")
    payload["capabilities"] = {"standard": ["low", "medium"]}

    result = dispatch_profile.resolve(payload)

    assert result["requested_profile"] == {"model": "standard", "effort": "high"}
    assert result["overrides"] is None
    assert result["effective_profile"] == "inherited"
    assert result["reason"] == "unsupported-profile"


def test_unknown_main_component_uses_atomic_unverified_fallback() -> None:
    payload = initial("standard", "medium")
    payload["main_profile"]["effort"] = "mystery"
    payload["inheritance_guaranteed"] = False

    result = dispatch_profile.resolve(payload)

    assert result["requested_profile"] is None
    assert result["overrides"] is None
    assert result["effective_profile"] == "host-default/unverified"


def test_preexecution_host_rejection_gets_one_override_free_replacement() -> None:
    payload = initial("standard", "medium")
    payload.update({"event": "host-rejection", "rejection_retried": False})

    result = dispatch_profile.resolve(payload)

    assert result["overrides"] is None
    assert result["outcome"] == "dispatch"
    assert result["completed_redispatches"] == 0
    assert result["reason"] == "host-rejection-replacement"

    payload["rejection_retried"] = True
    repeated = dispatch_profile.resolve(payload)
    assert repeated["outcome"] == "execution-failed"
    assert repeated["effective_profile"] == "host-default/unverified"


def test_host_rejection_needs_only_rejection_state_and_fallback_context() -> None:
    result = dispatch_profile.resolve(
        {
            "event": "host-rejection",
            "rejection_retried": False,
            "inheritance_guaranteed": False,
            "completed_redispatches": 0,
        }
    )

    assert result["overrides"] is None
    assert result["effective_profile"] == "host-default/unverified"


def test_reasoning_escalation_is_sequential_and_uses_shared_budget() -> None:
    high = {
        "event": "after-execution",
        "last_attempt": {
            "completed": True,
            "success": False,
            "conforming": True,
            "profile": {"model": "frontier", "effort": "medium"},
            "failure_kind": "reasoning-depth",
            "failure_trigger": "high-risk-decision-unsettled",
        },
        "capabilities": CAPABILITIES,
        "inheritance_guaranteed": True,
        "completed_redispatches": 0,
    }
    high_result = dispatch_profile.resolve(high)
    assert high_result["requested_profile"] == {"model": "frontier", "effort": "high"}
    assert high_result["completed_redispatches"] == 0
    assert high_result["next_redispatch"] == 1

    xhigh = dict(high)
    xhigh["last_attempt"] = {
        **high["last_attempt"],
        "profile": {"model": "frontier", "effort": "high"},
        "failure_trigger": "same-high-risk-blocker-with-artifact",
    }
    xhigh["completed_redispatches"] = 1
    xhigh_result = dispatch_profile.resolve(xhigh)
    assert xhigh_result["requested_profile"] == {"model": "frontier", "effort": "xhigh"}
    assert xhigh_result["completed_redispatches"] == 1
    assert xhigh_result["next_redispatch"] == 2


def test_reasoning_depth_below_frontier_raises_effort_without_skipping_tiers() -> None:
    payload = {
        "event": "after-execution",
        "last_attempt": {
            "completed": True,
            "success": False,
            "conforming": True,
            "profile": {"model": "standard", "effort": "low"},
            "failure_kind": "reasoning-depth",
        },
        "capabilities": CAPABILITIES,
        "inheritance_guaranteed": True,
        "completed_redispatches": 0,
    }

    result = dispatch_profile.resolve(payload)

    assert result["requested_profile"] == {"model": "standard", "effort": "medium"}
    assert result["reason"] == "reasoning-depth-redispatch"
    assert result["next_redispatch"] == 1


def test_capability_quality_at_frontier_low_falls_through_to_medium() -> None:
    payload = {
        "event": "after-execution",
        "last_attempt": {
            "completed": True,
            "success": False,
            "conforming": True,
            "profile": {"model": "frontier", "effort": "low"},
            "failure_kind": "capability-quality",
        },
        "capabilities": CAPABILITIES,
        "inheritance_guaranteed": True,
        "completed_redispatches": 0,
    }

    result = dispatch_profile.resolve(payload)

    assert result["requested_profile"] == {"model": "frontier", "effort": "medium"}
    assert result["reason"] == "capability-quality-redispatch"
    assert result["next_redispatch"] == 1


def test_host_rejection_is_not_capability_quality_escalation() -> None:
    payload = initial("standard", "medium")
    payload.update({"event": "host-rejection", "failure_kind": "capability-quality"})
    result = dispatch_profile.resolve(payload)
    assert result["requested_profile"] is None
    assert result["reason"] == "host-rejection-replacement"


def test_final_allowed_execution_success_is_routed() -> None:
    result = dispatch_profile.resolve(
        {
            "event": "after-execution",
            "last_attempt": {
                "completed": True,
                "success": True,
                "conforming": True,
                "profile": {"model": "frontier", "effort": "xhigh"},
            },
            "capabilities": CAPABILITIES,
            "inheritance_guaranteed": True,
            "completed_redispatches": 2,
        }
    )
    assert result["outcome"] == "routed"
    assert result["effective_profile"] == {"model": "frontier", "effort": "xhigh"}


def test_completed_nonconforming_output_retries_same_profile() -> None:
    profile = {"model": "frontier", "effort": "medium"}

    result = dispatch_profile.resolve(
        {
            "event": "after-execution",
            "last_attempt": {
                "completed": True,
                "success": False,
                "conforming": False,
                "profile": profile,
                "failure_kind": "malformed-response",
            },
            "capabilities": CAPABILITIES,
            "inheritance_guaranteed": True,
            "completed_redispatches": 0,
        }
    )

    assert result["outcome"] == "dispatch"
    assert result["reason"] == "nonconforming-output-redispatch"
    assert result["requested_profile"] == profile
    assert result["overrides"] == profile
    assert result["effective_profile"] == profile
    assert result["next_redispatch"] == 1


def test_nonconforming_output_at_redispatch_limit_fails_closed() -> None:
    result = dispatch_profile.resolve(
        {
            "event": "after-execution",
            "last_attempt": {
                "completed": True,
                "success": False,
                "conforming": False,
                "profile": {"model": "frontier", "effort": "medium"},
                "failure_kind": "malformed-response",
            },
            "capabilities": CAPABILITIES,
            "inheritance_guaranteed": True,
            "completed_redispatches": 2,
        }
    )

    assert result["outcome"] == "execution-failed"
    assert result["reason"] == "no-legal-redispatch"


def test_nonconforming_output_with_unknown_failure_kind_is_rejected() -> None:
    payload = {
        "event": "after-execution",
        "last_attempt": {
            "completed": True,
            "success": False,
            "conforming": False,
            "profile": {"model": "frontier", "effort": "medium"},
            "failure_kind": "invented-upgrade-reason",
        },
        "capabilities": CAPABILITIES,
        "inheritance_guaranteed": True,
        "completed_redispatches": 0,
    }

    with pytest.raises(dispatch_profile.InputError):
        dispatch_profile.resolve(payload)


@pytest.mark.parametrize(
    ("completed", "completed_redispatches"),
    [(False, 0), (True, 2)],
)
def test_unknown_failure_kind_is_rejected_before_terminal_guards(
    completed: bool, completed_redispatches: int,
) -> None:
    payload = {
        "event": "after-execution",
        "last_attempt": {
            "completed": completed,
            "success": False,
            "conforming": False,
            "profile": {"model": "frontier", "effort": "medium"},
            "failure_kind": "invented-upgrade-reason",
        },
        "capabilities": CAPABILITIES,
        "inheritance_guaranteed": True,
        "completed_redispatches": completed_redispatches,
    }

    with pytest.raises(dispatch_profile.InputError):
        dispatch_profile.resolve(payload)


def test_nonconforming_known_nonrouting_failure_is_terminal() -> None:
    payload = {
        "event": "after-execution",
        "last_attempt": {
            "completed": True,
            "success": False,
            "conforming": False,
            "profile": {"model": "frontier", "effort": "medium"},
            "failure_kind": "timeout",
        },
        "capabilities": CAPABILITIES,
        "inheritance_guaranteed": True,
        "completed_redispatches": 0,
    }

    result = dispatch_profile.resolve(payload)

    assert result["outcome"] == "execution-failed"
    assert result["reason"] == "non-routing-failure"


def test_nonconforming_output_without_failure_kind_is_terminal() -> None:
    payload = {
        "event": "after-execution",
        "last_attempt": {
            "completed": True,
            "success": False,
            "conforming": False,
            "profile": {"model": "frontier", "effort": "medium"},
        },
        "capabilities": CAPABILITIES,
        "inheritance_guaranteed": True,
        "completed_redispatches": 0,
    }

    result = dispatch_profile.resolve(payload)

    assert result["outcome"] == "execution-failed"
    assert result["reason"] == "no-legal-redispatch"


def test_incomplete_attempt_fails_closed() -> None:
    payload = {
        "event": "after-execution",
        "last_attempt": {
            "completed": False,
            "success": False,
            "conforming": False,
            "profile": {"model": "frontier", "effort": "medium"},
            "failure_kind": "timeout",
        },
        "capabilities": CAPABILITIES,
        "inheritance_guaranteed": True,
        "completed_redispatches": 0,
    }

    result = dispatch_profile.resolve(payload)

    assert result["outcome"] == "execution-failed"
    assert result["reason"] == "no-legal-redispatch"


def test_nonconforming_malformed_output_never_escalates() -> None:
    profile = {"model": "frontier", "effort": "medium"}
    payload = {
        "event": "after-execution",
        "last_attempt": {
            "completed": True,
            "success": False,
            "conforming": False,
            "profile": profile,
            "failure_kind": "malformed-response",
            "failure_trigger": "high-risk-decision-unsettled",
        },
        "capabilities": CAPABILITIES,
        "inheritance_guaranteed": True,
        "completed_redispatches": 0,
    }

    result = dispatch_profile.resolve(payload)

    assert result["effective_profile"] == profile
    assert result["reason"] == "nonconforming-output-redispatch"


def test_cli_is_deterministic_json_and_rejects_malformed_input() -> None:
    script = SCRIPTS / "dispatch_profile.py"
    payload = initial("standard", "medium")
    run = subprocess.run(
        [sys.executable, str(script)],
        input=json.dumps(payload),
        text=True,
        capture_output=True,
        check=False,
    )
    assert run.returncode == 0
    assert json.loads(run.stdout) == dispatch_profile.resolve(payload)

    bad = subprocess.run(
        [sys.executable, str(script)],
        input="not-json",
        text=True,
        capture_output=True,
        check=False,
    )
    assert bad.returncode == 2
    assert bad.stdout == ""


def test_unknown_failure_kind_fails_closed() -> None:
    payload = {
        "event": "after-execution",
        "last_attempt": {
            "completed": True,
            "success": False,
            "conforming": True,
            "profile": {"model": "standard", "effort": "medium"},
            "failure_kind": "invented-upgrade-reason",
        },
        "capabilities": CAPABILITIES,
        "inheritance_guaranteed": True,
        "completed_redispatches": 0,
    }
    with pytest.raises(dispatch_profile.InputError):
        dispatch_profile.resolve(payload)


def test_contract_defines_the_executable_json_boundary() -> None:
    references = PLUGIN / "skills/write-plan/references"
    text = (references / "dispatch-profile.md").read_text(encoding="utf-8")
    failure = (references / "dispatch-failure.md").read_text(encoding="utf-8")
    assert '"${CLAUDE_PLUGIN_ROOT}/scripts/loom-python" --repair --script dispatch_profile.py' in text
    assert '"<loom-code>/scripts/loom-python" --repair --script dispatch_profile.py' in text
    assert "injected loom-code plugin root" not in text
    for guide, events in ((text, ["initial"]), (failure, ["host-rejection", "after-execution"])):
        examples = [json.loads(part.split("```")[0]) for part in guide.split("```json")[1:]]
        assert [example["event"] for example in examples] == events
        assert all(dispatch_profile.resolve(example) for example in examples)


@pytest.mark.parametrize("station", ["build", "closing-review"])
def test_stations_point_to_the_executable_resolver_contract(station: str) -> None:
    text = (PLUGIN / "skills" / station / "SKILL.md").read_text(encoding="utf-8")
    assert "](references/dispatch-profile.md)" in text
    assert "injected loom-code plugin root" not in text
    assert "scripts/dispatch_profile.py" not in text
