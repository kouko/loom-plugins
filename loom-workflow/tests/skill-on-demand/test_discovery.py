"""Replay a directory and public GitHub responses without network access."""

import hashlib
import io
import json
import runpy
import sys
from unittest.mock import patch

import pytest

from test_reader import SCRIPT, connection, invoke

TERM = "qualitative-research"
REV = "a" * 40
TREE = "b" * 40
ENTRY = b"---\nname: study\n---\n[Guide](references/a.md) `references/b.txt` [Tool](run.py)"
PATH = "skills/study/SKILL.md"


def blob(path, data=ENTRY):
    digest = hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()
    return dict(path=path, sha=digest, size=len(data), type="blob", mode="100644")


def directory(count=1):
    return dict(query=TERM, skills=[dict(source=f"org/project{i}", skillId="study")
                                   for i in range(count)])


def responses():
    return [directory(), dict(full_name="org/project0", private=False),
            [dict(sha=REV, commit=dict(tree=dict(sha=TREE)))],
            dict(sha=TREE, truncated=False, tree=[
                blob(PATH), blob("skills/study/references/a.md", b"Guide"),
                blob("skills/study/references/b.txt", b"More"), blob("skills/study/run.py")]),
            ENTRY, b"Guide"]


def replay(connection, capsys, data, commands, code=0, compare=False):
    response = connection.return_value.getresponse.return_value
    response.headers.get_content_type.side_effect = [
        "text/plain" if isinstance(v, bytes) else "application/json" for v in data]
    response.read.side_effect = [
        json.dumps(v).encode() if isinstance(v, (dict, list)) else v for v in data]
    with patch.object(sys, "stdin", io.StringIO(commands)), \
            patch.object(sys, "argv", [str(SCRIPT), "--discover", TERM] + (["--compare"] if compare else [])), \
            patch("secrets.token_hex", side_effect=list("abcdefghijk")):
        assert runpy.run_path(str(SCRIPT))["main"]() == code
    return [json.loads(line) for line in capsys.readouterr().out.splitlines()]


def test_select_once(connection, capsys):
    events = replay(connection, capsys, responses(), "open a\nreference b\nreference c\n", 2)
    assert [e["event"] for e in events] == ["candidates", "located", "reference", "refused"]
    assert events[1]["repository_license_hint"] is None
    assert list(events[1]["references"]) == ["b", "c"]
    assert events[2]["sha256"] == hashlib.sha256(b"Guide").hexdigest()
    assert events[2]["untrusted"] and events[2]["revision"] == REV
    assert [c.args[0] for c in connection.call_args_list] == [
        "skills.sh", *(["api.github.com"] * 3), "raw.githubusercontent.com", "raw.githubusercontent.com"]
    assert [c.args[1] for c in connection.return_value.request.call_args_list] == [
        "/api/search?q=qualitative-research&limit=5", "/repos/org/project0",
        "/repos/org/project0/commits?per_page=1",
        "/repos/org/project0/git/trees/" + TREE + "?recursive=1",
        f"/org/project0/{REV}/{PATH}", f"/org/project0/{REV}/skills/study/references/a.md"]


@pytest.mark.parametrize("command,code", [("done\nopen a\n", 0), ("", 0),
                                          ("open expired\n", 2), ("open private.invalid\n", 2)])
def test_stop(connection, capsys, command, code):
    replay(connection, capsys, [directory()], command, code)
    assert connection.call_count == 1


def test_offline_and_invalid(connection, capsys):
    invoke(capsys, "--discover", TERM, "--offline", code=1)
    invoke(capsys, "--discover", "private.invalid", code=2)
    connection.assert_not_called()


def test_budget_counts_failures(connection, capsys):
    events = replay(connection, capsys, [directory(7), TimeoutError(), OSError()],
                    "open a\nopen b\nopen c\ndone\n")
    assert len(events[0]["candidates"]) == 5
    assert [e["event"] for e in events[1:]] == ["unverified", "unverified", "refused"]
    assert connection.call_count == 3


@pytest.mark.parametrize("case", ["private", "other", "truncated", "wrong-tree", "digest",
                                  "ambiguous", "root", "oversize", "name", "link"])
def test_unverified(connection, capsys, case):
    data = responses()
    files = data[3]["tree"]
    if case == "private":
        data[1]["private"] = True
    elif case == "other":
        data[1]["full_name"] = "other/repo"
    elif case == "truncated":
        data[3]["truncated"] = True
    elif case == "wrong-tree":
        data[3]["sha"] = REV
    elif case == "digest":
        data[4] = ENTRY.upper()
    elif case == "ambiguous":
        files.append(blob("other/study/SKILL.md", b"another"))
    elif case == "root":
        files[0]["path"] = "SKILL.md"
    elif case == "oversize":
        files[0]["size"] = 262145
    elif case == "name":
        data[4] = ENTRY.replace(b"study", b"other")
        files[0] = blob(PATH, data[4])
    elif case == "link":
        files[0]["mode"] = "120000"
    event = replay(connection, capsys, data, "open a\n")[-1]
    assert event["event"] == "unverified" and "text" not in event


def test_copies_distinct_references(connection, capsys):
    data = responses()
    data[3]["tree"].extend([blob("study/SKILL.md"), blob("study/references/a.md", b"Other")])
    data[-1] = b"Other"
    events = replay(connection, capsys, data, "open a\nreference d\ndone\n")
    assert events[1]["copies"] == ["study/SKILL.md"]
    assert events[2]["path"] == "study/references/a.md"
    assert events[2]["text"] == "Other"


def test_published_root(connection, capsys):
    data = responses()
    data[1]["description"] = "study at /SKILL.md"
    data[3]["tree"][0]["path"] = "SKILL.md"
    event = replay(connection, capsys, data, "open a\ndone\n")[-1]
    assert event["event"] == "located" and event["path"] == "SKILL.md"
    assert not event["references"]


def test_compare_reuses_revision(connection, capsys):
    data = responses()
    data[0]["skills"].append(dict(source="org/project0", skillId="other"))
    data[-1] = ENTRY.replace(b"study", b"other")
    data[3]["tree"].append(blob("other/SKILL.md", data[-1]))
    events = replay(connection, capsys, data, "open a\nopen b\ndone\n", compare=True)
    assert [e["revision"] for e in events[1:]] == [REV, REV]
    assert connection.call_count == 6


def test_explicit_comparison_can_cover_three_projects(connection, capsys):
    data = [directory(3), TimeoutError(), TimeoutError(), TimeoutError()]
    events = replay(connection, capsys, data, "open a\nopen b\nopen c\n", compare=True)
    assert [e["event"] for e in events[1:]] == ["unverified"] * 3
    assert connection.call_count == 4
