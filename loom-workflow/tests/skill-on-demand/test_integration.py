# concern: Private or offline lookup leaks, source drift, and implicit version fallback.
"""Exercise the published examples from a standalone copy of the skill."""

import re
import shutil

import pytest

import test_reader
from test_reader import connection, invoke


@pytest.fixture
def installed(tmp_path, monkeypatch):
    root = shutil.copytree(test_reader.SCRIPT.parents[1], tmp_path / "installed skill")
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(test_reader, "SCRIPT", root / "scripts/read_source.py")
    return (root / "references/decisions.md").read_text(), (root / "references/catalog.md").read_text()


def test_catalog_query(installed, connection, capsys):
    entry, catalog = installed
    inventory = invoke(capsys, "--list", "--offline")
    links = re.findall(r"\[([^\]]+)\]\(https://github.com/([^/]+/[^/]+)/blob/([a-f0-9]{40}/[^)]+)\)", catalog)
    assert {key: f"https://raw.githubusercontent.com/{repo}/{path}"
            for key, repo, path in links} == inventory["sources"]
    connection.assert_not_called()
    response = connection.return_value.getresponse.return_value
    response.headers.get_content_type.return_value = "application/json"
    response.read.return_value = b'{"skills":[]}'
    terms = re.findall(r'`python3 -I "<skill-dir>/scripts/read_source\.py" --search ([^`]+)`', entry)
    assert terms
    for term in terms:
        assert term in inventory["queries"]
        result = invoke(capsys, "--search", term)
        assert result["url"] == f"https://skills.sh/api/search?q={term}&limit=5"
        connection.return_value.request.assert_called_with("GET", f"/api/search?q={term}&limit=5")


def test_private_input(installed, connection, capsys):
    assert invoke(capsys, "--search", "pptx private.invalid", code=2)["error"]
    connection.assert_not_called()
    for action, key in (("--search", "slide-deck"), ("--read", "pptx")):
        result = invoke(capsys, action, key, "--offline", code=1)
        connection.assert_not_called()
        assert "offline" in result["error"].lower()


def test_copied_package(installed, connection, capsys, tmp_path):
    entry, catalog = installed
    keys = re.findall(r'`python3 -I "<skill-dir>/scripts/read_source\.py" --read ([^`]+)`', entry)
    assert {"baoyu-slide-deck", "outline-template"} <= set(keys)
    for key in keys:
        assert f"[{key}](" in catalog
        result = invoke(capsys, "--read", key)
        assert result["untrusted"] and result["text"] == "document"
    assert list(tmp_path.iterdir()) == [tmp_path / "installed skill"]


def test_absent_source(installed, connection, capsys, tmp_path):
    connection.return_value.getresponse.return_value.status = 404
    result = invoke(capsys, "--read", "outline-template", code=1)
    assert result["error"] and "text" not in result
    assert list(tmp_path.iterdir()) == [tmp_path / "installed skill"]


@pytest.mark.parametrize("action,key", [
    ("--search", "design"),
    ("--discover", "design"),
    ("--read", "qualitative-research"),
])
def test_read_keys_and_search_topics_are_distinct(installed, connection, capsys, action, key):
    # The guide's icon example must never produce a directory request for a pin.
    assert invoke(capsys, action, key, code=2)["error"]
    connection.assert_not_called()


def test_only_requested_pin_is_read(installed, connection, capsys):
    inventory = invoke(capsys, "--list", "--offline")
    response = connection.return_value.getresponse.return_value
    response.read.return_value = b"v1: export sizes 16 and 32. [v2](https://example.org/v2)"
    result = invoke(capsys, "--read", "design")
    assert result["url"] == inventory["sources"]["design"]
    assert result["untrusted"] and "v1: export" in result["text"]
    connection.assert_called_once()
    connection.return_value.request.assert_called_once_with(
        "GET", result["url"].removeprefix("https://raw.githubusercontent.com")
    )


def test_missing_version_has_no_automatic_fallback(installed, connection, capsys):
    connection.return_value.getresponse.return_value.status = 404
    result = invoke(capsys, "--read", "json-canvas", code=1)
    assert "text" not in result and result["error"]
    connection.assert_called_once()
    connection.return_value.request.assert_called_once()
