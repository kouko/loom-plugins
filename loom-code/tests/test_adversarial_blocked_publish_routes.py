"""Adversarial probes for `2026-09-18-blocked-publish-names-the-legal-routes`.

The `push` refusal, its route tails and the hook's PR-body reader were removed
by `2026-09-22-publication-floor-moves-to-github` (plan W1-03); the probes
that attacked them went with them. What remains probes `land`, `publish`, the
ship prose and the remote-default resolver.

The change appends one shared sentence (`push.PUBLICATION_ROUTES`) to the two
refusals that fire when a branch carries no single attestation -- the push /
publish gate and `land`'s earlier acceptor-derivation refusal -- and adds an
advisory rule to the ship station's prose. Two halves are attacked here:

* the gate must not have moved: same exit code, same rule id, the same number
  of `BLOCK ` lines, and the original reason still the literal prefix; and
* the routes the new sentence names must be routes that actually work.

Probes named `probe_...` that pass are attacks the change repelled. Probes
carrying `pytest.mark.xfail(strict=True)` are confirmed defects: the body
asserts what the refusal text promises, it does not hold today, and the strict
marker turns the probe red the moment the promise becomes true so the marker is
removed with the defect. No product code, existing test or record is touched by
this module.

The module carries no marker now -- every finding it recorded (F1 through F13)
was closed, and each probe stayed as the regression for its own finding. Two
were re-aimed rather than converted, because the fix answered the finding in a
way the probe had not demanded; each says so in its own docstring rather than
here. A marker must fail at its own assertion and not in fixture setup: the F6
probe once died in `git switch` and recorded that instead, so a new marker is
read under `--runxfail` before it is trusted.

Probes that neither pass on a promise nor carry a marker say "recorded, not
scored" in their first line. They are measurements of a boundary the change
chose and the reader should be able to see -- what a forged ref still costs,
what half of a finding a fix did not reach -- and they assert the behaviour
they describe, so a boundary that moves is caught rather than silently
outgrowing its own docstring.
"""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys
from pathlib import Path

import pytest

import test_ship_station_text as ship_text
from loom_checker.intent_state import remote_default_snapshot

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
CHECKER = SCRIPTS / "loom_checker.py"
SESSION = "adversarial-blocked-publish-routes"

# `land` no longer counts attestations: on these fixtures (branch `feature`, no
# intent in the delta) it refuses because the change is unidentified, whatever
# the attestation count. The text is identify_change's, restated here.
LAND_UNIDENTIFIED = (
    "cannot identify the change: branch 'feature' names no committed intent and "
    "the branch delta carries 0 intent files; rename the branch to "
    "<type>/<change-id> or commit the intent docs/loom/intent/<change-id>.md"
)


def _git(repo: Path, *args: str) -> str:
    return subprocess.run(["git", "-C", str(repo), *args], check=True,
                          capture_output=True, text=True).stdout.strip()


def _env() -> dict[str, str]:
    env = dict(os.environ)
    env["CLAUDE_CODE_SESSION_ID"] = SESSION
    env["CLAUDE_CODE_SESSION_ATTENDED"] = "1"
    return env


def _checker(repo: Path, argv: list[str], stdin: str = "") -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, str(CHECKER), *argv], cwd=str(repo),
                          capture_output=True, text=True, env=_env(), input=stdin)


def _repo(root: Path, name: str, change_ids: tuple[str, ...] = ()) -> Path:
    """A branch whose delta carries one attestation file per change id."""
    repo = root / name
    repo.mkdir(parents=True)
    _git(repo, "init", "-q", "-b", "main")
    _git(repo, "config", "user.email", "t@example.com")
    _git(repo, "config", "user.name", "T")
    (repo / "file.txt").write_text("content\n", encoding="utf-8")
    _git(repo, "add", ".")
    _git(repo, "commit", "-q", "-m", "initial")
    _git(repo, "switch", "-q", "-c", "feature")
    _git(repo, "remote", "add", "origin", "git@github.com:example/project.git")
    for change_id in change_ids:
        target = repo / "docs" / "loom" / change_id / "attestation.json"
        target.parent.mkdir(parents=True)
        target.write_text(json.dumps({"change_id": change_id}), encoding="utf-8")
    if change_ids:
        _git(repo, "add", ".")
        _git(repo, "commit", "-q", "-m", "attest")
    return repo


def _blocks(stderr: str, *, advice: bool = False) -> list[tuple[str, str]]:
    out = []
    lines = stderr.splitlines()
    if advice:
        assert lines[-1].startswith("Suggested next step: ")
        assert lines[-1].removeprefix("Suggested next step: ").strip()
        assert stderr.count("Suggested next step:") == 1
        lines = lines[:-1]
    for line in lines:
        assert line.startswith("BLOCK "), f"stderr line is not a BLOCK line: {line!r}"
        rule, _sep, reason = line.removeprefix("BLOCK ").partition(": ")
        out.append((rule, reason))
    return out


# --------------------------------------------------------------------------
# Half one: the gate must not have moved.
# --------------------------------------------------------------------------


@pytest.mark.parametrize("count", [0, 2, 3])
def test_probe_land_refusal_keeps_rule_exit_and_reason_prefix(tmp_path, count) -> None:
    """Attack: the same, through `land`'s own earlier refusal site. `land` no
    longer refuses on the attestation count; what remains is its unidentified-
    change refusal, under the same rule id and exit code."""
    ids = tuple(f"2026-09-18-change-{index}" for index in range(count))
    result = _checker(_repo(tmp_path, f"land{count}", ids),
                      ["land", "--accepted-by", "kouko"])
    assert result.returncode == 1
    assert _blocks(result.stderr, advice=True) == [("land.merge", LAND_UNIDENTIFIED)]


# --------------------------------------------------------------------------
# Half three: the ship prose must not become a gate.
# --------------------------------------------------------------------------


def test_probe_gate_open_marker_grammar_is_narrow() -> None:
    """Attack: hide the rule behind a gate comment the counter cannot parse.

    Repelled, not by the counter but by the grammar above it: AGENTS.md
    declares `<!-- gate: <id> -->` as the marker, so a comment outside that
    grammar is not a gate anywhere in this repository either, and a reader
    following the declared grammar reaches the same answer the counter does."""
    for marker in ("<!-- gate: ship.no-handover (advisory) -->",
                   "<!-- gate:ship no-handover -->"):
        text = f"{marker}\n{ship_text.NO_HANDOVER}\n<!-- /gate -->\n"
        assert not ship_text._gate_regions(text)


SHIP_RULE_SENTENCE = re.search(
    r"[^.]*" + re.escape(ship_text.NO_HANDOVER) + r"[^.]*\.",
    " ".join(ship_text._procedure("open").split()),
)


def test_probe_ship_prose_does_not_promise_routes_the_refusal_may_not_name() -> None:
    """Attack: reach a state where the station's instruction cannot be carried
    out. The checker learnt that a count above one has no route; the prose had
    to learn it too.

    F7a's marker is gone: `eabbe2c0` scoped the routes to the branch that
    attests nothing. The probe stays as the regression, and reads the property
    rather than the old literal -- an unconditional promise reworded would
    otherwise walk straight past it. The split is computed here rather than
    imported from the station's own test, so the two cannot drift into agreeing
    about a sentence the checker contradicts."""
    assert SHIP_RULE_SENTENCE, "the no-handover sentence is missing from the station"
    sentence = SHIP_RULE_SENTENCE.group(0)
    unconditional = re.split(r"\s+[—-]\s+", sentence, maxsplit=1)[0].lower()
    for promise in ("route", "closing-review", "step selection"):
        assert promise not in unconditional, (
            f"ship §3 promises {promise!r} for any refusal, while the checker "
            f"names routes for one attestation count only: {sentence}"
        )


# --------------------------------------------------------------------------
# Half six: the body the hook now reads. The gate's guarantee is only as good
# as its agreement with the bytes `gh` will actually send, so every probe here
# asks whether the two can be made to differ.
# --------------------------------------------------------------------------


def test_probe_publish_refuses_a_body_that_is_not_a_regular_file(tmp_path) -> None:
    """Control for F10: the route that has a guard. `publish` exits 2 on the
    same path before reading a byte, which is the guard the hook route lacks."""
    if not hasattr(os, "mkfifo"):
        pytest.skip("needs FIFOs")
    repo = _repo(tmp_path, "fiforepo")
    fifo = tmp_path / "publish-fifo.md"
    os.mkfifo(fifo)
    result = _checker(repo, ["open-pr", "--title", "t",
                             "--body-file", str(fifo), "--confirm-authorized"])
    assert result.returncode == 2
    assert "--body-file is not a readable file" in result.stderr


# --------------------------------------------------------------------------
# Half ten: the resolver itself. `0072b5f8` put `remote_default_snapshot` where
# a literal pair of names used to be, so the third fact now rests on whatever
# `refs/remotes/origin/HEAD` happens to say. A ref is a file; files go wrong in
# ways a hardcoded string cannot. Both directions are attacked -- a broken ref
# that makes a landed branch look unpublished, and a ref that makes an
# unpublished branch look landed.
# --------------------------------------------------------------------------


@pytest.mark.parametrize("remote", [
    "", "-", "--upload-pack=touch /tmp/pwned", "origin main", "origin/../../etc",
    "ori gin", "..", "origin\n", "origin;id",
])
def test_probe_resolver_refuses_a_remote_name_that_is_not_a_literal(tmp_path, remote) -> None:
    """Attack the one argument the resolver takes. No caller in this change
    passes a non-default remote today, which is exactly why the guard is worth
    a probe now rather than after someone wires a configurable one to it.

    The guard answers before any git runs, so nothing reaches argv, and it
    answers in the same three-tuple shape as every other failure -- no
    exception, no ref, no snapshot, and a reason that says which name it was."""
    repo = _repo(tmp_path, "remote-name")
    ref, snapshot, error = remote_default_snapshot(repo, remote)
    assert ref is None and snapshot is None, (ref, snapshot)
    assert "is not a safe literal" in error, error
    assert repr(remote) in error, error
