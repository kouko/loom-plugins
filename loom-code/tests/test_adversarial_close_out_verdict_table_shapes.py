# concern: A report a Markdown renderer shows with a failing Verdict lets land's close-out mode merge, because land reads a different cell, column or section than the one the maintainer would see.
"""Adversarial shapes of the acceptance test report against
`land --accepted-by <name> --close-out` (intent Acceptance 6, spec REQ-6:
any row that does not pass, or a report land cannot read with certainty,
refuses the merge).

Each report below renders, on GitHub (cmark-gfm) and markdown-it alike, with
a Verdict other than `works`; land must refuse before any remote call. The
repository and attestation are real (`prepare(valid=True)` from
test_land_close_out.py); only the git and gh network calls are recorded.
"""
from __future__ import annotations

from pathlib import Path

from test_land_close_out import close_out, report
from test_land_merge import no_merge

ROWS_HEADING = "## What you asked for, one line at a time"
HEADER = "| # | What you asked for | Verdict | What happened | Re-run |\n|---|---|---|---|---|\n"
PASSING = report()


def with_table(rows: str) -> str:
    """The template report with its Verdict table replaced by `rows`."""
    start = PASSING.index("| # |")
    end = PASSING.index("\n\n## 對你")
    return PASSING[:start] + rows.rstrip("\n") + PASSING[end:]


def assert_refused(tmp_path: Path, monkeypatch, text: str) -> None:
    rc, out, err, calls, _ = close_out(tmp_path, monkeypatch, text=text)
    assert rc == 1, out
    assert err.startswith("BLOCK land.merge: close-out refused: acceptance test report"), err
    assert calls.calls == [] and no_merge(calls) and "Merged PR" not in out


def test_land_close_out_even_backslash_before_pipe_refuses(tmp_path: Path, monkeypatch) -> None:
    """GFM splits a row only at a pipe with no backslash directly before it,
    so `\\\\|` stays inside the cell: row 2 renders as `2 | asked \\| works |
    fails | x` with Verdict `fails`. Land splits there and reads `works`."""
    text = with_table(HEADER + "| 1 | Line 1 | works | ok | — |\n"
                      "| 2 | asked \\\\| works | fails | x |\n")
    assert_refused(tmp_path, monkeypatch, text)


def test_land_close_out_verdict_column_moved_refuses(tmp_path: Path, monkeypatch) -> None:
    """The header names Verdict as the second column and row 2 reads `fails`
    there; land reads the third column by position, where both rows hold the
    asked-for text `works`, so it sees every row pass."""
    text = with_table("| # | Verdict | What you asked for | What happened | Re-run |\n"
                      "|---|---|---|---|---|\n"
                      "| 1 | works | works | ok | — |\n"
                      "| 2 | fails | works | x | — |\n")
    assert_refused(tmp_path, monkeypatch, text)


def test_land_close_out_html_verdict_table_refuses(tmp_path: Path, monkeypatch) -> None:
    """An HTML table in the Verdict section renders a `fails` row; land sees
    no pipe in it and reads only the all-works Markdown table beside it."""
    text = with_table(HEADER + "| 1 | Line 1 | works | ok | — |\n| 2 | Line 2 | works | ok | — |\n\n"
                      "<table><tr><th>#</th><th>Verdict</th></tr>"
                      "<tr><td>UI-1</td><td>fails</td></tr></table>\n")
    assert_refused(tmp_path, monkeypatch, text)


def test_land_close_out_failing_section_shadowed_by_duplicate_heading_refuses(
    tmp_path: Path, monkeypatch
) -> None:
    """Two sections render under the same Verdict heading, the first with a
    `fails` row. Land keys sections by heading, keeps only the last one, and
    never reads the failing row; an ATX closing `##` hides it the same way."""
    failing = ROWS_HEADING + "{suffix}\n\n" + HEADER + "| 1 | Line 1 | fails | x | — |\n\n" + ROWS_HEADING
    for name, suffix in (("duplicate", ""), ("closing-hashes", " ##")):
        text = PASSING.replace(ROWS_HEADING, failing.format(suffix=suffix), 1)
        assert_refused(tmp_path / name, monkeypatch, text)
        monkeypatch.undo()
