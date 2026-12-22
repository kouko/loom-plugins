"""Tests for the plain-language and chat-table references.

Acceptance 6 (seven rules and five rewrite steps; the steps' wording is left
to review),
acceptance 7 (decision questions: alternatives, recommendation, direct
yes-or-no confirmations) and acceptance 8 (eight conversation-situation
tables plus table-writing rules).
"""

import re
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[2] / "skills" / "loom-visualization" / "scripts"
SKILL_DIR = SCRIPTS.parent
PLAIN = SKILL_DIR / "references" / "plain-language.md"
CHAT_TABLES = SKILL_DIR / "references" / "tables-chat.md"

SITUATIONS = {
    "Decision consequences": ("Option", "What you gain", "What you give up", "Best if"),
    "Before and after": ("Item", "Before", "After", "Impact on you"),
    "Progress report": ("Item", "Status", "Blocked on", "Next step"),
    "Acceptance checklist": ("Criterion", "Met?", "Note"),
    "Confirmed, unconfirmed, to decide": ("Item", "Status", "Basis or next step"),
    "Findings and recommendations": ("Problem", "Severity", "Recommendation"),
    "Risks": ("Risk", "Likelihood", "Impact", "Mitigation"),
    "Support matrix": ("Feature", "Environment A", "Environment B", "Environment C"),
}


def sections(text, level=2):
    """Map each heading title at `level` to its body text."""
    marks = "#" * level
    parts = re.split(rf"^{marks} (.+)$", text, flags=re.MULTILINE)
    return {parts[i].strip(): parts[i + 1] for i in range(1, len(parts), 2)}


def numbered(body):
    """Return the text of each top-level numbered list item."""
    return re.findall(r"^\d+\. (.+)$", body, flags=re.MULTILINE)


def rule_titles(text):
    """Map rule number to its H3 body under the seven-rules section."""
    body = sections(text).get("The seven rules", "")
    return {int(m.group(1)): m.group(2)
            for m in re.finditer(r"^### (\d+)\. [^\n]+\n(.*?)(?=^### |\Z)", body,
                                 flags=re.MULTILINE | re.DOTALL)}


def header_row(body):
    """Return the cells of the first markdown table header in body, or None."""
    m = re.search(r"^\|(.+)\|\s*$\n^\|[\s:|-]+\|\s*$", body, flags=re.MULTILINE)
    return tuple(c.strip() for c in m.group(1).split("|")) if m else None


def guide_errors(text):
    """Return structural errors in the rules and rewrite steps; empty = valid."""
    errors = []
    rules = rule_titles(text)
    if sorted(rules) != list(range(1, 8)):
        errors.append(f"rules numbered {sorted(rules)}, expected 1-7")
    steps = numbered(sections(text).get("Rewrite steps", ""))
    if len(steps) != 5:
        errors.append(f"{len(steps)} rewrite steps, expected 5")
    return errors


def table_errors(text):
    """Return errors in the situation tables and table rules; empty = valid."""
    errors = []
    found = sections(sections(text).get("Conversation situation tables", ""), level=3)
    titles = {re.sub(r"^\d+\. ", "", t): body for t, body in found.items()}
    for name, headers in SITUATIONS.items():
        if name not in titles:
            errors.append(f"missing situation: {name}")
        elif header_row(titles[name]) != headers:
            errors.append(f"{name}: header {header_row(titles[name])}")
    rules = sections(text).get("Table-writing rules and common mistakes")
    if rules is None:
        errors.append("missing section: Table-writing rules and common mistakes")
    elif len(numbered(rules)) < 10:
        errors.append(f"{len(numbered(rules))} table rules, expected 10")
    return errors


def _text():
    return PLAIN.read_text(encoding="utf-8")


def _tables_text():
    return CHAT_TABLES.read_text(encoding="utf-8")


def test_guide_has_seven_rules_and_rewrite_steps():
    text = _text()
    assert guide_errors(text) == []
    assert "Scope" in sections(text)
    assert "Internal terms" in sections(text)


# Accepted limits: a Plain equal to its Hard plus a trailing space, swapped columns, and Simplified read as Traditional.
SHAPES = {
    # first cell of a rule 3 row: whether the shape also needs a Traditional Chinese pair
    "A thing does what only a person does": True,
    "The subject is far from its verb": True,
    "Three or more nouns in a row": True,
    "A noun used as a verb": False,
    "A dropped connecting word": True,
}
STUDY_URL = "https://arxiv.org/abs/2610.29162"
CJK = re.compile(r"[一-鿿]")
CAUSE = re.compile(r"\bbecause\b|因為|所以")
# Same negation words as NEGATION_RE in the sibling test_templates.py. Copied, not imported:
# the adversarial programs run this file alone in a temp tree.
NEGATION = re.compile(r"\b(?:not|never|no|none|without|unless|except|avoid)\b|n't", re.IGNORECASE)
# Governing sentences whose polarity matters: (label, where, phrase that locates the
# sentence, wording it must carry). Outside that wording the sentence holds no negation.
POLARITY_PINS = (
    ("scope excludes files you write", "scope", "files you write",
     r"It never covers files you write"),
    ("rule 3 connecting-word guard", "rule 3", "Add a connecting word",
     r"only when you know how the two parts relate"),
    ("rule 3 no guessed cause", "rule 3", "guess",
     r"When you do not know, write two separate sentences and do not guess a cause"),
    ("rule 3 study limits", "rule 3", "limits",
     r"it ran no human reading experiment, it measured English only, and it did not test "
     r"whether instructing a model"),
    ("rule 7 keeps connecting words", "rule 7", "connect",
     r"never means dropping the words that connect a sentence: keep .*因為"),
    ("last rewrite step checks the sentence shapes", "last step", "sentence shapes",
     r"and for the five sentence shapes of rule 3"),
)


def sentence_shape_errors(text):
    """Return errors in the sentence-shape guidance (Scope, rules 3 and 7, last rewrite step); empty = valid."""
    errors = []
    rules = rule_titles(text)
    rule3 = rules.get(3, "")
    rows = re.findall(r"^\| ([^|\n]+) \| ([^|\n]+) \| ([^|\n]+) \|$", rule3, flags=re.MULTILINE)
    for shape, chinese in SHAPES.items():
        pairs = [(hard, plain) for name, hard, plain in rows if name == shape and hard != plain]
        if not any(not CJK.search(hard + plain) for hard, plain in pairs):
            errors.append(f"{shape}: no English pair")
        if chinese and not any(CJK.search(hard) and CJK.search(plain) for hard, plain in pairs):
            errors.append(f"{shape}: no Traditional Chinese pair")
        if any(CAUSE.search(plain) and not CAUSE.search(hard) for hard, plain in pairs):
            errors.append(f"{shape}: a Plain cell adds a cause")
    if STUDY_URL not in rule3 or STUDY_URL not in sections(text).get("Sources", ""):
        errors.append("study not cited in both rule 3 and Sources")
    if "concise" not in rules.get(7, "").lower():
        errors.append("rule 7 does not name concise")
    steps = numbered(sections(text).get("Rewrite steps", ""))
    where = {"scope": sections(text).get("Scope", ""), "rule 3": rule3, "rule 7": rules.get(7, ""),
             "last step": steps[-1] if steps else ""}
    for label, place, locator, wording in POLARITY_PINS:
        hits = [s for s in re.split(r"(?<=[.!?])\s+", " ".join(where[place].split())) if locator in s]
        if not hits or any(not re.search(wording, s) or NEGATION.search(re.sub(wording, "", s))
                           for s in hits):
            errors.append(f"{label}: missing or inverted")
    return errors


def test_sentence_shape_guidance_present():
    """A1 pattern-pairs, A2 concise-rule, A3 step-checks-shape, A5 scope-kept, A6 source-limits."""
    assert sentence_shape_errors(_text()) == []


def test_broken_sentence_shape_guidance_rejected():
    """A1 pair-missing; A2, A3, A5, A6 and the connecting-word guard each inverted."""
    broken = re.sub(r"^\| A noun used as a verb \|.*\n", "", _text(), flags=re.MULTILINE)
    for old, new in (
        (r"(?m)^\| Three or more nouns in a row \| 「.*\n", ""),
        (r"\(\[arXiv 2610\.29162\]\([^)]*\)\)", ""),
        (r"Being concise", "Being brief"),
        (r"版號沒有改。」", "因為版號沒有改。」"),
        (r"It never covers files you write", "It also covers files you write"),
        (r"Add a connecting word only when", "Add a connecting word even when"),
        (r"and do not guess a cause", "and guess a cause"),
        (r"it ran no human reading\s+experiment", "it ran a human reading experiment"),
        (r"It\s+never means dropping", "It also means dropping"),
        (r"and for the five sentence shapes", "but never for the five sentence shapes"),
    ):
        broken = re.sub(old, new, broken)
    assert sorted(sentence_shape_errors(broken)) == [
        "A dropped connecting word: a Plain cell adds a cause",
        "A noun used as a verb: no English pair",
        "Three or more nouns in a row: no Traditional Chinese pair",
        "last rewrite step checks the sentence shapes: missing or inverted",
        "rule 3 connecting-word guard: missing or inverted",
        "rule 3 no guessed cause: missing or inverted",
        "rule 3 study limits: missing or inverted",
        "rule 7 does not name concise",
        "rule 7 keeps connecting words: missing or inverted",
        "scope excludes files you write: missing or inverted",
        "study not cited in both rule 3 and Sources",
    ]


DECISION_HEADERS = SITUATIONS["Decision consequences"]
LETTERED_OPTION = re.compile(r"\((?:[A-C])(?:,[^)]*)?\)")


def all_header_rows(body):
    """Return the cells of every markdown table header in body."""
    return [tuple(c.strip() for c in m.group(1).split("|"))
            for m in re.finditer(r"^\|(.+)\|\s*$\n^\|[\s:|-]+\|\s*$", body, flags=re.MULTILINE)]


def rule5_example_errors(text):
    """Errors when rule 5's how-question example is not a question plus a consequences table."""
    errors = []
    rule5 = rule_titles(text).get(5, "")
    if DECISION_HEADERS not in all_header_rows(rule5):
        errors.append("rule 5 example has no Decision consequences table")
    elif not re.search(r"^\| [^|\n]*\(recommended\) \|", rule5, flags=re.MULTILINE):
        errors.append("rule 5 example table marks no recommended option")
    if any(len(LETTERED_OPTION.findall(line)) >= 2 for line in rule5.splitlines()):
        errors.append("rule 5 example sets out options as prose")
    return errors


def test_rule_five_example_is_a_table():
    """A7 positive rule-five-example-is-a-table."""
    assert rule5_example_errors(_text()) == []


def test_prose_option_example_rejected():
    """A7 negative prose-option-example-rejected: the options-in-one-sentence example is caught."""
    prose = ('| "Should I refactor the parser?" | "How should the parser change? (A, recommended) '
             "Fix only the failing case: one file changes today. (B) Rewrite the parser: every "
             'input format gets retested. (C) Leave it for now." |')
    text = _text()
    rule5 = rule_titles(text)[5]
    broken = text.replace(rule5, rule5 + "\n| Hard to read | Plain |\n|---|---|\n" + prose + "\n")
    assert "rule 5 example sets out options as prose" in rule5_example_errors(broken)
    no_table = re.sub(r"\| Option \| What you gain \| What you give up \| Best if \|",
                      "| Choice | Gain | Cost | When |", rule5)
    assert "rule 5 example has no Decision consequences table" in \
        rule5_example_errors(text.replace(rule5, no_table))


def table_rule_one_errors(text):
    """Errors when table rule 1 lacks the key-value summary exception."""
    rules = numbered(sections(text).get("Table-writing rules and common mistakes", ""))
    first = rules[0] if rules else ""
    if "key-value" not in first:
        return ["table rule 1 has no key-value exception"]
    return []


def test_rule_one_key_value_exception_stated():
    """A8 positive rule-one-key-value-exception-stated."""
    assert table_rule_one_errors(_tables_text()) == []


def test_rule_one_without_exception_fails():
    """A8 negative: rule 1 reduced to the three-attribute rule alone is caught."""
    text = _tables_text()
    first = numbered(sections(text)["Table-writing rules and common mistakes"])[0]
    broken = text.replace(first, "Use a table only when each item has three or more attributes; "
                                 "otherwise use a list (Google, Microsoft).")
    assert table_rule_one_errors(broken) != []


OSU_URL = "https://news.osu.edu/half-of-business-decisions-fail-because-of-managements-blunders-new-study-finds/"


def nutt_citation_errors(text):
    """Errors when the 52%/32% figures are attributed to the Ohio State News article."""
    flat = " ".join(text.split())
    errors = []
    for s in re.split(r"(?<=[.!?])\s+(?=[A-Z(\[])", flat):
        if ("52%" in s or "32%" in s) and OSU_URL in s:
            errors.append(f"figures attributed to OSU: {s[:80]}")
    return errors


def test_unsupported_nutt_figures_absent():
    """A8 negative unsupported-nutt-figures-absent: no 52%/32% sentence cites the OSU article."""
    assert nutt_citation_errors(_text()) == []
    old = ('Nutt\'s study found "whether or not" decisions failed 52% of the time, against 32% '
           f"with two or more alternatives ([Ohio State News]({OSU_URL})).")
    assert nutt_citation_errors(old) != []


def test_eight_conversation_situations_present():
    text = _tables_text()
    assert table_errors(text) == []
    body = sections(text)["Conversation situation tables"]
    assert "templates/01-option-comparison.md" in body


def test_missing_table_rules_section_fails():
    text = _tables_text()
    broken = text.replace("## Table-writing rules and common mistakes", "## Other notes")
    assert "missing section: Table-writing rules and common mistakes" in table_errors(broken)


IN_CELL_ITEMS = {
    "bar with number": ("████░░░░",),
    "sparkline": ("▁▂▃▄▅▆▇█", "Tufte"),
    "heatmap": ("heatmap",),
    "badge": ("shields.io",),
    "progress/meter": ("<progress>", "<meter>", "WHATWG"),
    "svg": ("<svg>", "GitHub"),
}
STATUS_PHRASES = ("✓ and ✗", "text legend", "WCAG 1.4.1", "◎ ○ △ ×")
TIME_PHRASES = ("B22", "templates/10-timeline.md")


def in_cell_errors(text):
    """Return errors in the status, in-cell visuals and time subsections; empty = valid."""
    errors = []
    subs = sections(sections(text).get("Table-writing rules and common mistakes", ""), level=3)
    in_cell = " ".join(subs.get("In-cell visuals", "").split())
    if not in_cell:
        errors.append("missing subsection: In-cell visuals")
    else:
        for item, phrases in IN_CELL_ITEMS.items():
            if not all(p in in_cell for p in phrases):
                errors.append(f"in-cell visuals misses {item}")
    status = " ".join(subs.get("Status symbols", "").split())
    errors += [f"status symbols misses {p}" for p in STATUS_PHRASES if p not in status]
    rules = numbered(sections(text).get("Table-writing rules and common mistakes", ""))
    if not any("Never leave a cell blank" in rule for rule in rules):
        errors.append("table rules miss the blank-cell rule")
    time = " ".join(subs.get("Time in tables", "").split())
    if not time:
        errors.append("missing subsection: Time in tables")
    else:
        errors += [f"time in tables misses {p}" for p in TIME_PHRASES if p not in time]
    return errors


def test_in_cell_visuals_and_time_axis_guidance_present():
    """A8 positive in-cell-visuals-and-time-axis-guidance-present."""
    assert in_cell_errors(_tables_text()) == []


def test_removed_in_cell_section_fails():
    """A8 negative removed-in-cell-section-fails: a renamed in-cell heading is caught."""
    text = _tables_text()
    broken = text.replace("### In-cell visuals", "### Other notes")
    assert "missing subsection: In-cell visuals" in in_cell_errors(broken)


# Earlier table research: (subsection, source named in one of its bullets, source URL in Sources).
TABLE_CRITERIA = {
    "Datawrapper two-direction comparison": (
        "Table or chart", "Datawrapper",
        "https://www.datawrapper.de/blog/guide-what-to-consider-when-creating-tables"),
    "W3C WAI table as text alternative": (
        "Table or chart", "W3C WAI",
        "https://www.w3.org/WAI/tutorials/images/complex/"),
    "Google no table inside numbered steps": (
        "When not to use a table", "Google",
        "https://developers.google.com/style/tables"),
}


def table_criteria_errors(text):
    """Return missing earlier table criteria; empty = valid."""
    errors = []
    subs = sections(sections(text).get("Table-writing rules and common mistakes", ""), level=3)
    sources = sections(text).get("Sources", "")
    for name, (sub, source, url) in TABLE_CRITERIA.items():
        body = " ".join(subs.get(sub, "").split())
        if source not in body:
            errors.append(f"missing criterion: {name}")
        if url not in sources:
            errors.append(f"missing source URL: {name}")
    return errors


def test_three_earlier_criteria_present():
    """A8 positive three-earlier-criteria-present."""
    assert table_criteria_errors(_tables_text()) == []


def test_removed_criterion_source_url_fails():
    """A8 negative: dropping one criterion's source URL is caught."""
    broken = _tables_text().replace("https://developers.google.com/style/tables", "")
    assert "missing source URL: Google no table inside numbered steps" in table_criteria_errors(broken)


def test_reference_cites_no_repository_records():
    assert "docs/loom" not in _text() + _tables_text()


# --- Domain table collections (acceptance 8) and routing (acceptance 9) ---

REFS = SKILL_DIR / "references"
SKILL = SKILL_DIR / "SKILL.md"


def _skill_ascii_contract():
    """Follow the actual ASCII route; retain legacy skill-relative pin coordinates."""
    entry = SKILL.read_text(encoding="utf-8")
    route = re.findall(r"\[[^\]]+\]\((references/ascii-execution\.md)\)", entry)
    assert len(route) == 1
    procedure = (SKILL_DIR / route[0]).read_text(encoding="utf-8")
    procedure = procedure.replace("`box-drawing-palette.md`", "`references/box-drawing-palette.md`")
    procedure = procedure.replace("`node-structure.md`", "`references/node-structure.md`")
    procedure = procedure.replace("`../scripts/", "`scripts/")
    return entry + "\n" + procedure
DOMAINS = {
    # file stem: (entry prefix, minimum entries = research count + added patterns)
    "tables-software": ("S", 20 + 11),
    "tables-design": ("D", 12),
    "tables-business": ("B", 18 + 5),
}
ENTRY = re.compile(r"^### ([SDB])(\d+)\. (.+)$", re.MULTILINE)
POINTER = re.compile(r"^Pointer: (.+)$", re.MULTILINE)
# Domain entries that are one of the eight general conversation situations.
GENERAL_POINTERS = {
    ("tables-software", "PR before and after summary"): "Before and after",
    ("tables-software", "Compatibility table"): "Support matrix",
    ("tables-software", "Weekly status report"): "Progress report",
    ("tables-software", "Known and unknown issues"): "Confirmed, unconfirmed, to decide",
    ("tables-software", "Migration plan, team-level before and after"): "Before and after",
    ("tables-design", "Microcopy before and after"): "Before and after",
    ("tables-business", "RAG status report"): "Progress report",
    ("tables-business", "Trade-off consequence table"): "Decision consequences",
    ("tables-business", "Go/No-Go decision checklist"): "Acceptance checklist",
}
LOAD_TYPES = {
    "tables-software": ("incident postmortem", "test plan", "runbook", "RACI"),
    "tables-design": ("heuristic evaluation", "design tokens", "journey map"),
    "tables-business": ("SWOT", "RICE", "go/no-go", "roadmap"),
}
SITUATION_NEEDS = ("decision", "before and after", "progress", "checklist",
                   "confirmed and unconfirmed", "findings", "risks", "support matrix")
CONVERSATION_WORDS = ("progress", "before and after", "checklist", "findings")


def entries(text):
    """Map each entry title to its body, up to the next H2 or H3 heading."""
    found = {}
    for m in ENTRY.finditer(text):
        rest = text[m.end():]
        stop = re.search(r"^##", rest, flags=re.MULTILINE)
        found[m.group(3).strip()] = rest[: stop.start()] if stop else rest
    return found


def domain_errors(texts):
    """Return errors across the three domain files; empty = valid."""
    errors = []
    for stem, (prefix, minimum) in DOMAINS.items():
        text = texts[stem]
        if not re.search(r"^Load this when: .+$", text, flags=re.MULTILINE):
            errors.append(f"{stem}: no 'Load this when' line")
        for doc_type in LOAD_TYPES[stem]:
            load = re.search(r"^Load this when: (.+)$", text, flags=re.MULTILINE)
            if load and doc_type not in load.group(1):
                errors.append(f"{stem}: load line misses {doc_type}")
        heads = ENTRY.findall(text)
        if any(p != prefix for p, _, _ in heads):
            errors.append(f"{stem}: entry prefix is not {prefix}")
        if [int(n) for _, n, _ in heads] != list(range(1, len(heads) + 1)):
            errors.append(f"{stem}: entries not numbered 1..{len(heads)}")
        if len(heads) < minimum:
            errors.append(f"{stem}: {len(heads)} entries, expected >= {minimum}")
        for title, body in entries(text).items():
            if "https://" not in body and not POINTER.search(body):
                errors.append(f"{stem}: {title} has no source URL or pointer")
            if POINTER.search(body) and header_row(body):
                errors.append(f"{stem}: pointer entry {title} repeats a table")
        if "docs/loom" in text:
            errors.append(f"{stem}: cites docs/loom")
    for (stem, title), situation in GENERAL_POINTERS.items():
        body = entries(texts[stem]).get(title)
        pointer = POINTER.search(body or "")
        if body is None:
            errors.append(f"{stem}: missing entry {title}")
        elif not pointer or "references/tables-chat.md" not in pointer.group(1) \
                or situation not in pointer.group(1):
            errors.append(f"{stem}: {title} does not point to general {situation}")
    return errors


def risk_register_placement(texts):
    """Return (files with a full risk register entry, files with a pointer)."""
    full, pointer = [], []
    for stem in ("tables-software", "tables-business"):
        body = entries(texts[stem]).get("Risk register")
        if body is not None:
            (pointer if POINTER.search(body) else full).append(stem)
    return full, pointer


def routing_errors(skill_text):
    """Return errors in SKILL.md's Need | Read routing; empty = valid."""
    errors = []
    rows = re.findall(r"^\| (.+?) \| `(references/[\w.-]+)` \|$", skill_text, flags=re.MULTILINE)
    routes = {path: need for need, path in rows}
    for stem in ("plain-language", "tables-chat", *DOMAINS):
        if f"references/{stem}.md" not in routes:
            errors.append(f"routing table misses references/{stem}.md")
    for stem, doc_types in LOAD_TYPES.items():
        need = routes.get(f"references/{stem}.md", "")
        for doc_type in doc_types:
            if doc_type.lower() not in need.lower():
                errors.append(f"{stem} row misses {doc_type}")
        for word in CONVERSATION_WORDS:
            if word in need.lower():
                errors.append(f"{stem} row names conversation situation: {word}")
    table_need = routes.get("references/tables-chat.md", "").lower()
    prose_need = routes.get("references/plain-language.md", "").lower()
    for situation in SITUATION_NEEDS:
        if situation not in table_need:
            errors.append(f"tables-chat row misses {situation}")
    if "table" in prose_need or any(w in prose_need for w in CONVERSATION_WORDS):
        errors.append("plain-language row names a table need")
    return errors


# Document type each held (non-pointer) entry is routed by; every one must appear in its row.
HELD_TYPES = {
    "tables-software": {
        1: ("ADR",), 2: ("RFC",), 3: ("technology selection",), 6: ("test plan",),
        8: ("feature-flag rollout",), 9: ("incident postmortem",), 10: ("incident postmortem",),
        11: ("risk register",), 12: ("RACI",), 15: ("migration guide",), 16: ("API parameters",),
        17: ("release notes",), 18: ("runbook",), 19: ("incident report",),
        21: ("decision table",), 22: ("state-transition table",), 23: ("truth table",),
        24: ("traceability",), 25: ("morphological box",), 26: ("risk matrix",),
        27: ("RAID log",), 28: ("threat model (STRIDE)",), 29: ("feature table",),
        30: ("confusion matrix",), 31: ("correlation matrix",),
    },
    "tables-design": {
        1: ("heuristic evaluation",), 2: ("usability test report",), 4: ("content audit",),
        5: ("design critique",), 6: ("design tokens",), 7: ("component states",),
        8: ("accessibility audit",), 9: ("journey map",), 10: ("personas or JTBD",),
        11: ("design decision log",),
    },
    "tables-business": {
        1: ("weighted",), 2: ("Pugh",), 3: ("RICE",), 4: ("ICE",), 5: ("MoSCoW",),
        6: ("SWOT", "TOWS"), 7: ("competitive analysis",), 8: ("Five Forces",),
        9: ("stakeholder analysis",), 11: ("scenario planning",), 12: ("business case",),
        14: ("OKR",), 15: ("assumption log",), 18: ("pricing tiers",), 19: ("WSJF",),
        20: ("decisional balance sheet",), 21: ("Kano",), 22: ("roadmap",), 23: ("2×2",),
    },
}


def _has_term(term, text):
    return re.search(rf"(?<!\w){re.escape(term)}(?!\w)", text, re.I) is not None


def held_type_routing_errors(skill_text, texts):
    """Errors when a held entry's document type is missing from its routing row, or RACI
    is routed anywhere but software; empty = valid."""
    rows = re.findall(r"^\| (.+?) \| `(references/[\w.-]+)` \|$", skill_text, flags=re.MULTILINE)
    routes = {path: need for need, path in rows}
    errors = []
    for stem, types in HELD_TYPES.items():
        need = routes.get(f"references/{stem}.md", "")
        held = {int(m.group(2)) for m in ENTRY.finditer(texts[stem])
                if not POINTER.search(entries(texts[stem])[m.group(3).strip()])}
        errors += [f"{stem}: entry {n} has no routed document type" for n in sorted(held - set(types))]
        for n, terms in types.items():
            errors += [f"{stem} row misses {t}" for t in terms if not _has_term(t, need)]
    for stem in ("tables-design", "tables-business"):
        load = re.search(r"^Load this when: (.+)$", texts[stem], flags=re.MULTILINE)
        if _has_term("RACI", routes.get(f"references/{stem}.md", "")) \
                or (load and _has_term("RACI", load.group(1))):
            errors.append(f"RACI routed to {stem}")
    return errors


def test_routing_rows_name_all_held_document_types():
    """A9 positive routing-rows-name-all-held-document-types."""
    assert held_type_routing_errors(SKILL.read_text(encoding="utf-8"), _domain_texts()) == []


def test_raci_routed_to_software_only():
    """A9 negative raci-routed-to-software-only: RACI in the business load line is caught."""
    texts = _domain_texts()
    texts["tables-business"] = re.sub(r"^(Load this when: .+?)\.$", r"\1, RACI.",
                                      texts["tables-business"], count=1, flags=re.MULTILINE)
    assert "RACI routed to tables-business" in \
        held_type_routing_errors(SKILL.read_text(encoding="utf-8"), texts)


def _domain_texts():
    return {stem: (REFS / f"{stem}.md").read_text(encoding="utf-8") for stem in DOMAINS}


def test_all_research_usages_present_per_domain():
    assert domain_errors(_domain_texts()) == []


def test_duplicated_usage_points_to_general_set():
    texts = _domain_texts()
    body = entries(texts["tables-software"])["Weekly status report"]
    table = "\n| Item | Status |\n|---|---|\n| A | Done |\n"
    texts["tables-software"] = texts["tables-software"].replace(body, body + table)
    assert "tables-software: pointer entry Weekly status report repeats a table" \
        in domain_errors(texts)


def test_risk_register_full_once_and_pointer_once():
    full, pointer = risk_register_placement(_domain_texts())
    assert len(full) == 1 and len(pointer) == 1 and set(full) != set(pointer)


def test_routing_names_document_types_per_collection():
    assert routing_errors(SKILL.read_text(encoding="utf-8")) == []


def test_conversation_reply_routes_to_general_only():
    text = SKILL.read_text(encoding="utf-8")
    rows = re.findall(r"^\| (.+?) \| `(references/[\w.-]+)` \|$", text, flags=re.MULTILINE)
    assert any("prose" in need.lower() and path == "references/plain-language.md"
               for need, path in rows)
    broken = text.replace("| `references/tables-software.md` |",
                          "progress report | `references/tables-software.md` |")
    assert "tables-software row names conversation situation: progress" in routing_errors(broken)


def test_prose_guide_omits_table_rules():
    """A3 negative, A6 boundary: each table section and rule lives in tables-chat.md alone."""
    tables = _tables_text()
    others = {p.name: p.read_text(encoding="utf-8")
              for p in [SKILL, *REFS.glob("*.md")] if p != CHAT_TABLES}
    rules = numbered(sections(tables)["Table-writing rules and common mistakes"])
    pieces = ["## Conversation situation tables", "## Table-writing rules and common mistakes", *rules]
    for piece in pieces:
        assert tables.count(piece) == 1, piece
        assert [name for name, text in others.items() if piece in text] == [], piece


# --- W2-01: node-structure reference (Acceptance #3) ---

NODE_STRUCTURE = REFS / "node-structure.md"


def _node_structure_text():
    return NODE_STRUCTURE.read_text(encoding="utf-8")


def test_node_structure_reference_strips_required_phrases():
    """W2-01 positive: node-structure.md carries its headings, part and
    body-form labels, scope-A list labels, marks and Mermaid tokens; the
    wording of each rule is left to review."""
    text = _node_structure_text()
    flat = " ".join(text.split()).lower()
    required = [
        # structure: title line, separator
        "title line",
        "separator row",
        "├───┤",
        # two body forms
        "wrapped prose",
        "bullet lines",
        # bullet marks
        "* ",
        # left alignment
        "left alignment",
        # content rule
        "container rule",
        # width budget
        "40",
        "width budget",
        # scope a
        "flow steps",
        "edge labels",
        "sequence participants",
        # mermaid counterpart
        "<div style='text-align:left'>",
        "<br/>━━━━━━<br/>",
        "• ",
        # points at mermaid-cot-spec.md (does not restate it)
        "references/mermaid-cot-spec.md",
    ]
    missing = [p for p in required if p not in flat]
    assert not missing, f"node-structure.md missing: {missing}"


def test_node_structure_reference_cites_no_repository_records():
    text = _node_structure_text()
    assert "docs/loom" not in text
    assert "doc/loom" not in text


def test_node_structure_reference_points_at_ascii_width_authority():
    """Node structure points at the actual ASCII width authority."""
    assert "ascii-execution.md" in _node_structure_text()


def test_skill_md_points_to_node_structure_reference():
    """W2-01 negative: SKILL.md Step 4 points at references/node-structure.md."""
    text = _skill_ascii_contract()
    assert "references/node-structure.md" in text


# --- W1-02: box-drawing palette reference (Acceptance #5) ---

PALETTE = REFS / "box-drawing-palette.md"
# ascii-graph 0.6.1 palette table: style -> (glyphs, a word of its suggested use).
PALETTE_ROWS = {
    "Light": ("┌┐└┘├┤┬┴┼│─", "split"),
    "Rounded": ("╭╮╰╯", "start"),
    "Heavy": ("┏┓┗┛┣┫┳┻╋┃━", "critical"),
    "Double": ("╔╗╚╝╠╣╦╩╬║═", "boundary"),
    "Dashed": ("┄┅┆┇┈┉┊┋", "async"),
    "Arrows": ("▼▲►◄", "direction"),
}
PALETTE_POINTER = re.compile(r"\b(?:read|load|open)\b[^.]*`references/box-drawing-palette\.md`",
                             re.IGNORECASE)


def palette_errors(text):
    """Return palette rows missing a glyph or its use; empty = valid."""
    rows = [line for line in text.splitlines() if line.startswith("|")]
    errors = []
    for style, (glyphs, use) in PALETTE_ROWS.items():
        row = next((r for r in rows if r.split("|")[1].strip().startswith(style)), "")
        missing = [g for g in glyphs if g not in row]
        if not row or missing or use not in row.lower():
            errors.append(f"{style}: missing {missing or use}")
    return errors


def palette_pointer_errors(skill_text):
    """Errors when Step 4 lacks an affirmative pointer to the palette reference."""
    step4 = sections(skill_text).get("Step 4 — Generate and verify the ASCII", "")
    hits = [s for s in re.split(r"(?<=[.!?])\s+", " ".join(step4.split()))
            if "references/box-drawing-palette.md" in s]
    if not hits or any(not PALETTE_POINTER.search(s) or NEGATION.search(s) for s in hits):
        return ["Step 4 has no affirmative palette pointer"]
    return []


def test_palette_covers_ascii_graph_styles_and_uses():
    """A5 positive palette_covers_ascii_graph_styles_and_uses."""
    text = PALETTE.read_text(encoding="utf-8")
    assert palette_errors(text) == []
    assert "scripts/align.py" in text and "scripts/glyphs.py" in text
    assert palette_errors(text.replace("╋", "")) == ["Heavy: missing ['╋']"]


def test_skill_step4_without_palette_pointer_fails():
    """A5 negative skill_step4_without_palette_pointer_fails, with prose-pin self-tests."""
    text = _skill_ascii_contract()
    assert palette_pointer_errors(text) == []
    head = "## Step 4 — Generate and verify the ASCII\n\n"
    assert palette_pointer_errors(head + "Read `references/box-drawing-palette.md` first.") == []
    assert palette_pointer_errors(head + "Do not read `references/box-drawing-palette.md`.") != []
    assert palette_pointer_errors(text.replace("references/box-drawing-palette.md", "x")) != []


# --- 2026-12-04 boxed DAG: Step 4 check list (Acceptance #7) ---

def step4_pin_errors(skill_text, verb, literal):
    """Errors when no Step 4 sentence affirmatively (`verb` before `literal`, no negation) states it."""
    step4 = sections(skill_text).get("Step 4 — Generate and verify the ASCII", "")
    for sentence in re.split(r"(?<=[.!?])\s+", " ".join(step4.split())):
        if literal in sentence and re.search(rf"\b{verb}\b", sentence[:sentence.index(literal)]) \
                and not NEGATION.search(sentence):
            return []
    return [f"Step 4 does not state {literal!r}"]


ASCII_CHECK_PIN = ("are", "the plain-ASCII connector check (`scripts/checks_ascii.py`)")
BLANK_LINE_PIN = ("Separate", "a table from a diagram with a blank line")


def test_step4_lists_ascii_check():
    """A7 positive: Step 4's list of align.py checks names the plain-ASCII check."""
    head = "## Step 4 — Generate and verify the ASCII\n\n"
    listed = head + "The checks it runs are the seam and the plain-ASCII connector check (`scripts/checks_ascii.py`)."
    assert step4_pin_errors(listed, *ASCII_CHECK_PIN) == []
    assert step4_pin_errors(listed.replace("are", "are not"), *ASCII_CHECK_PIN) != []
    assert step4_pin_errors(_skill_ascii_contract(), *ASCII_CHECK_PIN) == []


def test_step4_states_blank_line_rule():
    """A7 boundary: Step 4 says a table and a diagram are separated by a blank line."""
    assert step4_pin_errors(_skill_ascii_contract(), *BLANK_LINE_PIN) == []
