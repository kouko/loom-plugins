from __future__ import annotations

from loom_checker.helpers import artifact_path, artifact_text
from pathlib import Path
import re
import unicodedata


# The intent's Acceptance list: `1. ...`, `2) ...` at line start.
ACCEPTANCE_ITEM = re.compile(r"^\s*(\d+)[.)]\s+\S")

# A report table data row, matched by its FIRST cell only. The header row and
# the `|---|` separator do not start with `| <digits> |`, and the verdict /
# "what happened" cells are written in the user's language, so the first cell
# is the one shape that does not depend on the report's language.
REPORT_ROW = re.compile(r"^\s*\|\s*(\d+)\s*\|")

# The report template pins the Verdict cell to these four words; the
# attestation's vocabulary spells `not verified` with an underscore. Both
# spellings are accepted, case-insensitively, so a report that follows the
# template parses and anything else records as unreadable.
VERDICTS = {
    "works": "works",
    "partly": "partly",
    "not verified": "not_verified",
    "not_verified": "not_verified",
    "fails": "fails",
}


def _get_intent_acceptance_numbers(intent_sections: dict[str, str]) -> set[int]:
    """The Acceptance numbers the intent carries."""
    body = intent_sections.get("Acceptance", "")
    return {
        int(match.group(1))
        for line in body.splitlines()
        if (match := ACCEPTANCE_ITEM.match(line))
    }


def _split_pipes(line: str) -> list[str]:
    """`line` split at every unescaped pipe; the fields are not stripped."""
    # An odd backslash run escapes a pipe; an even run leaves a separator.
    cells, start, escaped = [], 0, False
    for index, character in enumerate(line):
        if character == "|" and not escaped:
            cells.append(line[start:index])
            start = index + 1
        escaped = character == "\\" and not escaped
    cells.append(line[start:])
    return cells


def _verdict_cell(line: str) -> str:
    """The raw Verdict cell of one table row: the fourth pipe-separated field
    of the template's `| # | asked | verdict | happened | re-run |` row."""
    cells = _split_pipes(line)
    return cells[3].strip() if len(cells) > 3 else ""


def _report_rows(report_text: str) -> list[tuple[int, str]]:
    """(Acceptance number, raw Verdict cell) for each table data row.

    The Verdict cell's position is the one the report template fixes, one
    shape that does not depend on the report's language. Counting rows rather
    than collecting them into a set is what lets the check see a duplicated
    line the set would collapse.
    """
    return [
        (int(match.group(1)), _verdict_cell(line))
        for line in report_text.splitlines()
        if (match := REPORT_ROW.match(line))
    ]


# One cell of a table's separator row: dashes, optionally colon-aligned.
DELIMITER_CELL = re.compile(r"^:?-+:?$")

# The header cell naming the Verdict column, compared case-insensitively.
VERDICT_HEADER = "verdict"

# HTML table markup renders rows no pipe-table reader sees.
HTML_TABLE = re.compile(r"<\s*(?:table|tr|td)\b", re.IGNORECASE)


def visible_text(text: str) -> str:
    """`text` as a reader sees it, for comparison: NFKC-normalised, Unicode
    format characters (category Cf, such as U+200B) removed, whitespace
    (U+00A0 included) collapsed, and case folded."""
    text = "".join(ch for ch in unicodedata.normalize("NFKC", text)
                   if unicodedata.category(ch) != "Cf")
    return " ".join(text.split()).casefold()


def _table_cells(line: str) -> list[str] | None:
    """The stripped cells of a table line, its optional outer pipes removed,
    or None when the line holds no unescaped pipe."""
    text = line.strip()
    fields = _split_pipes(text)
    if len(fields) == 1:
        return None
    if text.startswith("|"):
        fields = fields[1:]
    if fields and fields[-1] == "":
        fields = fields[:-1]
    return [field.strip() for field in fields]


def _is_separator(cells: list[str] | None) -> bool:
    return bool(cells) and all(DELIMITER_CELL.match(cell) for cell in cells)


def verdict_rows(
    section_text: str,
) -> tuple[list[tuple[str, str, str | None]], str | None]:
    """(rows, None) when every table line of `section_text` reads with
    certainty, else (rows read so far, the reason naming the line).

    A row is (first cell, raw Verdict cell, attestation status or None when
    the cell is unreadable), for every data row of every table, whatever its
    first cell holds: a numbered Acceptance row, a UI-flow row or anything
    else. A table is a header row followed by a separator row with as many
    cells; outer pipes are optional, and its one header cell reading
    `Verdict` names the Verdict column. It ends at a blank line, and every
    data row carries the header's cell count. HTML table markup, a backslash
    directly before a pipe, a pipe line outside such a table, or a table line
    that breaks these rules, is the reason."""
    if HTML_TABLE.search(section_text):
        return [], "holds an HTML table"
    lines = section_text.splitlines()
    for line in lines:
        # GitHub keeps any pipe with a backslash directly before it in its
        # cell, however long the run; `_split_pipes` splits after an even
        # run, so such a line cannot be read the way it renders.
        if "\\|" in line:
            return [], f"line {line.strip()!r} has a backslash directly before a pipe"
    rows: list[tuple[str, str, str | None]] = []
    width: int | None = None  # the current table's cell count
    column = 0  # the current table's Verdict column
    index = 0
    while index < len(lines):
        line = lines[index]
        index += 1
        cells = _table_cells(line)
        if cells is None:
            if width is not None and line.strip():
                return rows, f"line {line.strip()!r} continues a table without cells"
            width = None
            continue
        if width is None:
            following = _table_cells(lines[index]) if index < len(lines) else None
            if (_is_separator(cells) or not _is_separator(following)
                    or len(following) != len(cells)):
                return rows, (f"line {line.strip()!r} is not in a table with "
                              "a header and separator row")
            verdicts = [i for i, cell in enumerate(cells) if visible_text(cell) == VERDICT_HEADER]
            if len(verdicts) != 1:
                return rows, (f"table headed {line.strip()!r} has {len(verdicts)} "
                              "Verdict columns, not one")
            column = verdicts[0]
            width = len(cells)
            index += 1  # the separator row
            continue
        if len(cells) != width:
            return rows, (f"row {line.strip()!r} has {len(cells)} cells "
                          f"where its header has {width}")
        cell = cells[column]
        rows.append((cells[0], cell, _normalise_verdict(cell)))
    return rows, None


def verdict_tables(
    report_text: str,
) -> tuple[list[tuple[str, str, str | None]], str | None]:
    """`verdict_rows` over every table anywhere in `report_text` whose header
    row has a Verdict cell, each read from its header to the next blank
    line; tables without one, and other pipe lines, are left alone."""
    lines = report_text.splitlines()
    rows: list[tuple[str, str, str | None]] = []
    for index, line in enumerate(lines[:-1]):
        header, separator = _table_cells(line), _table_cells(lines[index + 1])
        if (header is None or _is_separator(header) or not _is_separator(separator)
                or len(separator) != len(header)
                or VERDICT_HEADER not in map(visible_text, header)):
            continue
        end = next((i for i in range(index, len(lines)) if not lines[i].strip()), len(lines))
        found, unreadable = verdict_rows("\n".join(lines[index:end]))
        rows += found
        if unreadable:
            return rows, unreadable
    return rows, None


def _normalise_verdict(cell: str) -> str | None:
    """The attestation status for a Verdict cell, or None when the cell is
    not one of the four words the report template pins."""
    key = " ".join(cell.lower().replace("_", " ").split())
    return VERDICTS.get(key)


def acceptance_coverage(
    intent_sections: dict[str, str], report_text: str,
) -> list[dict]:
    """The per-line coverage snapshot the attestation's `acceptance_status`
    field holds: one entry per intent Acceptance number, carrying the status
    the report's Verdict cell states. A row the report does not carry, or
    whose Verdict cell is unreadable, records `not_verified` -- the
    conservative status; the coverage check fails on the missing row and on
    the unreadable cell separately."""
    intent_numbers = sorted(_get_intent_acceptance_numbers(intent_sections))
    statuses: dict[int, str] = {}
    for number, cell in _report_rows(report_text):
        statuses[number] = _normalise_verdict(cell) or "not_verified"
    return [
        {"acceptance": number, "status": statuses.get(number, "not_verified")}
        for number in intent_numbers
    ]


def check_attestation_coverage(
    manifest, repo: Path, change_id: str, intent_sections: dict[str, str],
    attestation: dict, *, commit: str | None = None, allow_missing_report: bool = False,
) -> list[tuple[str, str]]:
    """Every intent Acceptance line has exactly one report row, and that row
    states a Verdict the template allows.

    The check is on the row identities and the Verdict vocabulary, not on
    whether acceptance passed: `not verified` and `fails` are legal row
    statuses. A recorded acceptance_status must agree with those rows.
    Mechanical verification may explicitly allow an absent report, but then
    the record carries no independent acceptance results.
    """
    rule = "intake.attestation-coverage"

    intent_numbers = _get_intent_acceptance_numbers(intent_sections)
    report_path = artifact_path(manifest, "acceptance-test-report", change_id, repo)
    report_text = artifact_text(manifest, "acceptance-test-report", change_id, repo, commit=commit)
    if report_text is None:
        if attestation.get("acceptance_status", []) != []:
            return [(rule, "acceptance_status claims report results but no report exists")]
        if allow_missing_report or not intent_numbers:
            return []
        return [(rule, f"acceptance test report missing at {report_path.relative_to(repo)}")]

    rows = _report_rows(report_text)
    counts: dict[int, int] = {}
    for number, _cell in rows:
        counts[number] = counts.get(number, 0) + 1

    failures: list[tuple[str, str]] = []
    missing = sorted(intent_numbers - set(counts))
    if missing:
        failures.append((
            rule,
            "acceptance test report has no row for Acceptance lines: "
            f"{', '.join(map(str, missing))}",
        ))
    duplicate = sorted(number for number, count in counts.items() if count > 1)
    if duplicate:
        failures.append((
            rule,
            "acceptance test report carries duplicate rows for Acceptance "
            f"lines: {', '.join(map(str, duplicate))}",
        ))
    extra = sorted(set(counts) - intent_numbers)
    if extra:
        failures.append((
            rule,
            "acceptance test report carries rows for Acceptance lines the "
            f"intent does not have: {', '.join(map(str, extra))}",
        ))
    unreadable = sorted({
        number for number, cell in rows if _normalise_verdict(cell) is None
    })
    if unreadable:
        failures.append((
            rule,
            "acceptance test report states no Verdict in (works / partly / "
            "not verified / fails) for Acceptance lines: "
            f"{', '.join(map(str, unreadable))}",
        ))
    if "acceptance_status" in attestation:
        recorded = attestation["acceptance_status"]
        expected = acceptance_coverage(intent_sections, report_text)
        if recorded != expected or any(type(row.get("acceptance")) is not int for row in recorded):
            failures.append((rule, "attestation acceptance_status does not match the current report"))
    return failures
