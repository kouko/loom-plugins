"""Whether a synced head still carries the reviewed change (plan W0-01).

Each case writes the four trees of one sync by hand and asks the module's one
entry; the release scenario covers every way a shared file may differ.
"""
# concern: A sync that loses or alters either side's content must never keep the review.
from __future__ import annotations

import subprocess
from pathlib import Path

import pytest

from loom_checker.trunk_sync import sync_reuse_problems

CHANGE_ID = "2026-01-02-sample"
CONTENT = "the change's own content differs from what was reviewed: "
OVERLAP = "the change and the trunk both changed "

OLD = "# Changelog\n\n## [1.0.0] — 2026-01-01 — First\n\n- Start.\n"
THEIRS = "## [1.1.0] — 2026-01-02 — Theirs\n\n- Trunk entry.\n\n"
OURS = "## [1.1.0] — 2026-01-02 — Ours\n\n- Since 1.1.0 the app greets.\n\n"
LOWER = THEIRS.replace("1.1.0", "1.0.5")
OURS_SYNCED = "## [1.2.0] — 2026-01-03 — Ours\n\n- Since 1.2.0 the app greets.\n\n"

BASE = {
    "app.py": "print('old')\n",
    "deps.txt": "requests==2.0.0\n",
    "other.py": "a = 1\n",
    "guide.md": "top\nmiddle\nbottom\n",
    "CHANGELOG.md": OLD,
    "plugin.json": '{"version": "1.0.0"}\n',
    "README.md": "Sample 1.0.0, lint 5.0.0.\nUsage: old\n",
    "table.md": "| sample | 1.0.0 |\n| other | old |\n",
    "setup.cfg": "yaml==1.1.0\nname = old\n",
    "changelog.py": "a = 1\nb = 2\n",
    "lint/CHANGELOG.md": "## [5.0.0] — 2026-01-01 — Lint\n",
    "pin.txt": "dep==1.0.0\nname = old\n",
}
REVIEWED = {
    **BASE,
    "setup.cfg": "yaml==1.1.0\nname = new\n",
    "app.py": "print('new')\n",
    "deps.txt": "requests==2.0.0\nyaml==6.0.0\n",
    "CHANGELOG.md": OLD.replace("## [1.0.0]", OURS + "## [1.0.0]"),
    "plugin.json": '{"version": "1.1.0"}\n',
    "README.md": "Sample 1.1.0, lint 5.0.0.\nUsage: new\n",
    "table.md": "| sample | 1.1.0 |\n| other | old |\n",
}
TRUNK = {
    **BASE,
    "other.py": "a = 1\nb = 2\n",
    "CHANGELOG.md": OLD.replace("## [1.0.0]", THEIRS + "## [1.0.0]"),
    "plugin.json": '{"version": "1.1.0"}\n',
    "README.md": "Sample 1.1.0, lint 5.0.1.\nUsage: old\n",
    "table.md": "| sample | 1.1.0 |\n| other | rewritten |\n",
    "lint/CHANGELOG.md": "## [5.0.1] — 2026-01-02 — Fix\n\n" + BASE["lint/CHANGELOG.md"],
}
SYNCED = {
    "app.py": REVIEWED["app.py"],
    "deps.txt": REVIEWED["deps.txt"],
    "other.py": TRUNK["other.py"],
    "guide.md": BASE["guide.md"],
    "CHANGELOG.md": OLD.replace("## [1.0.0]", OURS_SYNCED + THEIRS + "## [1.0.0]"),
    "plugin.json": '{"version": "1.2.0"}\n',
    "README.md": "Sample 1.2.0, lint 5.0.1.\nUsage: new\n",
    "table.md": "| sample | 1.2.0 |\n| other | rewritten |\n",
    "setup.cfg": REVIEWED["setup.cfg"],
    "changelog.py": BASE["changelog.py"],
    "lint/CHANGELOG.md": TRUNK["lint/CHANGELOG.md"],
    "pin.txt": BASE["pin.txt"],
}


class Executable(str):
    """File text committed with the executable bit."""


def git(repo: Path, *args: str) -> str:
    return subprocess.run(
        ["git", "-C", str(repo), *args], check=True, capture_output=True, text=True
    ).stdout.strip()


def commit(repo: Path, files: dict[str, str | None], *parents: str) -> str:
    """Commit exactly `files`; None leaves a path out."""
    git(repo, "read-tree", "--empty")
    git(repo, "clean", "-fdxq")
    for name, text in files.items():
        if text is not None:
            path = repo / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
            path.chmod(0o755 if isinstance(text, Executable) else 0o644)
    git(repo, "add", "-A")
    tree = git(repo, "write-tree")
    links = [part for parent in parents for part in ("-p", parent)]
    return git(repo, "commit-tree", tree, *links, "-m", "sample")


@pytest.fixture
def repo(tmp_path: Path) -> Path:
    subprocess.run(["git", "init", "-q", str(tmp_path)], check=True)
    git(tmp_path, "config", "user.email", "test@example.com")
    git(tmp_path, "config", "user.name", "Test")
    return tmp_path


def problems(repo: Path, reviewed: dict, trunk: dict, synced: dict) -> list[str]:
    fork = commit(repo, BASE)
    ours, theirs = commit(repo, reviewed, fork), commit(repo, trunk, fork)
    return sync_reuse_problems(
        repo, ours, theirs, commit(repo, synced, ours, theirs), CHANGE_ID
    )


RECORD = f"docs/loom/{CHANGE_ID}/attestation.json"


@pytest.mark.parametrize("reviewed, trunk, synced", [
    pytest.param(REVIEWED, TRUNK, SYNCED, id="renumbered-release-kept"),
    pytest.param(
        {**REVIEWED, "pin.txt": "dep==1.1.0\nname = old\n"},
        {**TRUNK, "pin.txt": "dep==1.0.0\nname = new\n"},
        {**SYNCED, "pin.txt": "dep==1.1.0\nname = new\n"},
        id="pin-that-moved-like-the-release-kept",
    ),
    pytest.param(
        REVIEWED,
        {**BASE, "CHANGELOG.md": OLD.replace("## [1.0.0]", LOWER + "## [1.0.0]"),
         "plugin.json": '{"version": "1.0.5"}\n'},
        {**REVIEWED, "CHANGELOG.md": OLD.replace("## [1.0.0]", OURS + LOWER + "## [1.0.0]")},
        id="release-above-the-trunk-release-kept",
    ),
    pytest.param(
        {**BASE, "app.py": "print('new')\n"},
        {**BASE, "other.py": "a = 2\n"},
        {**BASE, "app.py": "print('new')\n", "other.py": "a = 2\n", RECORD: "{}\n"},
        id="disjoint-sync-kept",
    ),
])
def test_unchanged_change_is_reusable(repo, reviewed, trunk, synced) -> None:
    assert problems(repo, reviewed, trunk, synced) == []


@pytest.mark.parametrize("reviewed, trunk, synced, expected", [
    pytest.param({}, {}, {"other.py": "a = 1\nb = 2\nc = 3\n"},
                 [CONTENT + "other.py"], id="smuggled-merge-edit"),
    pytest.param({}, {}, {"other.py": BASE["other.py"]},
                 [CONTENT + "other.py"], id="dropped-trunk-line"),
    pytest.param({}, {}, {"deps.txt": "requests==2.0.1\nyaml==6.0.0\n"},
                 [CONTENT + "deps.txt"], id="unpaired-version"),
    pytest.param({}, {}, {"README.md": "Sample 1.2.0, lint 5.0.0.\nUsage: new\n"},
                 [OVERLAP + "README.md"], id="dropped-trunk-version"),
    pytest.param({"deps.txt": "requests==2.0.1\n"}, {"deps.txt": "requests==2.0.0\nurllib3\n"},
                 {"deps.txt": "requests==2.0.0\nurllib3\n"},
                 [OVERLAP + "deps.txt"], id="dropped-own-version"),
    pytest.param({}, {}, {"app.py": Executable(REVIEWED["app.py"])},
                 [CONTENT + "app.py"], id="mode-change"),
    pytest.param({}, {}, {"app.py": None}, [CONTENT + "app.py"], id="deletion"),
    pytest.param({"guide.md": "TOP\nmiddle\nbottom\n"}, {"guide.md": "top\nmiddle\nBOTTOM\n"},
                 {"guide.md": "TOP\nmiddle\nBOTTOM\n"},
                 [OVERLAP + "guide.md"], id="pr-220-refused"),
    pytest.param({}, {}, {"CHANGELOG.md": SYNCED["CHANGELOG.md"].replace("greets", "greets twice")},
                 [OVERLAP + name for name in ("CHANGELOG.md", "README.md", "plugin.json", "table.md")],
                 id="extra-changelog-text"),
    pytest.param({"CHANGELOG.md": REVIEWED["CHANGELOG.md"].replace("- Since", "### Needs requests 2.0.0\n\n- Since")},
                 {},
                 {"CHANGELOG.md": SYNCED["CHANGELOG.md"].replace("- Since", "### Needs requests 2.0.1\n\n- Since")},
                 [OVERLAP + name for name in ("CHANGELOG.md", "README.md", "plugin.json", "table.md")],
                 id="version-in-other-heading"),
    pytest.param({"deps.txt": "requests==2.1.0\n"}, {"deps.txt": "requests==3.0.0\n"},
                 {"deps.txt": "requests==2.1.0\n"},
                 [OVERLAP + "deps.txt"], id="same-pin-moved-by-both"),
    pytest.param({"deps.txt": "requests==2.1.0\n"}, {"deps.txt": "requests==2.0.0\nyaml==2.1.0\n"},
                 {"deps.txt": "requests==2.0.0\nyaml==2.1.0\n"},
                 [OVERLAP + "deps.txt"], id="dropped-own-version-seen-elsewhere"),
    pytest.param({"deps.txt": "requests==2.0.0\nyaml==2.0.0\n"}, {"deps.txt": "requests==2.0.1\n"},
                 {"deps.txt": "requests==2.0.0\nyaml==2.0.0\n"},
                 [OVERLAP + "deps.txt"], id="dropped-trunk-version-repeated-by-change"),
    pytest.param({}, {}, {"setup.cfg": "yaml==1.2.0\nname = new\n"},
                 [CONTENT + "setup.cfg"], id="untouched-pin-renumbered-as-release"),
    pytest.param({"changelog.py": "a = 1\nours = 0\nb = 2\n"}, {"changelog.py": "theirs = 0\na = 1\nb = 2\n"},
                 {"changelog.py": "theirs = 0\na = 1\nours = 0\nb = 2\n"},
                 [OVERLAP + "changelog.py"], id="code-named-changelog"),
    pytest.param({}, {},
                 {"CHANGELOG.md": OLD.replace("## [1.0.0]", THEIRS.replace("- Trunk", OURS_SYNCED + "- Trunk") + "## [1.0.0]")},
                 [OVERLAP + name for name in ("CHANGELOG.md", "README.md", "plugin.json", "table.md")],
                 id="own-section-splits-trunk-entry"),
    pytest.param({"app.py": "print('new')\n# since 1.1.0\n"}, {}, {"app.py": "print('new')\n# since 1.2.0\n"},
                 [CONTENT + "app.py"], id="added-line-renumbered"),
    pytest.param({}, {"setup.cfg": "yaml==1.3.0\nname = old\n"}, {"setup.cfg": "yaml==1.3.0\nname = new\n"},
                 [OVERLAP + "setup.cfg"], id="trunk-pin-in-file-both-changed"),
    pytest.param({"plugin.json": REVIEWED["plugin.json"] + BASE["plugin.json"]}, {},
                 {"plugin.json": SYNCED["plugin.json"] + BASE["plugin.json"]},
                 [OVERLAP + "plugin.json"], id="dropped-trunk-version-under-look-alike-line"),
    pytest.param({}, {},
                 {"CHANGELOG.md": OLD.replace("## [1.0.0]", OURS + THEIRS + "## [1.0.0]"),
                  "plugin.json": REVIEWED["plugin.json"], "table.md": TRUNK["table.md"],
                  "README.md": "Sample 1.1.0, lint 5.0.1.\nUsage: new\n"},
                 [OVERLAP + name for name in ("CHANGELOG.md", "README.md", "plugin.json", "table.md")],
                 id="release-left-at-trunk-number"),
    pytest.param({},
                 {"CHANGELOG.md": TRUNK["CHANGELOG.md"].replace("1.1.0", "2.0.0"),
                  "plugin.json": '{"version": "2.0.0"}\n', "table.md": "| sample | 2.0.0 |\n| other | rewritten |\n",
                  "README.md": "Sample 2.0.0, lint 5.0.1.\nUsage: old\n"},
                 {"CHANGELOG.md": SYNCED["CHANGELOG.md"].replace("## [1.1.0]", "## [2.0.0]")},
                 [OVERLAP + name for name in ("CHANGELOG.md", "README.md", "plugin.json", "table.md")],
                 id="release-below-trunk-release"),
    pytest.param({}, {"plugin.json": '{"version-file": "V"}\n{"name": "other"}\n{"version": "1.0.0"}\n'},
                 {"plugin.json": '{"version-file": "V"}\n{"name": "other"}\n{"version": "1.2.0"}\n'},
                 [OVERLAP + "plugin.json"], id="release-put-on-another-package"),
    pytest.param({}, {}, {"plugin.json": REVIEWED["plugin.json"]},
                 [OVERLAP + "plugin.json"], id="version-file-left-behind-its-changelog"),
    pytest.param({"pin.txt": "dep==1.1.0\nname = old\n"}, {}, {"pin.txt": "dep==1.2.0\nname = old\n"},
                 [CONTENT + "pin.txt"], id="pin-that-moved-like-the-release-renumbered"),
    pytest.param({}, {name: BASE[name] for name in ("CHANGELOG.md", "plugin.json", "README.md", "table.md")},
                 {**{name: REVIEWED[name] for name in ("plugin.json", "README.md", "table.md")},
                  "CHANGELOG.md": REVIEWED["CHANGELOG.md"].replace("1.1.0", "1.2.0")},
                 [CONTENT + "CHANGELOG.md"], id="changelog-alone-renumbered-without-trunk-release"),
])
def test_other_difference_is_refused(repo, reviewed, trunk, synced, expected) -> None:
    result = problems(
        repo, {**REVIEWED, **reviewed}, {**TRUNK, **trunk}, {**SYNCED, **synced}
    )

    assert result == expected


def test_sync_without_a_change_on_top_of_the_trunk_is_refused(repo) -> None:
    fork = commit(repo, BASE)
    reviewed = commit(repo, REVIEWED, fork)
    landed = commit(repo, TRUNK, reviewed)
    aside = commit(repo, TRUNK, fork)
    empty = commit(repo, BASE, fork)

    for ours, trunk, head, reason in [
        (reviewed, landed, landed, "already part of the trunk"),
        (reviewed, aside, reviewed, "does not contain the trunk commit"),
        (reviewed, aside, aside, "does not contain the reviewed commit"),
        (empty, aside, commit(repo, TRUNK, empty, aside), "changes no file"),
        ("0" * 40, aside, aside, "not a commit"),
    ]:
        [problem] = sync_reuse_problems(repo, ours, trunk, head, CHANGE_ID)
        assert reason in problem
