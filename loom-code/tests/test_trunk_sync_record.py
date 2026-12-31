"""Keeping a review record across a trunk sync, from the CLI to its validation.

The repository is real: a finalized change, a trunk that moves on, a merge, and
`finalize-review --after-sync` over the result. The change is narrow, so its
record holds with one reviewer only while its own delta is judged, not the trunk's.
"""
# concern: A record that only claims to fit the synced content must never read as valid.
from __future__ import annotations

import io
import json
import re
import shutil
import subprocess
import sys
from functools import cache
from pathlib import Path

import pytest

from git_exec import run_git
from loom_checker import helpers, trunk_sync
from loom_checker.attestation import validate_attestation
from loom_checker.command_handlers.finalize import cmd_finalize_review
from loom_checker.intent_state import intent_delivery_state
from loom_checker.verification import verification_status
from test_selection_finalize import (
    CHANGE, CHECKER, PASSING, commit_all, finalize, git, make_reported_repo, review_input,
    reviewed_input, unlogged, written,
)

RECORD = f"docs/loom/{CHANGE}/attestation.json"
REPORT = f"docs/loom/{CHANGE}/acceptance-test-report.md"
KICKOFF = "docs/loom/KICKOFF-DEFAULTS.md"
# The trunk also changes the package command, so the suite of the combined
# content is the one the synced commit declares.
TRUNK = {
    KICKOFF: "- package-tests: python3 suite.py — moved (2026-12-30)\n",
    "suite.py": "",
    "other.py": "OTHER = 1\n",
}
CLASHING = {**TRUNK, "suite.py": "from pathlib import Path\nassert not Path('docs/guide.md').exists()\n"}


def write(repo: Path, files: dict[str, str]) -> None:
    for name, text in files.items():
        (repo / name).parent.mkdir(parents=True, exist_ok=True)
        (repo / name).write_text(text, encoding="utf-8")


def reviewed_repo(tmp_path: Path) -> Path:
    """A finalized guide with one UI flow, reviewed by one reviewer."""
    repo = make_reported_repo(tmp_path, unlogged(*PASSING[:1]))
    write(repo, {f"docs/loom/{CHANGE}/spec.md": "# Spec\n\n## UI flows\n- UI-1 run → greets\n"})
    tested = commit_all(repo, "number the flow")
    report = (repo / REPORT).read_text(encoding="utf-8") + "| UI-1 | a | works | ok | — |\n"
    write(repo, {REPORT: re.sub(r"(project at )[0-9a-f]+", rf"\g<1>{tested}", report)})
    commit_all(repo, "report the flow")
    result = finalize(repo, review_input(tmp_path, PASSING[:1], []))
    assert result.returncode == 0, result.stderr
    commit_all(repo, "record")
    return repo


def sync(repo: Path, files: dict[str, str], *merge: str) -> None:
    """Land `files` on the trunk and merge it into the change with the options `merge`."""
    git(repo, "switch", "-q", "main")
    write(repo, files)
    commit_all(repo, "trunk moves on")
    git(repo, "switch", "-q", "feature")
    git(repo, "merge", "-q", "--no-edit", *merge, "main")


def checker(repo: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(CHECKER), *args], capture_output=True, text=True, cwd=repo)


def after_sync(repo: Path, **fields) -> subprocess.CompletedProcess:
    """Record a passing check of the combined content at HEAD."""
    source = repo.parent / "check.json"
    source.write_text(json.dumps({
        "agent": "tester", "vendor": "anthropic", "model": "m",
        "checked_commit": git(repo, "rev-parse", "HEAD"), "verdict": "PASS",
        "summary": "compared the guide with the new trunk rule",
        "findings": [{"severity": "nit", "anchor": "other.py:1", "text": "short", "fix": "rename"}],
        "acceptance": [{"acceptance": row["acceptance"], "status": "unaffected"}
                       for row in written(repo)["acceptance_status"]], **fields,
    }), encoding="utf-8")
    return checker(repo, "finalize-review", CHANGE, "--after-sync", "--input", str(source))


@pytest.fixture(scope="module")
def reviewed(tmp_path_factory) -> Path:
    return reviewed_repo(tmp_path_factory.mktemp("reviewed"))


@pytest.fixture(scope="module")
def recorded(reviewed: Path, tmp_path_factory) -> Path:
    """The change after one sync, with its reuse recorded and committed."""
    repo = tmp_path_factory.mktemp("recorded") / "repo"
    shutil.copytree(reviewed, repo)
    sync(repo, TRUNK)
    result = after_sync(repo)
    assert result.returncode == 0, result.stderr
    commit_all(repo, "keep the review")
    return repo


@pytest.fixture(scope="module")
def reads():
    """`run_git` answering a repeated read once, for the `recorded` repository
    whose HEAD is the same at every judgement."""
    return cache(run_git)


def read_once(monkeypatch, reads) -> None:
    for module in (helpers, trunk_sync):
        monkeypatch.setattr(module, "run_git", reads)


@pytest.fixture
def copy(tmp_path: Path):
    return lambda source: Path(shutil.copytree(source, tmp_path / "repo"))


# A1 positive: synced-record-valid; A2 positive: suite-pass-recorded;
# A3 positive: original-record-intact
def test_synced_record_is_valid(reviewed: Path, recorded: Path, monkeypatch, reads) -> None:
    read_once(monkeypatch, reads)
    record = written(recorded)
    kept = record.pop("trunk_sync")
    assert record == written(reviewed)
    assert kept["execution"]["command"] == "python3 suite.py"
    assert verification_status(recorded, CHANGE) == "valid"

    monkeypatch.chdir(recorded)
    out, err = io.StringIO(), io.StringIO()
    assert cmd_finalize_review([CHANGE, "--after-sync", "--check"], out, err) == 0, err.getvalue()

    assert out.getvalue().splitlines()[1:] == [
        f"reviewed commit: {git(reviewed, 'rev-parse', 'HEAD~1')}",
        f"trunk commit: {git(recorded, 'rev-parse', 'main')}",
        f"head commit: {git(recorded, 'rev-parse', 'HEAD')}",
        "paths the trunk brought in:", f"  {KICKOFF}", "  other.py", "  suite.py"]
    assert git(recorded, "status", "--porcelain") == ""


def test_check_record_holds_no_private_name(reviewed: Path, copy) -> None:
    repo = copy(reviewed)
    sync(repo, {"other.py": "OTHER = 1\n"})
    refused = after_sync(repo, agent="/home/alice/tester")
    assert refused.returncode == 1 and "short name" in refused.stderr
    result = after_sync(repo, model="http://10.0.0.5/qwen3", vendor="/home/alice")
    assert result.returncode == 0, result.stderr
    check = written(repo)["trunk_sync"]["check"]
    assert (check["vendor"], check["model"]) == ("address hidden", "address hidden")


# A1 boundary: second-trunk-update
def test_second_trunk_update_is_stale_until_redone(recorded: Path, copy, monkeypatch) -> None:
    repo = copy(recorded)
    first = written(repo)["trunk_sync"]
    sync(repo, {"other.py": "OTHER = 2\n"})
    read_once(monkeypatch, cache(run_git))
    assert verification_status(repo, CHANGE).startswith("stale (")

    result = after_sync(repo)

    assert result.returncode == 0, result.stderr
    commit_all(repo, "keep the review again")
    read_once(monkeypatch, cache(run_git))
    assert verification_status(repo, CHANGE) == "valid"
    assert written(repo)["trunk_sync"]["content_digest"] != first["content_digest"]

    git(repo, "update-ref", "refs/remotes/origin/main", "HEAD")
    git(repo, "symbolic-ref", "refs/remotes/origin/HEAD", "refs/remotes/origin/main")
    assert intent_delivery_state(repo, CHANGE)[0] == "delivered"


# A record without `trunk_sync` fits any head whose content is the reviewed one,
# so what became of the trunk's own work decides.
@pytest.mark.parametrize("files, merge, status", [
    pytest.param(TRUNK, ["-s", "ours"],
                 f"stale (the trunk changed {KICKOFF} after the review, but this commit does not "
                 "hold the trunk's version)", id="trunk-work-undone"),
    pytest.param({"docs/guide.md": None}, [], "valid", id="trunk-landed-part-of-the-change"),
    pytest.param({REPORT: "early\n"}, ["-X", "ours"], "valid", id="trunk-changed-only-the-report"),
])
def test_unchanged_content_after_a_trunk_update(reviewed: Path, copy, files, merge, status) -> None:
    repo = copy(reviewed)
    sync(repo, {name: (reviewed / name).read_text(encoding="utf-8") if text is None else text
                for name, text in files.items()}, *merge)

    assert verification_status(repo, CHANGE) == status


def show_both_models(repo: Path) -> None:
    text = (repo / REPORT).read_text(encoding="utf-8")
    write(repo, {REPORT: text.replace(unlogged(PASSING[0]), unlogged(*PASSING))})
    commit_all(repo, "a second reviewer")


def test_finalize_undone_trunk_stays_stale(reviewed: Path, copy, tmp_path: Path) -> None:
    """Verdicts given before the merge cannot renew the record of a head that undid the trunk."""
    repo = copy(reviewed)
    show_both_models(repo)
    source = reviewed_input(repo, review_input(tmp_path, PASSING, [{"no_program": "guide only"}]))
    sync(repo, TRUNK, "-s", "ours")
    assert verification_status(repo, CHANGE).startswith("stale (the trunk changed")

    checker(repo, "finalize-review", CHANGE, "--input", str(source))
    git(repo, "add", ".")
    git(repo, "commit", "-q", "--allow-empty", "-m", "record again")

    assert verification_status(repo, CHANGE).startswith("stale (the trunk changed")


def test_finalize_refuses_acceptance_from_before_an_undone_trunk(
    reviewed: Path, copy, tmp_path: Path,
) -> None:
    """New verdicts do not help while the acceptance test is of the earlier commit."""
    repo = copy(reviewed)
    show_both_models(repo)
    sync(repo, TRUNK, "-s", "ours")

    result = finalize(repo, review_input(tmp_path, PASSING, [{"no_program": "guide only"}]))

    assert result.returncode == 1
    assert f"BLOCK push.attestation: the trunk changed {KICKOFF}" in result.stderr
    assert git(repo, "status", "--porcelain") == ""


@pytest.mark.parametrize("merge, kept, status", [
    pytest.param([], 0, "stale (attestation functional content digest", id="honest-update"),
    pytest.param(["-s", "ours"], 1, "stale (the trunk changed", id="undone-update"),
])
def test_trunk_named_otherwise_is_the_remote_default(reviewed: Path, copy, merge, kept, status) -> None:
    """The branch is pushed, so its upstream is its own copy, which is not the trunk."""
    repo = copy(reviewed)
    sync(repo, TRUNK, *merge)
    git(repo, "remote", "add", "origin", str(repo))
    git(repo, "update-ref", "refs/remotes/origin/develop", "main")
    git(repo, "symbolic-ref", "refs/remotes/origin/HEAD", "refs/remotes/origin/develop")
    git(repo, "branch", "-q", "-D", "main")
    git(repo, "update-ref", "refs/remotes/origin/feature", "HEAD")
    git(repo, "branch", "-q", "--set-upstream-to=origin/feature")

    assert verification_status(repo, CHANGE, base="origin/develop").startswith(status)
    result = checker(repo, "finalize-review", CHANGE, "--after-sync", "--check")
    assert result.returncode == kept, result.stderr


def test_release_merge_undone_stays_stale(reviewed: Path, copy) -> None:
    """The branch tracks the release branch it was cut from, not the remote's default branch."""
    repo = copy(reviewed)
    git(repo, "remote", "add", "origin", str(repo))
    git(repo, "update-ref", "refs/remotes/origin/develop", "main")
    git(repo, "symbolic-ref", "refs/remotes/origin/HEAD", "refs/remotes/origin/develop")
    sync(repo, TRUNK, "-s", "ours")
    git(repo, "update-ref", "refs/remotes/origin/release", "main")
    git(repo, "branch", "-q", "-D", "main")
    git(repo, "branch", "-q", "--set-upstream-to=origin/release")

    assert verification_status(repo, CHANGE).startswith("stale (the trunk changed")


# A2 negative: suite-failure-no-record
def test_failing_suite_leaves_the_record_alone(reviewed: Path, copy) -> None:
    repo = copy(reviewed)
    sync(repo, CLASHING)
    before = (repo / RECORD).read_bytes()

    result = after_sync(repo)

    assert result.returncode == 1 and "complete closing review" in result.stderr, result.stderr
    assert (repo / RECORD).read_bytes() == before and git(repo, "status", "--porcelain") == ""


def test_check_names_every_missing_part(reviewed: Path, copy) -> None:
    repo = copy(reviewed)
    (repo / RECORD).unlink()
    commit_all(repo, "drop the record")
    write(repo, {"scratch.txt": "x\n"})

    result = checker(repo, "finalize-review", CHANGE, "--after-sync", "--check")

    assert result.returncode == 1, result.stderr
    assert result.stderr.startswith("BLOCK finalize.trunk-sync: 1 uncommitted file")
    assert "BLOCK finalize.trunk-sync: there is no committed" in result.stderr


def put(*path, value):
    """An edit that sets one value inside the record's `trunk_sync`."""
    def edit(repo: Path, record: dict) -> None:
        target = record["trunk_sync"]
        for key in path[:-1]:
            target = target[key]
        target[path[-1]] = value(repo) if callable(value) else value
    return edit


def original(**values):
    """An edit of the reviewed record itself."""
    return lambda repo, record: record.update(
        {key: value(repo) if callable(value) else value for key, value in values.items()})


def file(name: str, old: str, new: str):
    """An edit of a committed file, made under the untouched record."""
    def edit(repo: Path, _record: dict) -> None:
        text = (repo / name).read_text(encoding="utf-8")
        assert old in text
        write(repo, {name: text.replace(old, new)})
    return edit


def commit_named(name: str):
    return lambda repo: git(repo, "rev-parse", name)


def old_command(_repo: Path, record: dict) -> None:
    record["trunk_sync"]["execution"] = record["executions"][0]


WORKS = [{"acceptance": 1, "status": "works"}, {"acceptance": "UI-1", "status": "works"}]
IMPORTANT = {"severity": "important", "anchor": "a:1", "text": "t", "fix": "f"}


# A3 negative: forged-reuse-claims
@pytest.mark.parametrize("edit, reason", [
    pytest.param(put("content_digest", value="0" * 40), "trunk_sync content digest", id="digest"),
    pytest.param(put("execution", "result", value="fail"),
                 "non-passing execution", id="failed-suite"),
    pytest.param(put("execution", "command_digest", value="0" * 64),
                 "command digest", id="command-digest"),
    pytest.param(put("execution", "kind", value="adversarial"),
                 "no package-tests execution", id="execution-kind"),
    pytest.param(old_command, "declared package command", id="undeclared-command"),
    pytest.param(put("execution", value=[]), "no package-tests execution", id="execution-type"),
    pytest.param(put("check", "verdict", value="PASS_WITH_NOTES"),
                 "verdict is not PASS", id="verdict"),
    pytest.param(put("check", "agent", value=" "), "nonblank agent", id="blank-agent"),
    pytest.param(put("check", "findings", value=[IMPORTANT]), "not a nit", id="important-finding"),
    pytest.param(put("check", "findings", value=[{**IMPORTANT, "severity": []}]),
                 "findings must be a list", id="severity-type"),
    pytest.param(put("check", "findings", value=[None]),
                 "findings must be a list", id="finding-type"),
    pytest.param(put("check", "acceptance", value=WORKS[:1]),
                 "cover exactly", id="missing-acceptance"),
    pytest.param(put("check", "acceptance", value=[*WORKS, {"acceptance": 2, "status": "works"}]),
                 "cover exactly", id="invented-acceptance"),
    pytest.param(put("check", "acceptance", value=[*WORKS, WORKS[0]]),
                 "cover exactly", id="repeated-acceptance"),
    pytest.param(put("check", "acceptance", 0, "status", value="partly"),
                 "works or unaffected", id="partly"),
    pytest.param(put("check", "acceptance", 0, "status", value={}),
                 "works or unaffected", id="status-type"),
    pytest.param(put("check", "acceptance", 0, "acceptance", value=True),
                 "works or unaffected", id="boolean-acceptance"),
    pytest.param(put("check", "acceptance", 0, "acceptance", value=10 ** 4000),
                 "cover exactly", id="long-number"),
    pytest.param(put("check", "checked_commit", value=commit_named("main")),
                 "checked_commit", id="commit-elsewhere"),
    pytest.param(put("check", "checked_commit", value=["a"]), "checked_commit", id="commit-type"),
    pytest.param(put("check", "note", value="x"), "exactly the keys", id="extra-check-key"),
    pytest.param(put("extra", value=None), "malformed", id="extra-key"),
    pytest.param(original(trunk_sync=None), "malformed", id="null-claim"),
    pytest.param(original(verdicts=[dict(PASSING[0], verdict="NEEDS_REVISION")]),
                 "non-passing reviewer verdict", id="original-verdict"),
    pytest.param(original(verdicts=[dict(PASSING[0], verdict=[])]),
                 "cannot be checked", id="original-verdict-type"),
    pytest.param(original(verdicts=[{"verdict": "PASS"}]), "one distinct reviewers", id="dropped-reviewer"),
    pytest.param(original(reviewed_commit=commit_named("HEAD")),
                 "content digest", id="reviewed-commit-synced"),
    pytest.param(original(reviewed_commit="feature"),
                 "no reviewed commit", id="reviewed-commit-name"),
    pytest.param(original(tested_commit=commit_named("HEAD")),
                 "functional content differs", id="tested-commit"),
    pytest.param(file("docs/guide.md", "guide", "other guide"),
                 "differs from what was reviewed: docs/guide.md", id="functional-edit"),
    pytest.param(file(REPORT, "| works | it is", "| partly | it is"),
                 "does not match the current report", id="report-verdict"),
    pytest.param(file(REPORT, "project at ", "project at 0"), "Tried-on", id="report-provenance"),
])
def test_forged_reuse_claim_is_refused(recorded: Path, monkeypatch, reads, edit, reason) -> None:
    read_once(monkeypatch, reads)
    record = written(recorded)
    head = git(recorded, "rev-parse", "HEAD")
    edit(recorded, record)
    if git(recorded, "status", "--porcelain"):
        # A file edit is judged as a commit of its own; HEAD goes back at once.
        forged = commit_all(recorded, "forge")
        git(recorded, "reset", "-q", "--hard", head)
        head = forged

    [(rule, problem)] = validate_attestation(recorded, head, CHANGE, record)

    assert rule == "push.attestation" and reason in problem


def test_unreadable_number_is_stale(recorded: Path, copy) -> None:
    repo = copy(recorded)
    write(repo, {RECORD: json.dumps(written(repo)).replace(": 1,", f": {'9' * 5000},")})
    commit_all(repo, "forge")

    assert verification_status(repo, CHANGE) == "stale (attestation is not readable JSON)"
