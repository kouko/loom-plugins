"""Shape of the acceptance test report template (plan W0-01).

concern: prose-contract drift -- the acceptance tester's contract and report template letting a full-suite run, evidence in rows, or a mismatched verdict back in

The report the user reads at decision point 3 is one table row per
Acceptance criterion -- verdict plus one plain sentence -- while the
evidence behind each row lives in a separate plain-markdown file under
the change's evidence directory. A re-run marks each verdict it did not
re-test as carried over, with a one-line reason; a re-tested row carries
no such reason. These tests pin that structure in the committed
template, not whole paragraphs.

Plan W1-01 adds the tester's side: it leaves the package suite to
finalize-review, re-tests a criterion in full over every surface its
Acceptance line names, and these rules live in the tester's contract and
the template, under no new gate marker.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))

from loom_checker.rule_checks.publish import validate_model_labels  # noqa: E402
from prose_pin import affirms, flat_prose, split_sentences  # noqa: E402

REPO_ROOT = Path(__file__).resolve().parents[2]
TEMPLATE = (
    REPO_ROOT / "loom-code" / "skills" / "closing-review" / "references"
    / "acceptance-test-report.md"
)
EVIDENCE_PATH = "docs/loom/<change-id>/evidence/acceptance-test-evidence.md"
ROWS_HEADING = "## What you asked for, one line at a time"
CARRIED = re.compile(r"^carried over — \S.*$")


def _fenced_blocks(text: str) -> list[str]:
    return re.findall(r"^```markdown\n(.*?)^```$", text, flags=re.M | re.S)


def _report_block() -> str:
    blocks = _fenced_blocks(TEMPLATE.read_text(encoding="utf-8"))
    assert blocks, "template has no ```markdown report block"
    return blocks[0]


def _criterion_table() -> tuple[list[str], list[list[str]]]:
    report = _report_block()
    assert ROWS_HEADING in report, "report block lost its criteria heading"
    section = report.split(ROWS_HEADING, 1)[1].split("\n## ", 1)[0]
    lines = [ln.strip() for ln in section.splitlines() if ln.strip().startswith("|")]
    assert len(lines) >= 3, "criteria section is not a table with rows"
    cells = [[c.strip() for c in ln.strip("|").split("|")] for ln in lines]
    header, rows = cells[0], cells[2:]
    assert set("".join(cells[1])) <= set("-: "), "second table line is not a separator"
    return header, rows


def _column(header: list[str], name: str) -> int:
    matches = [i for i, h in enumerate(header) if h.lower() == name.lower()]
    assert matches, f"criteria table has no {name!r} column: {header}"
    return matches[0]


def test_template_has_one_row_per_criterion_and_evidence_file_path():
    header, rows = _criterion_table()
    number = _column(header, "#")
    verdict = _column(header, "Verdict")
    assert all(len(r) == len(header) for r in rows), "ragged criteria rows"
    assert [r[number] for r in rows][:2] == ["1", "2"], "rows are not one per criterion"
    for row in rows:
        assert re.search(r"works|partly|not verified|fails", row[verdict]), row
    returned = re.search(r"result: ([a-z |-]+?),", TESTER.read_text(encoding="utf-8"))
    assert returned, "tester contract no longer lists its `result:` values"
    assert {v.strip() for v in returned.group(1).split("|")} == {
        "works", "partly", "not verified", "fails"
    }, returned.group(1)
    report = _report_block()
    assert not re.search(r"^### \d+\.", report, flags=re.M), "per-criterion blocks remain"
    assert EVIDENCE_PATH in report, "report does not point to the evidence file"


def test_evidence_file_shape_is_given_and_is_plain_markdown():
    text = TEMPLATE.read_text(encoding="utf-8")
    blocks = _fenced_blocks(text)
    evidence = [b for b in blocks if "acceptance test evidence" in b.splitlines()[0].lower()]
    assert evidence, "template gives no shape for the evidence file"
    assert not evidence[0].startswith("#!")


COLUMNS = ["#", "What you asked for", "Verdict", "What happened", "Re-run"]
# A row cell that reads as evidence: a code span or a command, command
# output, or a source location. Placeholders such as "<one plain sentence>"
# match none of these.
EVIDENCE_IN_CELL = re.compile(
    r"`|evidence|command|file:line"
    r"|\b(?:python3?|pytest|npm|pnpm|uv|git|bash)\b"
    r"|\b\d+ (?:passed|failed|errors?)\b|\bexit(?:ed)? (?:code|status)\b"
    r"|\btraceback\b|\bstdout\b|\bstderr\b"
    r"|[\w./-]+\.\w+:\d+",
    re.I,
)


def test_template_row_carries_no_how_or_evidence_cell():
    header, rows = _criterion_table()
    banned = re.compile(r"how|evidence|command|tried|output|proof", re.I)
    assert not [h for h in header if banned.search(h)], header
    assert header == COLUMNS, f"criteria table columns are {header}, not {COLUMNS}"
    for row in rows:
        assert not [c for c in row if EVIDENCE_IN_CELL.search(c)], row
    report = _report_block()
    assert "**How I tried it**" not in report
    assert "**Evidence**" not in report


def test_row_has_carried_over_marker_with_reason():
    header, rows = _criterion_table()
    rerun = _column(header, "Re-run")
    carried = [r[rerun] for r in rows if r[rerun].startswith("carried over")]
    assert carried, "no row shows the carried-over marker"
    assert all(CARRIED.match(c) for c in carried), carried
    assert all(c.split("—", 1)[1].strip() for c in carried), "carried row has an empty reason"


def test_retested_row_has_no_carry_reason():
    header, rows = _criterion_table()
    rerun = _column(header, "Re-run")
    retested = [r[rerun] for r in rows if r[rerun].startswith("re-tested")]
    assert retested, "no row shows a re-tested verdict"
    assert all(c == "re-tested" for c in retested), retested


# --- plan W1-01: the tester's contract and the station's §3 ------------------

TESTER = REPO_ROOT / "loom-code" / "agents" / "acceptance-tester.md"
ACCEPTANCE = REPO_ROOT / "loom-code/skills/closing-review/references/acceptance.md"


def _tester() -> list[str]:
    return split_sentences(flat_prose(TESTER))


def _section3() -> str:
    text = ACCEPTANCE.read_text(encoding="utf-8")
    return text.split("## 3. Run acceptance testing", 1)[1].split("\n## 4.", 1)[0]


RUN_VERB = re.compile(r"\b(?:run|runs|running|execute|executes|executing|invoke|invokes)\b", re.I)
WHOLE_TARGET = re.compile(
    r"\b(?:package|whole|full|complete|entire)\s+(?:package\s+)?(?:suite|package)\b", re.I
)
NEGATED_VERB = re.compile(r"\b(?:not|never|no|cannot)\b|n't", re.I)
OTHER_RUNNER = re.compile(r"finalize-review|\bBuild\b|\bchecker\b")


def _full_suite_instructions(sentences: list[str]) -> list[str]:
    """Sentences with a clause that runs the whole package's tests, not negated.

    Only the words just before the run verb decide: "Never run the full
    package suite" is exempt, while "Run the full package suite first,
    unless it is not installed" is not -- its negation sits in another
    clause. A clause whose runner is `finalize-review`, Build or the
    checker is a statement about them, not an instruction to the tester.
    """
    offending = []
    for sentence in sentences:
        for clause in re.split(r"[,:;—]", sentence):
            verb = RUN_VERB.search(clause)
            if not verb or not WHOLE_TARGET.search(clause, verb.end()):
                continue
            before = " ".join(clause[: verb.start()].split()[-3:])
            if NEGATED_VERB.search(before) or OTHER_RUNNER.search(before):
                continue
            offending.append(sentence)
            break
    return offending


def test_no_full_suite_run_instruction():
    """A1 negative: nothing tells the tester to run the whole suite."""
    flat = flat_prose(TESTER)
    assert "the name of a test you ran" not in flat, "evidence wording still invites named tests"
    offending = _full_suite_instructions(_tester())
    assert offending == [], offending


def test_rules_live_in_contract_and_template():
    """A4 positive: the tester's contract, the template and §3 carry the rules."""
    flat = flat_prose(TESTER)
    assert "loom-code/skills/closing-review/references/acceptance-test-report.md" in flat
    assert EVIDENCE_PATH in flat
    header, _ = _criterion_table()
    _column(header, "Re-run")
    section = " ".join(_section3().split())
    assert EVIDENCE_PATH in section


def test_no_new_gate_marker():
    """A4 negative: no gate marker carries these rules."""
    for path in (TESTER, TEMPLATE):
        assert "<!-- gate:" not in path.read_text(encoding="utf-8"), path.name
    text = ACCEPTANCE.read_text(encoding="utf-8")
    ungated = re.sub(r"<!-- gate: [\w.-]+ -->.*?<!-- /gate -->", "", text, flags=re.S)
    flat = " ".join(ungated.split())
    assert EVIDENCE_PATH in flat, f"{EVIDENCE_PATH!r} sits inside a gate block"


def _owes_flow_rows(text: str) -> bool:
    return affirms(text, "one", "Acceptance line", "UI flow", "`UI-<n>`", "whatever the change's kind")


def test_tester_owes_a_row_per_numbered_flow():
    header, rows = _criterion_table()
    assert "UI-1" in [row[_column(header, "#")] for row in rows], "no row shows a UI flow"
    assert re.search(r"line: 1 \| UI-1,", TESTER.read_text(encoding="utf-8"))
    for path in (TESTER, TEMPLATE):
        assert _owes_flow_rows(flat_prose(path)), path.name


def test_engineering_change_flows_are_not_exempt():
    good = "A row is one Acceptance line or one UI flow (`UI-<n>`), whatever the change's kind."
    assert _owes_flow_rows(good)
    assert not _owes_flow_rows(good.replace("is one", "is not one"))
    manifest = (REPO_ROOT / "loom-code/contract/manifest.yaml").read_text(encoding="utf-8")
    for text in (flat_prose(TESTER), flat_prose(TEMPLATE), manifest):
        limited = [s for s in split_sentences(text) if re.search(
            r"for a product change, one|UI flows for product", s)]
        assert limited == []


# --- what the user must learn besides the verdicts ---------------------------


@pytest.mark.parametrize("heading, parts", [
    ("## Steps you told me to skip", ("skipped-by-instruction:", "not as its record id")),
    ("## Problems that were there before this change",
     ("One bullet each", "plain words", "what goes wrong", "when", '"Nothing')),
    ("## Changed code that no test runs",
     ("One bullet each", "plain words", "what the code does", '"Nothing')),
    ("## I decided for you", ("dismissed", "left unfixed", '"Nothing')),
], ids=["steps-the-user-skipped", "report-has-older-defects-section",
        "report-names-untested-code", "decisions-include-unfixed-findings"])
def test_template_section_tells_the_user(heading: str, parts: tuple[str, ...]):
    report = _report_block()
    assert heading in report, f"report block has no {heading!r} section"
    section = " ".join(report.split(heading, 1)[1].split("\n## ", 1)[0].split())
    for part in parts:
        assert part in section, part
    assert "acceptance-test (independent acceptance testing)" not in section


def test_section3_tells_user_skipped_steps_when_acceptance_test_skipped():
    """A6 negative: with no report, the user hears the skipped steps in chat."""
    section = " ".join(_section3().split())
    assert re.search(
        r"When `acceptance-test` is skipped[^.]*tell the user, in the conversation before Ship,"
        r"[^.]*in plain words",
        section,
    ), "§3 has no chat fallback for skipped steps"


FIXES = ACCEPTANCE.with_name("fixes.md")


@pytest.mark.parametrize("home, verb, literal, extras", [
    (TESTER, "counts as", "untested and untried", ("only with a stand-in", "the row names")),
    (ACCEPTANCE, "add", "each changed program, script or hook file", ("to the report", "run by none")),
    (FIXES, "counts as", "left unfixed", ("rebutted", "still holds", "rebuttal as the reason")),
], ids=["stand-in-not-works", "untested-code-in-report",
        "rebutted-reason-recorded"])
def test_unverified_part_is_stated(home: Path, verb: str, literal: str, extras: tuple[str, ...]):
    sample = f"{' '.join(extras)} {verb} {literal}."
    assert affirms(sample, verb, literal, *extras)
    assert not affirms(sample.replace(verb, f"never {verb}"), verb, literal, *extras)
    assert affirms(flat_prose(home), verb, literal, *extras), home.name


# --- the parts finalize-review reads stay in English ------------------------


def _names_fixed_english(text: str) -> bool:
    """One affirmative sentence keeps the tested-commit line and the verdicts English."""
    # `not verified` is a verdict word, so it must not count as a negation.
    return affirms(
        text.replace("`not verified`", "`not_verified`"),
        "stay in the template's English",
        "Tried on <date>, in a clean copy of the project at <short sha>.",
        "each Verdict cell", "holds only", "`works`", "`partly`", "`not_verified`", "`fails`",
    )


def test_template_and_contract_name_the_words_that_stay_english():
    good = (
        "Three parts stay in the template's English: "
        '"Tried on <date>, in a clean copy of the project at <short sha>.", and '
        "each Verdict cell, which holds only `works`, `partly`, `not verified` or `fails`."
    )
    assert _names_fixed_english(good)
    assert not _names_fixed_english(good.replace("parts stay", "parts do not stay"))

    template = flat_prose(TEMPLATE)
    assert _names_fixed_english(template)
    assert "Write them as plain text: no backticks or bold" in template
    assert affirms(template, "Everything else", "is in the user's language")
    assert affirms(
        flat_prose(TESTER), "the report itself stays in the user's language",
        "except the words the template fixes in English",
    ), "tester contract gives the report's language without its exception"


# --- which model ran each review ---------------------------------------------

MODEL_LINES = ["Reviewer model: <a line that `finalize-review` printed>",
               "Reviewer model: <the next one>"]


def _shows_model_lines_apart(report: str) -> bool:
    """Where finalize-review looks, and each in its own Markdown paragraph."""
    head = report.split("\n## ", 1)[0].strip().split("\n\n")
    return (validate_model_labels(report, MODEL_LINES, report=True) is None
            and [part for part in head if "Reviewer model:" in part] == MODEL_LINES
            and head.index(MODEL_LINES[0]) > next(
                i for i, part in enumerate(head) if part.startswith("Tried on")) + 1)


def test_report_template_has_a_place_for_the_model_lines():
    report = _report_block()
    assert _shows_model_lines_apart(report)
    assert not _shows_model_lines_apart(report.replace(f"{MODEL_LINES[1]}\n", ""))
    assert not _shows_model_lines_apart(report.replace("\n\nReviewer", "\nReviewer"))


def test_reader_is_told_of_an_extra_review():
    pin = ("tells the user", "can ask for one more review", "a model other than Claude",
           "is unconfirmed")
    template = flat_prose(TEMPLATE)
    told = [s for s in split_sentences(template) if affirms(s, *pin)]
    assert len(told) == 1
    assert not affirms(template.replace(told[0], ""), *pin)
    assert not affirms(told[0].replace("tells", "never tells"), *pin)
    assert "When every line says so, leave the sentence out." in template


# --- graduated adversarial probes ---------------------------------------------
# The build adversary's probes for this change went red on the contract and
# template as first committed. The attack carried here: the matchers the
# shape checks above use must flag the probes' synthetic bad inputs.


def test_suitecheck_negatedinstruction_exempt():
    """Synthetic: only a negated instruction, or another runner's, is exempt."""
    assert _full_suite_instructions(["Never run the full package suite."]) == []
    assert _full_suite_instructions(["Do not run the whole suite."]) == []
    assert _full_suite_instructions(["Build and `finalize-review` run the package suite."]) == []
    assert _full_suite_instructions(["Execute the entire suite, and do not skip it."])
    assert _full_suite_instructions([
        "Then run `python3 -m pytest loom-code -q` over the whole package and record its output."
    ])
    assert _full_suite_instructions(["Run the full package suite first, unless it is not installed."])
    assert EVIDENCE_IN_CELL.search("ran `python3 -m pytest -q`: 42 passed; see loom-code/x.py:12")
