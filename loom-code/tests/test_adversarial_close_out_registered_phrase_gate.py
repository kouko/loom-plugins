# concern: A close-out could merge a described UI flow nobody saw, because the gate only recognises flows written with a long arrow line.
"""`land --close-out` must stop when the spec defines a UI flow. Each case is a
flow section in ordinary prose or a short arrow line, none of it `N/A`; the
report records that flow as `fails` in a row no attestation status covers."""
from __future__ import annotations

from pathlib import Path

import pytest

import test_verification_status as verified
from test_land_close_out import STORE, change, close_out


def with_failing_flow_row(spec: str):
    def prepare(repo: Path) -> None:
        change(verdicts=("works",), spec=spec)(repo)
        report = repo / STORE / "acceptance-test-report.md"
        verified.write(repo, f"{STORE}/acceptance-test-report.md",
                       report.read_text(encoding="utf-8")
                       + "| F1 | The UI flow | fails | Nothing happened. | — |\n")
    return prepare


@pytest.mark.parametrize("spec", [
    pytest.param("- 「先並列兩種看法」直接寫共同段落。", id="prose-without-arrow"),
    pytest.param("- 輸入 `q` → 離開", id="short-chinese-reaction"),
    pytest.param("- When the user runs `tool`, it prints a greeting.", id="english-prose"),
])
def test_land_close_out_with_unrecognised_flow_form_refuses_merge(
    tmp_path: Path, monkeypatch, spec
) -> None:
    """A defined UI flow stops the close-out whatever form it is written in."""
    rc, out, err, calls = close_out(tmp_path, monkeypatch, with_failing_flow_row(spec))
    assert rc == 1, out
    assert "close-out refused: the spec defines a UI flow" in err, err
    assert calls.merge_calls() == []
