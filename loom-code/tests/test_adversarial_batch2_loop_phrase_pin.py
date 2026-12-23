"""Adversary probe: a pruned test file asserts skill or agent prose is present.

A test that asserts a multi-word phrase is `in` the prose, in a loop or through
a frontmatter helper, turns red when the prose is only reworded.

concern: a positive phrase pin returns to a pruned test file, hidden from the census by its loop form or by a helper.
"""
from __future__ import annotations

import ast
import importlib.util
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[2]
_CLASSIFIER = REPO / "docs/loom/2026-09-27-prose-pin-stock-cleanup/evidence/probes/classify-test-files.py"
if not _CLASSIFIER.exists():
    pytest.skip(
        "evidence classifier for 2026-09-27-prose-pin-stock-cleanup is gone",
        allow_module_level=True,
    )
_SPEC = importlib.util.spec_from_file_location("classify_test_files", _CLASSIFIER)
ctf = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(ctf)

BATCH_2 = [
    "loom-code/tests/test_acceptance_test_report_shape.py",
    "loom-code/tests/test_adversary_protocol.py",
    "loom-code/tests/test_adversary_routing.py",
    "loom-code/tests/test_build_mechanical_checks.py",
    "loom-code/tests/test_build_recovery_rules.py",
    "loom-code/tests/test_closing_review_recovery_rules.py",
    "loom-code/tests/test_codex_hook_trust_contract.py",
    "loom-code/tests/test_dispatch_profile_contract.py",
    "loom-code/tests/test_fix_scope_text.py",
    "loom-code/tests/test_lenses_deletion_first.py",
    "loom-code/tests/test_plan_simplicity_text.py",
    "loom-code/tests/test_review_convergence_contract.py",
    "loom-code/tests/test_reviewer_mechanical_evidence.py",
    "loom-code/tests/test_ship_station_text.py",
    "loom-code/tests/test_simplified_station_text.py",
    "loom-code/tests/test_sync_before_review_text.py",
    "loom-code/tests/test_test_budget_text.py",
    "loom-code/tests/test_write_plan_shape_text.py",
    "loom-code/tests/test_write_plan_station_text.py",
    "loom-design/tests/spec/test_capture_intent_contract.py",
    "loom-design/tests/spec/test_write_spec_contract.py",
    "loom-workflow/tests/goal-create/test_skill_md.py",
    "loom-workflow/tests/scripts/test_critique_compaction.py",
    "loom-workflow/tests/scripts/test_skill_retro_compaction.py",
]


def test_batch2_files_after_prune_carry_no_loop_phrase_pin() -> None:
    """None of the pruned batch-2 files asserts a multi-word phrase present in a loop."""
    found = {rel: ctf.loop_pin_lines((REPO / rel).read_text(encoding="utf-8")) for rel in BATCH_2}
    assert {rel: lines for rel, lines in found.items() if lines} == {}


def _flat(text: str) -> str:
    return " ".join(text.split()).casefold()


def _body_pins(source: str, text: str) -> list[tuple[int, str]]:
    headings = [_flat(line) for line in text.splitlines() if line.lstrip().startswith("#")]
    return [
        (node.lineno, node.left.value)
        for node in ast.walk(ast.parse(source))
        if isinstance(node, ast.Compare) and isinstance(node.ops[0], ast.In)
        and isinstance(node.left, ast.Constant) and isinstance(node.left.value, str)
        and ctf._prose_literal(node.left.value) and _flat(node.left.value) in _flat(text)
        and not any(_flat(node.left.value) in heading for heading in headings)
    ]


@pytest.mark.parametrize("test_file, sources", [
    ("loom-workflow/tests/skill-retro/test_prompts_parseable.py",
     ("loom-workflow/skills/skill-retro/agents/prompt-failure-analysis.md",
      "loom-workflow/skills/skill-retro/agents/prompt-success-analysis.md")),
    ("tests/test_loom_plugin_install_layout.py", ("loom-code/skills/write-plan/SKILL.md",)),
])
def test_file_reading_prose_through_a_helper_asserts_no_body_sentence(test_file, sources) -> None:
    """No `in` assertion holds a prose literal that occurs in the body it reads, headings aside."""
    sample = "## How the checker runs\nRun the checker first.\n"
    assert _body_pins('assert "Run the checker first" in body', sample) == [(1, "Run the checker first")]
    assert _body_pins('assert "How the checker runs" in body', sample) == []
    text = "\n".join((REPO / name).read_text(encoding="utf-8") for name in sources)
    pins = _body_pins((REPO / test_file).read_text(encoding="utf-8"), text)
    assert not pins, pins
