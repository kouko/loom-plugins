# concern: A close-out could merge a change whose verification never passed, because only prose stood between the request and the merge.
"""`land --accepted-by <name> --close-out`: the merge a close-out request
runs refuses, before any remote call, unless the verification status of the
committed content is `valid` and the committed acceptance test report has
`works` in every Verdict row, lists no open question and states no change to
existing data. Without a report, only a committed instruction to skip the
acceptance test, or a delta narrow enough that the review policy skips it,
lets the merge go on.

Reuses the land merge fixtures: the repository is real, every git and gh
network call goes through the recorded fake.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import pytest
import test_verification_status as verification_fixtures
from loom_checker import digest
from loom_checker.helpers import load_manifest
from test_land_merge import git, invoke, no_merge

NOTHING_DATA = "Nothing — it only touched files this change created."


def report(verdicts=("works", "works"), *, ui=None, data=NOTHING_DATA, questions="Nothing."):
    """The template's report; `ui` adds a UI-flow row with that verdict."""
    rows = "\n".join(f"| {n} | Line {n} | {v} | It did what line {n} asks. | — |"
                     for n, v in enumerate(verdicts, start=1))
    if ui is not None:
        rows += f"\n| UI-1 | The settings flow | {ui} | It did what the flow asks. | — |"
    return (
        "# Change — what I tried and what happened\n\n"
        "Tried on 2026-12-21, in a clean copy of the project at abc1234.\n\n"
        "## What you asked for, one line at a time\n\n"
        "| # | What you asked for | Verdict | What happened | Re-run |\n"
        "|---|---|---|---|---|\n"
        f"{rows}\n\n"
        "## 對你既有的資料做了什麼 (what this did to data you already had)\n\n"
        f"{data}\n\n"
        "## I decided for you\n\nNothing — every choice was either yours or forced.\n\n"
        "## Steps you told me to skip\n\nNothing — no step was skipped.\n\n"
        f"## Things I am not sure you want\n\n{questions}\n"
    )


def prepare(*, text=None, code=True, risks="", attestation=None, valid=True, record=None):
    """A committed change: a report when `text` is given, a production file
    (so the delta is not narrow) unless `code` is False, plan Risks lines,
    and an attestation file when given; with `valid`, a real attestation of
    the committed content, its package command declared on the trunk. A
    `record` makes it the complete v2 record finalize writes without a
    report: `omitted` carries the not-required record, `forged` a hand-edited
    one, `old` none, as before the record existed."""
    def write(repo: Path) -> None:
        store = repo / "docs" / "loom" / "change"
        if valid:
            verification_fixtures.write(repo, "docs/loom/KICKOFF-DEFAULTS.md",
                                        "- package-tests: python3 -m pytest -q — fixture (2026-12-21)\n")
            git(repo, "add", "docs/loom/KICKOFF-DEFAULTS.md")
            git(repo, "commit", "-qm", "declare the package command")
            git(repo, "branch", "-f", "main", "HEAD")
        if text is not None:
            (store / "acceptance-test-report.md").write_text(text, encoding="utf-8")
        if code:
            (repo / "tool.py").write_text("print('tool')\n", encoding="utf-8")
        if risks:
            (store / "plan.md").write_text(f"# Plan\n\n## Risks\n{risks}\n", encoding="utf-8")
        if attestation is not None:
            (store / "attestation.json").write_text(attestation, encoding="utf-8")
        elif valid:
            head = verification_fixtures.commit(repo, "reviewed work")
            payload = verification_fixtures.attestation(repo)
            # A v1 record counts the report as content (see the historical case
            # in test_verification_status.py).
            payload["content_digest"] = digest.functional_content_digest(
                repo, head, "change", dict(load_manifest(), publication_only_paths=[
                    "docs/loom/<change-id>/attestation.json"]))
            [package, adversarial] = payload["executions"]
            payload["executions"] = [package]  # a narrow delta runs no program
            if code:
                command = "python3 tool.py"
                payload["executions"].append(dict(
                    adversarial, command=command, artifact="tool.py",
                    command_digest=hashlib.sha256(command.encode()).hexdigest()))
            if record is not None:
                payload.update(
                    schema="loom-attestation/v2", selection=None, intent_confirmed_sha=None,
                    tested_commit=head, reviewed_commit=head, acceptance_status=[],
                    content_digest=digest.functional_content_digest(
                        repo, head, "change", load_manifest()))
                if record != "old":
                    payload["acceptance_report_not_required"] = (
                        payload["content_digest"] if record == "omitted" else "0" * 64)
            (store / "attestation.json").write_text(json.dumps(payload), encoding="utf-8")
    return write


def close_out(tmp_path: Path, monkeypatch, **change):
    monkeypatch.setattr(verification_fixtures, "CHANGE", "change")
    return invoke(tmp_path, monkeypatch, "--accepted-by", "kouko", "--close-out",
                  prepare=prepare(**change))


# A2 positive: land_close_out_merges_when_verified_and_all_works
def test_land_close_out_merges_when_verified_and_all_works(tmp_path: Path, monkeypatch) -> None:
    for name, change in (
        ("report-all-works", {"text": report()}),
        ("skip-instructed", {"risks": "skipped-by-instruction: acceptance-test 2026-12-21"}),
        ("narrow-policy-skip", {"code": False}),
    ):
        rc, out, err, calls, _ = close_out(tmp_path / name, monkeypatch, **change)

        assert rc == 0, (name, err)
        assert len(calls.merge_calls()) == 1, name
        assert "Merged PR #7 as a1b2c3d\n" in out, name
        assert "merged anyway" not in out, name


# A2 negative: land_close_out_refuses_unpassed_row_or_stale_attestation
def test_land_close_out_refuses_unpassed_row_or_stale_attestation(
    tmp_path: Path, monkeypatch
) -> None:
    for name, change, reason in (
        ("partly-row", {"text": report(("works", "partly"))},
         "acceptance test report row 2 reads partly, not works"),
        ("open-question", {"text": report(questions="- Should the old flag stay?")},
         "acceptance test report lists an open question"),
        ("failing-ui-flow-row", {"text": report(ui="partly")},
         "acceptance test report row UI-1 reads partly, not works"),
        ("open-question-begins-nothing",
         {"text": report(questions="Nothing blocks it, but should the old flag stay?")},
         "acceptance test report lists an open question"),
        ("data-changed", {"text": report(data="It rewrote your saved settings file.")},
         "acceptance test report does not state that existing data was left unchanged"),
        ("data-change-begins-nothing",
         {"text": report(data="Nothing was deleted, but existing settings were rewritten.")},
         "acceptance test report does not state that existing data was left unchanged"),
        ("absent-attestation", {"text": report(), "valid": False},
         "verification absent"),
        ("stale-attestation", {"text": report(), "valid": False,
                               "attestation": '{"change_id": "change"}'},
         "verification stale ("),
        ("absent-report-no-skip", {}, "acceptance test report absent"),
    ):
        rc, out, err, calls, _ = close_out(tmp_path / name, monkeypatch, **change)

        assert rc == 1, (name, out)
        assert err.startswith("BLOCK land.merge: close-out refused: " + reason), (name, err)
        assert calls.calls == [], name
        assert no_merge(calls) and "Merged PR" not in out, name
        monkeypatch.undo()


def refused_before_merge(rc, out, err, calls, reason) -> None:
    assert rc == 1, out
    assert err.startswith("BLOCK land.merge: close-out refused: " + reason), err
    assert calls.calls == [] and no_merge(calls) and "Merged PR" not in out


# A6 positive: land_close_out_merges_standard_table_all_works
def test_land_close_out_merges_standard_table_all_works(tmp_path: Path, monkeypatch) -> None:
    # Outer pipes are optional in a Markdown table; every row still counts.
    text = "\n".join(line.strip("|").strip() if line.startswith("|") else line
                     for line in report(ui="works").splitlines())
    rc, out, err, calls, _ = close_out(tmp_path, monkeypatch, text=text)

    assert rc == 0, err
    assert len(calls.merge_calls()) == 1
    assert "Merged PR #7 as a1b2c3d\n" in out


# A6 negative: land_close_out_refuses_failing_row_without_outer_pipe
def test_land_close_out_refuses_failing_row_without_outer_pipe(
    tmp_path: Path, monkeypatch
) -> None:
    text = report(ui="fails").replace("| UI-1 |", "UI-1 |")
    refused_before_merge(*close_out(tmp_path, monkeypatch, text=text)[:4],
                         "acceptance test report row UI-1 reads fails, not works")


# A6 boundary: land_close_out_refuses_row_after_table_break
def test_land_close_out_refuses_row_after_table_break(tmp_path: Path, monkeypatch) -> None:
    text = report().replace("\n| 2 |", "\n\n| 2 |")
    refused_before_merge(*close_out(tmp_path, monkeypatch, text=text)[:4],
                         "acceptance test report line '| 2 | Line 2 | works")


VERDICT_TABLE = ("| # | What you asked for | Verdict | What happened | Re-run |\n"
                 "|---|---|---|---|---|\n")


# A6 negative: a Verdict table under another heading is read too
def test_land_close_out_refuses_failing_verdict_table_in_other_section(
    tmp_path: Path, monkeypatch
) -> None:
    text = report() + "\n## UI flows\n\n" + VERDICT_TABLE + "| UI-1 | settings | fails | x | — |\n"
    refused_before_merge(*close_out(tmp_path, monkeypatch, text=text)[:4],
                         "acceptance test report row UI-1 reads fails, not works")


# A6 negative: raw HTML anywhere in the report refuses, wherever it renders
@pytest.mark.parametrize(("name", "edit"), [
    ("html-verdict-table-in-ui-flows", lambda text: text + (
        "\n## UI flows\n\n<table><tr><th>#</th><th>Verdict</th></tr>"
        "<tr><td>UI-1</td><td>fails</td></tr></table>\n")),
    ("details-hiding-a-decision", lambda text: text.replace(
        "Nothing — every choice was either yours or forced.",
        "<details><summary>Nothing — every choice was either yours or forced."
        "</summary>I rewrote your settings file.</details>")),
])
def test_land_close_out_refuses_raw_html(tmp_path: Path, monkeypatch, name, edit) -> None:
    refused_before_merge(*close_out(tmp_path, monkeypatch, text=edit(report()))[:4],
                         "acceptance test report line '<")


# A6 boundary: a heading that only looks different still counts as the Verdict heading
@pytest.mark.parametrize("spacing", [",\u00a0one", ",\u200b one"])
def test_land_close_out_refuses_lookalike_verdict_heading(
    tmp_path: Path, monkeypatch, spacing: str
) -> None:
    heading = "## What you asked for, one line at a time"
    lookalike = heading.replace(", one", spacing)
    text = report().replace(heading, lookalike + "\n\n" + VERDICT_TABLE
                            + "| 1 | Line 1 | fails | x | — |\n\n" + heading, 1)
    refused_before_merge(*close_out(tmp_path, monkeypatch, text=text)[:4],
                         "acceptance test report has 2 sections headed")


# A7 positive: land_close_out_merges_policy_omitted_report
def test_land_close_out_merges_policy_omitted_report(tmp_path: Path, monkeypatch) -> None:
    rc, out, err, calls, _ = close_out(tmp_path, monkeypatch, record="omitted")

    assert rc == 0, err
    assert len(calls.merge_calls()) == 1
    assert "Merged PR #7 as a1b2c3d\n" in out and "merged anyway" not in out


# A7 negative: land_close_out_refuses_missing_required_report
def test_land_close_out_refuses_missing_required_report(tmp_path: Path, monkeypatch) -> None:
    # A hand-edited record does not stand in for the report it waives.
    refused_before_merge(*close_out(tmp_path, monkeypatch, record="forged")[:4],
                         "verification stale (attestation acceptance_report_not_required")


# A7 boundary: land_close_out_refuses_record_from_old_attestation
def test_land_close_out_refuses_record_from_old_attestation(tmp_path: Path, monkeypatch) -> None:
    refused_before_merge(*close_out(tmp_path, monkeypatch, record="old")[:4],
                         "acceptance test report absent")
