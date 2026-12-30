from __future__ import annotations

from collections import Counter
from loom_checker.helpers import artifact_path, artifact_text
from loom_checker.parsing import parse_document
from loom_checker.rule_checks.intake import ARROW, HTML_COMMENT, prose_lines
from pathlib import Path
import re


# The intent's Acceptance list: `1. ...`, `2) ...` at line start.
ACCEPTANCE_ITEM = re.compile(r"^\s*(\d+)[.)]\s+\S")

# A UI flow id. ASCII boundaries, because CJK text may touch the id.
FLOW_ID = re.compile(r"(?<![A-Za-z0-9_-])UI-([1-9][0-9]*)(?![A-Za-z0-9_])")

# A flow's own id comes first; an id later in the line refers to another flow.
LEADING_FLOW_ID = re.compile(r"[\W_]*" + FLOW_ID.pattern)

FLOW_LIST_ITEM = re.compile(r"^(\s*(?:[-*+]|\d+[.)])\s+)(.*)$")

FLOW_TABLE_SEPARATOR = re.compile(r"^(?=.*\|)(?=.*-)[\s|:-]+$")

FENCED_BLOCK = re.compile(
    r"^ {0,3}(`{3,}(?=[^`\n]*$)|~{3,})[^\n]*\n(.*?)(?:^ {0,3}\1[`~]*[ \t]*$|\Z)",
    re.MULTILINE | re.DOTALL)

DIAGRAM_ARROW = re.compile(r"[→⇒▶►▼↓]|[-=─]>")

# A report table data row, matched by its FIRST cell only. The header row and
# the `|---|` separator do not start with `| <digits> |` or `| UI-<n> |`, and
# the verdict / "what happened" cells are written in the user's language, so
# the first cell is the one shape that does not depend on that language.
REPORT_ROW = re.compile(r"^\s*\|\s*(?:(\d+)|(UI-[1-9][0-9]*))\s*\|")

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


def spec_flows(spec_text: str) -> tuple[list[str], str]:
    """The `UI-<n>` ids the spec's UI flows section carries, in number order,
    and the first flow without an id of its own ("" when each has one). An
    empty section or one `N/A` line defines no flow; anything else is a flow."""
    body = HTML_COMMENT.sub(" ", parse_document(spec_text)[1].get("UI flows", "")).strip()
    if not body or re.fullmatch(r"(?:[-*+]\s+)?N/A\b.*", body):
        return [], ""
    numbers = sorted({int(number) for number in FLOW_ID.findall(body)})
    unnumbered = (_unnumbered_flow(prose_lines(body)) or _unnumbered_diagram(body)
                  if numbers else body.splitlines()[0])
    return [f"UI-{number}" for number in numbers], unnumbered


def _unnumbered_flow(lines: list[str]) -> str:
    """The first top-level list item or table body row that does not start
    with an id no earlier flow starts with, or prose arrow line that carries
    none or repeats one. Lines indented under a list item belong to it."""
    item_indent, in_table, seen = 0, False, set()
    for line, following in zip(lines, [*lines[1:], ""]):
        if not line.strip():
            in_table = False
            continue
        if item_indent and len(line) - len(line.lstrip()) >= item_indent:
            continue
        item = FLOW_LIST_ITEM.match(line)
        item_indent = len(item[1]) if item else 0
        if FLOW_TABLE_SEPARATOR.match(line):
            in_table = True
            continue
        if not item and "|" in line and FLOW_TABLE_SEPARATOR.match(following):
            continue  # the table's header row
        own_id = LEADING_FLOW_ID.match(item[2] if item else line)
        if not item and not (in_table and "|" in line):
            if not ARROW.search(line) or (FLOW_ID.search(line) and not own_id):
                continue  # prose that shows no flow, or refers to a numbered one
        if not own_id or own_id[1] in seen:
            return line.strip()
        seen.add(own_id[1])
    return ""


def _unnumbered_diagram(body: str) -> str:
    """The first arrow line of a fenced block that has no id inside it or in
    the nearest non-blank line before it."""
    for block in FENCED_BLOCK.finditer(body):
        caption = body[:block.start()].rstrip().rpartition("\n")[2]
        arrows = [line for line in block[2].splitlines() if DIAGRAM_ARROW.search(line)]
        if arrows and not FLOW_ID.search(caption + "\n" + block[2]):
            return arrows[0].strip()
    return ""


def _report_rows(report_text: str) -> list[tuple[int | str, str]]:
    """(Acceptance number or UI flow id, raw Verdict cell) for each table data row.

    The Verdict cell is the fourth pipe-separated field of the template's
    `| # | asked | verdict | happened | re-run |` row -- the position the
    report template fixes, one shape that does not depend on the report's
    language. Counting rows rather than collecting them into a set is what
    lets the check see a duplicated line the set would collapse.
    """
    rows: list[tuple[int | str, str]] = []
    for line in report_text.splitlines():
        match = REPORT_ROW.match(line)
        if not match:
            continue
        # An odd backslash run escapes a pipe; an even run leaves a separator.
        cells, start, escaped = [], 0, False
        for index, character in enumerate(line):
            if character == "|" and not escaped:
                cells.append(line[start:index])
                start = index + 1
            escaped = character == "\\" and not escaped
        cells.append(line[start:])
        verdict = cells[3].strip() if len(cells) > 3 else ""
        rows.append((match[2] or int(match[1]), verdict))
    return rows


def _normalise_verdict(cell: str) -> str | None:
    """The attestation status for a Verdict cell, or None when the cell is
    not one of the four words the report template pins."""
    key = " ".join(cell.lower().replace("_", " ").split())
    return VERDICTS.get(key)


def acceptance_coverage(
    intent_sections: dict[str, str], report_text: str, spec_text: str = "",
) -> list[dict]:
    """The per-line coverage snapshot the attestation's `acceptance_status`
    field holds: one entry per intent Acceptance number, then one per UI flow
    the spec numbers, carrying the status the report's Verdict cell states. A
    row the report does not carry, or whose Verdict cell is unreadable,
    records `not_verified` -- the conservative status; the coverage check
    fails on the missing row and on the unreadable cell separately."""
    expected = [*sorted(_get_intent_acceptance_numbers(intent_sections)),
                *spec_flows(spec_text)[0]]
    statuses: dict[int | str, str] = {}
    for key, cell in _report_rows(report_text):
        statuses[key] = _normalise_verdict(cell) or "not_verified"
    return [
        {"acceptance": key, "status": statuses.get(key, "not_verified")}
        for key in expected
    ]


def check_attestation_coverage(
    manifest, repo: Path, change_id: str, intent_sections: dict[str, str],
    attestation: dict, *, commit: str | None = None, allow_missing_report: bool = False,
) -> list[tuple[str, str]]:
    """Every intent Acceptance line and every UI flow the spec numbers has
    exactly one report row, and that row states a Verdict the template allows.
    When the spec numbers no flow, the report's UI rows are not judged.

    The check is on the row identities and the Verdict vocabulary, not on
    whether acceptance passed: `not verified` and `fails` are legal row
    statuses. A recorded acceptance_status must agree with those rows.
    Mechanical verification may explicitly allow an absent report, but then
    the record carries no independent acceptance results.
    """
    rule = "intake.attestation-coverage"

    intent_numbers = _get_intent_acceptance_numbers(intent_sections)
    spec_text = artifact_text(manifest, "spec", change_id, repo, commit=commit) or ""
    flows = spec_flows(spec_text)[0]
    report_path = artifact_path(manifest, "acceptance-test-report", change_id, repo)
    report_text = artifact_text(manifest, "acceptance-test-report", change_id, repo, commit=commit)
    if report_text is None:
        if attestation.get("acceptance_status", []) != []:
            return [(rule, "acceptance_status claims report results but no report exists")]
        if allow_missing_report or not (intent_numbers or flows):
            return []
        return [(rule, f"acceptance test report missing at {report_path.relative_to(repo)}")]

    rows = _report_rows(report_text)
    failures = [(rule, message) for message in _row_failures(
        [row for row in rows if isinstance(row[0], int)], sorted(intent_numbers),
        "Acceptance lines", "the intent does not have")]
    if flows:
        failures += [(rule, message) for message in _row_failures(
            [row for row in rows if isinstance(row[0], str)], flows,
            "UI flows", "the spec does not number")]
    if "acceptance_status" in attestation:
        recorded = attestation["acceptance_status"]
        expected = acceptance_coverage(intent_sections, report_text, spec_text)
        # `True == 1` and `1.0 == 1`, so equality alone would admit both.
        if recorded != expected or any(
                type(row.get("acceptance")) not in (int, str) for row in recorded):
            failures.append((rule, "attestation acceptance_status does not match the current report"))
    return failures


def _row_failures(
    rows: list[tuple], expected: list, subject: str, unknown: str,
) -> list[str]:
    """What stops `rows` from being one readable row for each expected key."""
    counts = Counter(key for key, _cell in rows)
    problems = (
        (f"has no row for {subject}", [key for key in expected if key not in counts]),
        (f"carries duplicate rows for {subject}",
         sorted(key for key, count in counts.items() if count > 1)),
        (f"carries rows for {subject} {unknown}", sorted(set(counts) - set(expected))),
        (f"states no Verdict in (works / partly / not verified / fails) for {subject}",
         sorted({key for key, cell in rows if _normalise_verdict(cell) is None})),
    )
    return [f"acceptance test report {problem}: {', '.join(map(str, keys))}"
            for problem, keys in problems if keys]
