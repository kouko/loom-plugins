import json
import runpy
import signal
import sys
from http.client import HTTPSConnection
from pathlib import Path
from unittest.mock import patch

import pytest


SCRIPT = Path(__file__).parents[2] / "skills/skill-on-demand/scripts/read_source.py"


@pytest.fixture
def connection(monkeypatch, tmp_path):
    monkeypatch.setenv("GITHUB_TOKEN", "secret")
    monkeypatch.delenv("https_proxy", raising=False)
    monkeypatch.setenv("HTTPS_PROXY", "https://secret@private.invalid")
    monkeypatch.setattr("tempfile.tempdir", str(tmp_path))
    with patch("http.client.HTTPSConnection", autospec=HTTPSConnection) as factory:
        response = factory.return_value.getresponse.return_value
        response.status = 200
        response.headers.get_content_type.return_value = "text/plain"
        response.read.return_value = b"document"
        yield factory


def invoke(capsys, *args, code=0):
    previous = signal.getsignal(signal.SIGTERM)
    try:
        with patch.object(sys, "argv", [str(SCRIPT), *args]), pytest.raises(SystemExit) as exit:
            runpy.run_path(str(SCRIPT), run_name="__main__")
    finally:
        signal.signal(signal.SIGTERM, previous)
    assert exit.value.code == code
    out, err = capsys.readouterr()
    assert "private.invalid" not in out + err
    return json.loads(out)


def test_pinned_read(connection, capsys, monkeypatch):
    result = invoke(capsys, "--read", "pptx")
    path = "/anthropics/skills/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/pptx/SKILL.md"
    assert connection.call_args.args == ("raw.githubusercontent.com",)
    connection.return_value.request.assert_called_once_with("GET", path)
    assert "secret" not in str(connection.mock_calls)
    assert result["url"] == "https://raw.githubusercontent.com" + path
    assert result["text"] == "document"

    monkeypatch.setenv("HTTPS_PROXY", "http://proxy.invalid:8080")
    catalog = invoke(capsys, "--list", "--offline")
    assert "handoff" in catalog["sources"] and len(catalog["sources"]) >= 24
    invoke(capsys, "--read", "handoff")
    connection.assert_called_with("proxy.invalid", 8080, timeout=10)
    connection.return_value.set_tunnel.assert_called_once_with("raw.githubusercontent.com", 443)


def test_arbitrary_url(connection, capsys):
    assert invoke(capsys, "--read", "https://private.invalid", code=2)["error"]
    connection.assert_not_called()
    connection.return_value.getresponse.return_value.status = 302
    assert invoke(capsys, "--read", "pptx", code=1)["error"]
    assert connection.call_count == connection.return_value.request.call_count == 1


def test_inert_template(connection, capsys, tmp_path):
    template = f"open({str(tmp_path / 'executed')!r}, 'w')"
    connection.return_value.getresponse.return_value.read.return_value = template.encode()
    result = invoke(capsys, "--read", "outline-template")
    assert result["untrusted"] and result["text"] == template
    assert result["url"].endswith("/references/outline-template.md")
    assert not list(tmp_path.iterdir())


def test_cancellation_cleanup(connection, capsys, tmp_path, monkeypatch):
    output = tmp_path / "deck"
    output.write_text("deliverable")
    write = Path.write_bytes

    def cancel(path, data):
        write(path, data)
        assert path.parent.parent == tmp_path
        assert path.parent.stat().st_mode & 0o077 == 0
        raise KeyboardInterrupt

    monkeypatch.setattr(Path, "write_bytes", cancel)
    assert invoke(capsys, "--read", "pptx", code=130)["error"]
    assert list(tmp_path.iterdir()) == [output] and output.read_text() == "deliverable"
