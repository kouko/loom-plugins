# concern: the consent check approves or crashes on a record the real run refuses
"""--check-consent must explain every wrong record before the review is launched."""
from __future__ import annotations

import io
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT / "loom-code/scripts"))

import external_review  # noqa: E402


def record(root: str) -> dict:
    return {
        "approved": True, "executor": "codex", "review_root": root,
        "authorization_source": {"kind": "direct-user-request", "target": "branch",
                                 "quote": "use codex", "selected_executor": "codex"},
        "disclosures": dict.fromkeys(
            ("cost", "vendor_egress", "local_execution", "filesystem_access_outside_root",
             "filesystem_write_not_guaranteed"), True),
        "model": "gpt-5", "effort": "high", "family": "openai",
    }


@pytest.mark.parametrize("scope, content", [
    (".", json.dumps(record(".")).encode()),
    ("/repo", b'{"approved": "\xff"}'),
], ids=["relative-root", "not-utf8"])
def test_checkconsent_unusable_record_explained(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, scope: str, content: bytes,
) -> None:
    """A record no review can run with exits 1 and names a reason."""
    def launched(*_args, **_kwargs):
        raise AssertionError("an outside tool was launched")

    monkeypatch.setattr(external_review.subprocess, "Popen", launched)
    monkeypatch.setattr(external_review.subprocess, "run", launched)
    path, out = tmp_path / "consent.json", io.StringIO()
    path.write_bytes(content)

    status = external_review.main([
        "--check-consent", "--executor", "codex", "--model", "gpt-5", "--effort", "high",
        "--family", "openai", "--scope", scope, "--consent-record", str(path)], out=out)

    result = json.loads(out.getvalue())
    assert status == 1 and result["status"] == "failed" and result["detail"], result
