from __future__ import annotations

from collections import Counter
from loom_checker.helpers import artifact_path, artifact_text
from pathlib import Path
import re


# The intent's Acceptance list: `1. ...`, `2) ...` at line start.
ACCEPTANCE_ITEM = re.compile(r"^\s*(\d+)[.)]\s+\S")

# A UI flow id. ASCII boundaries, because CJK text may touch the id.
FLOW_ID = re.compile(r"(?<![A-Za-z0-9_-])UI-([1-9][0-9]*)(?![A-Za-z0-9_])")

# A `## UI flows` heading, matched on the raw line wherever it stands.
FLOWS_HEADING = re.compile(r" {0,3}##[ \t].*UI\W+flow", re.IGNORECASE)

NO_FLOW = re.compile(r"(?:[-*+]\s+)?N/A\b")

FLOW_ITEM = re.compile(r"[-*+][ \t]+\**" + FLOW_ID.pattern)

# The id a line starts with, behind any markup; an id later in it is a mention.
LEADING_FLOW_ID = re.compile(r"[\W_]*" + FLOW_ID.pattern)

# How a flow is written, so a heading that shows one is not a surface's name.
FLOW_ARROW = re.compile(r"[→⇒▶►▼↓]|[-=─]>")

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
    """The `UI-<n>` ids the spec's UI flows section names, in number order, and
    the line that stops a merge because no id of its own covers it, or "".

    The section runs from its first heading to the end of the file, and no
    Markdown is interpreted, so nothing can hide a later line. An unindented
    line is a list item starting with its own unused id or a `###` heading that
    names a surface; an indented line belongs to the numbered item above it.
    An empty section or one `N/A` line defines no flow."""
    lines = spec_text.splitlines()
    starts = [index for index, line in enumerate(lines) if FLOWS_HEADING.match(line)]
    if not starts:
        return [], ""
    lines = [line for line in lines[starts[0] + 1:] if line.strip()]
    after = lines[1:] if lines and NO_FLOW.match(lines[0]) else lines
    if len(starts) == 1 and (not after or after[0].startswith("## ")):
        return [], ""
    numbers = sorted({int(number) for number in FLOW_ID.findall("\n".join(lines))})
    refused, seen, numbered = [], set(), False
    for line in lines:
        if line[0] not in " \t":
            numbered = bool(FLOW_ITEM.match(line))
        surface = line.startswith("### ") and not FLOW_ARROW.search(line)
        own_id = LEADING_FLOW_ID.match(line)
        if not (numbered or surface) or (own_id and own_id[1] in seen):
            refused.append(line.strip())
        if own_id:
            seen.add(own_id[1])
    if not numbers:
        refused = refused or lines
    # The line that shows an arrow says most about what is untested.
    shown = next(filter(FLOW_ARROW.search, refused), refused[0] if refused else "")
    return [f"UI-{number}" for number in numbers], shown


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
