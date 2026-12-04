"""Tests for the shape templates and the Obsidian boundary.

Acceptance 2 (every shape has table, ASCII and Mermaid forms) and
acceptance 7 (no Obsidian-only syntax; the skill declines vault targets).
"""

# concern: Example JSON drifting from the ASCII diagram shown to users.

import json
import re
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True
SCRIPTS = Path(__file__).resolve().parents[2] / "skills" / "loom-visualization" / "scripts"
sys.path.insert(0, str(SCRIPTS))

from align import analyze  # noqa: E402
from checks_kink import find_issues as kink_issues  # noqa: E402
from checks_seam import find_issues as seam_issues  # noqa: E402
from checks_table import find_issues as table_issues  # noqa: E402
from generate import render  # noqa: E402
from width import display_width  # noqa: E402

SKILL_DIR = SCRIPTS.parent
TEMPLATES = SKILL_DIR / "templates"
SKILL_MD = SKILL_DIR / "SKILL.md"

TARGET_LINE = "target: coding-harness"
SECTIONS = ("When to use", "Table", "ASCII", "Mermaid", "Common mistakes")

EXPECTED = {
    "01-option-comparison.md": ("quadrantChart", "table"),
    "02-linear-steps.md": ("flowchart LR", "flow"),
    "03-branching-decision.md": ("flowchart TD", None),
    "04-reasoning-chain.md": ("flowchart TD", None),
    "05-state-lifecycle.md": ("stateDiagram-v2", None),
    "06-actor-sequence.md": ("sequenceDiagram", "seq"),
    "07-hierarchy.md": ("mindmap", "tree"),
    "08-system-architecture.md": ("flowchart", "arch"),
    "09-data-model.md": ("erDiagram", None),
    "10-timeline.md": ("timeline", None),
    "11-quantity.md": ("xychart-beta", "bar"),
    "12-task-dependencies.md": ("flowchart TD", None),
    "13-cross-role-workflow.md": ("flowchart LR", None),
}

FENCE = re.compile(r"^```([\w-]*)[^\n]*\n(.*?)^```\s*$", re.MULTILINE | re.DOTALL)
CJK = re.compile(r"[぀-ヿ㐀-鿿]")


def sections(text):
    """Map each H2 title to its body text."""
    parts = re.split(r"^## (.+)$", text, flags=re.MULTILINE)
    return {parts[i].strip(): parts[i + 1] for i in range(1, len(parts), 2)}


def fences(text):
    """Return (language, body) for each fenced block in text."""
    return [(m.group(1), m.group(2)) for m in FENCE.finditer(text)]


def validate_template(text):
    """Return a list of structural errors; empty means the template is valid."""
    errors = []
    if text.splitlines()[:1] != [TARGET_LINE]:
        errors.append(f"first line is not {TARGET_LINE!r}")
    found = sections(text)
    for name in SECTIONS:
        if name not in found:
            errors.append(f"missing section: {name}")
    titles = [t for t in found if t in SECTIONS]
    if titles != [t for t in SECTIONS if t in found]:
        errors.append(f"sections out of order: {titles}")
    if "Mermaid" in found:
        blocks = [b for lang, b in fences(found["Mermaid"]) if lang == "mermaid"]
        if len(blocks) != 1:
            errors.append(f"Mermaid section has {len(blocks)} mermaid blocks, expected 1")
    return errors


def forbidden_syntax(text):
    """Return Obsidian-only or comment syntax found in text."""
    hits = []
    if "[[" in text:
        hits.append("wikilink [[")
    if re.search(r"^\s*> \[!", text, re.MULTILINE):
        hits.append("callout > [!")
    if re.search(r"^\s*%%", text, re.MULTILINE):
        hits.append("%% comment line")
    return hits


def drift(block):
    """Run the ported seam, table and kink checks on one ASCII block."""
    lines = block.splitlines()
    return seam_issues(lines) + table_issues(lines) + kink_issues(lines)


def generator_examples(text):
    """Return (shape, payload, output) for each generator example in ASCII."""
    body = sections(text).get("ASCII", "")
    shapes = re.findall(r"scripts/generate\.py (\w+)", body)
    blocks = fences(body)
    examples = []
    for i, (lang, payload) in enumerate(blocks):
        if lang == "json" and i + 1 < len(blocks):
            examples.append((shapes[0] if shapes else None, json.loads(payload), blocks[i + 1][1]))
    return examples


def _read(name):
    return (TEMPLATES / name).read_text(encoding="utf-8")


def test_shapes_each_have_table_ascii_mermaid():
    assert sorted(p.name for p in TEMPLATES.glob("*.md")) == sorted(EXPECTED)
    for name, (mermaid_type, _) in EXPECTED.items():
        text = _read(name)
        assert validate_template(text) == [], name
        table = sections(text)["Table"]
        assert re.search(r"^\|.*\|\s*$\n^\|[\s:|-]+\|\s*$", table, re.MULTILINE), name
        (block,) = [b for lang, b in fences(sections(text)["Mermaid"]) if lang == "mermaid"]
        assert block.splitlines()[0].startswith(mermaid_type), name


def test_template_missing_mermaid_section_fails():
    good = _read("02-linear-steps.md")
    assert validate_template(good) == []
    broken = re.sub(r"^## Mermaid$.*?(?=^## Common mistakes$)", "", good, flags=re.MULTILINE | re.DOTALL)
    assert "missing section: Mermaid" in validate_template(broken)


def test_template_with_wikilink_fails():
    for sample in ("see [[x]]", "> [!note]\n> body", "%% comment\nflowchart TD"):
        assert forbidden_syntax(sample), sample
    for name in EXPECTED:
        assert forbidden_syntax(_read(name)) == [], name


def test_ascii_blocks_pass_ported_checks():
    for name, (_, shape) in EXPECTED.items():
        text = _read(name)
        generated = {out for s, _, out in generator_examples(text)}
        ascii_blocks = fences(sections(text)["ASCII"])
        if name in ("12-task-dependencies.md", "13-cross-role-workflow.md"):
            expected_blocks = 5 if name == "12-task-dependencies.md" else 1
            assert len([block for lang, block in ascii_blocks if lang == ""]) == expected_blocks, name
        for lang, block in ascii_blocks:
            if lang in ("json", "mermaid"):
                continue
            if shape == "seq" and block in generated:
                # gen_seq is correct by construction; its blank off-span
                # lifelines are outside the vertical-seam model, so it is
                # verified by regeneration below instead.
                continue
            assert drift(block) == [], f"{name}: {drift(block)}"
            # Ported checks alone miss connector drift in these unboxed examples.
            lines = block.splitlines()
            if name == "12-task-dependencies.md":
                # Box-drawing seams, junctions and arrowheads: the full align.py oracle.
                assert analyze(block)[1] == [], f"{name}: {analyze(block)[1]}"
                assert "┬" in block and "┴" in block, name
            if name == "13-cross-role-workflow.md":
                handoff_columns = {display_width(line[:line.index(mark)])
                                   for line, mark in ((lines[1], "|"), (lines[2], "|"), (lines[3], "v"),
                                                      (lines[5], "|"), (lines[6], "|"), (lines[7], "v"))}
                assert len(handoff_columns) == 1, name


def test_generator_examples_reproduce_their_output():
    for name, (_, shape) in EXPECTED.items():
        examples = generator_examples(_read(name))
        if shape is None:
            assert examples == [], name
            continue
        assert examples, f"{name}: no generator JSON input plus output"
        for used, payload, output in examples:
            assert used == shape, name
            got = [line.rstrip() for line in render(shape, payload).splitlines()]
            assert got == [line.rstrip() for line in output.splitlines()], name


def test_mermaid_flowcharts_use_long_arrows_only():
    for name in EXPECTED:
        (block,) = [b for lang, b in fences(sections(_read(name))["Mermaid"]) if lang == "mermaid"]
        if block.startswith(("flowchart", "stateDiagram")):
            assert not re.search(r"(?<![-=.])->(?!>)", block), name


def test_at_least_three_templates_use_cjk_labels():
    cjk = [n for n in EXPECTED if CJK.search(sections(_read(n))["Mermaid"])]
    assert len(cjk) >= 3, cjk


# concern: A parallel task join silently losing one required prerequisite.
def test_task_dependencies_route_and_show_parallel_join():
    skill = SKILL_MD.read_text(encoding="utf-8")
    text = _read("12-task-dependencies.md")
    assert "`templates/12-task-dependencies.md`" in skill
    assert "parallel prerequisites" in skill.lower()
    (mermaid,) = [b for lang, b in fences(sections(text)["Mermaid"]) if lang == "mermaid"]
    for source, target in (("A", "B"), ("A", "C"), ("B", "D"), ("C", "D")):
        assert re.search(rf"\b{source}(?:\[.*?\])? --> {target}\b", mermaid)
    table = sections(text)["Table"]
    for prerequisite, task in (("定義介面契約", "建立 API"),
                               ("定義介面契約", "撰寫用戶端"),
                               ("建立 API", "執行整合測試"),
                               ("撰寫用戶端", "執行整合測試")):
        assert re.search(rf"^\| [A-D]: {prerequisite} \| [A-D]: {task} \|", table, re.MULTILINE)
    ascii_form = sections(text)["ASCII"]
    for label in ("A: 定義介面契約", "B: 建立 API", "C: 撰寫用戶端", "D: 執行整合測試"):
        assert label in ascii_form
    assert any(pinned_sentence_ok(sentence, "requires", ("all incoming prerequisites", "A join"))
               for sentence in gate_sentences(sections(text)["When to use"]))


def test_task_dependencies_do_not_confuse_join_with_choice():
    text = _read("12-task-dependencies.md")
    (mermaid,) = [b for lang, b in fences(sections(text)["Mermaid"]) if lang == "mermaid"]
    assert not re.search(r"-->\|(?:yes|no|是|否)\|", mermaid, re.IGNORECASE)


DAG_PIN = ("feeding", ("a required join", "DAG", "lineage"))


def test_dag_signal_routes_to_template_12():
    """A1 positive: the Step 1 row routing to template 12 names DAG and lineage."""
    assert pinned_sentence_ok("parallel prerequisites or a DAG / data lineage feeding a required join", *DAG_PIN)
    assert not pinned_sentence_ok("not a DAG / data lineage feeding a required join", *DAG_PIN)
    skill = SKILL_MD.read_text(encoding="utf-8")
    (row,) = [line for line in skill.splitlines()
              if line.startswith("|") and "`templates/12-task-dependencies.md`" in line]
    signals = row.strip("|").split("|")[1].strip()
    assert pinned_sentence_ok(signals, *DAG_PIN), signals


def test_template_12_ascii_has_no_plus_arrow():
    """A1 negative: the dependency template no longer teaches `+-->`."""
    text = _read("12-task-dependencies.md")
    assert "+-->" not in text
    assert "+--" not in sections(text)["ASCII"]


def _grid(block):
    """Map (row, display column) -> glyph; a wide character takes one key."""
    grid = {}
    for row, line in enumerate(block.splitlines()):
        col = 0
        for ch in line:
            grid[row, col] = ch
            col += display_width(ch)
    return grid


def test_template_dag_every_node_connected():
    """A2 positive: every box in the DAG examples has a junction on its edge."""
    text = _read("12-task-dependencies.md")
    blocks = [b for lang, b in fences(sections(text)["ASCII"]) if lang == ""]
    labels = []
    for block in blocks:
        grid = _grid(block)
        for (row, left), ch in sorted(grid.items()):
            if ch != "┌":
                continue
            right = min(c for (r, c), g in grid.items() if r == row and c > left and g == "┐")
            bottom = min(r for (r, c), g in grid.items() if c == left and r > row and g == "└")
            label = "".join(grid.get((row + 1, c), "") for c in range(left + 1, right)).strip()
            edges = ([grid.get((bottom, c)) for c in range(left, right + 1)]
                     + [grid.get((row, c)) for c in range(left, right + 1)])
            assert "┬" in edges or "┴" in edges, f"unconnected node: {label}"
            labels.append(label)
    for label in ("A: 定義介面契約", "B: 建立 API", "C: 撰寫用戶端", "D: 執行整合測試"):
        assert label in labels, labels
    assert labels.count("dim_store") == 2, labels  # one wide fan-in, split in two


def _boxes(block):
    """Return (name, description line count, top-edge `┴` count) per box."""
    grid = _grid(block)
    boxes = []
    for (row, left), ch in sorted(grid.items()):
        if ch != "┌":
            continue
        right = min(c for (r, c), g in grid.items() if r == row and c > left and g == "┐")
        bottom = min(r for (r, c), g in grid.items() if c == left and r > row and g == "└")
        separators = [r for r in range(row + 1, bottom) if grid.get((r, left)) == "├"]
        name = "".join(grid.get((row + 1, c), "") for c in range(left + 1, right)).strip()
        described = bottom - separators[0] - 1 if separators else 0
        fan_in = [grid.get((row, c)) for c in range(left, right + 1)].count("┴")
        boxes.append((name, described, fan_in))
    return boxes


def test_template_12_boxed_block_passes_align():
    """A2 positive: a boxed example gives every box name, `├──┤` and 1-3 description lines."""
    ascii_form = sections(_read("12-task-dependencies.md"))["ASCII"]
    boxed = [b for lang, b in fences(ascii_form) if lang == "" and "├" in b]
    assert boxed, "no boxed-style example block"
    for block in boxed:
        assert analyze(block)[1] == [], analyze(block)[1]
        boxes = _boxes(block)
        assert all(1 <= described <= 3 for _, described, _ in boxes), boxes
        assert any(fan_in >= 2 for _, _, fan_in in boxes), "no fan-in box"
        assert CJK.search(block) and "▼" in block and "┬" in block


STYLE_PINS = (("Use", ("the boxed style when every description fits in three lines", "the width ceiling")),
              ("put", ("descriptions in a table", "one model per cell")),
              ("follow", ("that request", "explicitly asks for either style")))
WIDTH_PINS = (("is", ("180 display columns", "The width ceiling")),
              ("replaces", ("the default", "A width the user names")),
              ("stays", ("in one code block", "A diagram within the ceiling")))


def _pins_hold(text, pins):
    sentences = gate_sentences(text)
    return [literals for verb, literals in pins
            if not any(pinned_sentence_ok(s, verb, literals) for s in sentences)]


def test_template_12_states_style_condition():
    """A3 positive: template 12 states when the boxed style and the table style apply."""
    assert _pins_hold("Use the boxed style when every description fits in three lines and each row "
                      "fits the width ceiling.", STYLE_PINS[:1]) == []
    assert _pins_hold("Never use the boxed style when every description fits in three lines and each "
                      "row fits the width ceiling.", STYLE_PINS[:1]) != []
    assert _pins_hold(sections(_read("12-task-dependencies.md"))["ASCII"], STYLE_PINS) == []


def test_template_12_width_180():
    """A4 positive: the DAG ceiling is 180 columns, user-replaceable, unsplit within it."""
    assert _pins_hold(sections(_read("12-task-dependencies.md"))["ASCII"], WIDTH_PINS) == []


def test_template_12_has_no_72_rule():
    """A4 negative: template 12 keeps no 72-column rule; 180 stays out of other templates."""
    assert not re.search(r"\b72\b", _read("12-task-dependencies.md"))
    for name in EXPECTED:
        if name != "12-task-dependencies.md":
            assert not re.search(r"\b180\b", _read(name)), name


def test_skill_routes_to_winning_approach():
    """A6 positive: the hand-drawn template keeps its boxed style; no `dag` generator shape exists."""
    ascii_form = sections(_read("12-task-dependencies.md"))["ASCII"]
    assert any(lang == "" and "├" in block for lang, block in fences(ascii_form))
    assert _pins_hold(ascii_form, STYLE_PINS[:1]) == []
    try:
        render("dag", {})
    except ValueError as exc:
        assert "unknown shape" in str(exc)
    else:
        raise AssertionError("generate.py accepted a `dag` shape")


def test_losing_approach_removed():
    """A6 negative: the generator spike is deleted and nothing under loom-workflow/ names it."""
    repo = SKILL_DIR.parents[2]
    marker = "gen_" + "dag"  # split so this file does not name itself
    assert not (repo / f"docs/loom/2026-12-04-visualization-boxed-dag-nodes/evidence/{marker}_spike.py").exists()
    named = [p for p in (repo / "loom-workflow").rglob("*")
             if p.is_file() and p.suffix != ".pyc" and marker in p.read_text(encoding="utf-8", errors="ignore")]
    assert named == []


def test_template_12_style_checked_after_split():
    """A3 (a): the row-width condition is checked on every sub-diagram after a fan-in split."""
    pin = (("applies", ("when every sub-diagram's rows fit", "after any fan-in split")),)
    assert _pins_hold(sections(_read("12-task-dependencies.md"))["ASCII"], pin) == []


def test_template_12_any_box_repeats_across_sub_diagrams():
    """A2 (b): any box may repeat across sub-diagrams, once per block, with a same-model line."""
    pins = (("may", ("repeat across sub-diagrams", "Any box", "inside one code block each box appears once")),
            ("add", ("one line telling the reader", "is the same model")))
    assert _pins_hold(sections(_read("12-task-dependencies.md"))["ASCII"], pins) == []


def test_template_12_layer_labels_only_for_several_layers():
    """A2 (c): rows carry layer labels only when the diagram spans more than one layer."""
    pins = (("label", ("each layer at the left", "spans more than one layer")),
            ("name", ("that layer once in the prose", "every model sits in one layer")))
    assert _pins_hold(sections(_read("12-task-dependencies.md"))["ASCII"], pins) == []


def test_template_12_boxed_body_is_supplied_description():
    """A2 (d): a boxed body is the supplied description as given, overriding node-structure."""
    pins = (("is", ("the supplied description", "copied as given", "at most three lines")),
            ("overrides", ("the `references/node-structure.md` rule", "In the boxed style the supplied description")),
            ("reword", ("a description only when `align.py` fails", "out of the column that sets")))
    assert _pins_hold(sections(_read("12-task-dependencies.md"))["ASCII"], pins) == []


def test_cross_role_workflow_routes_owned_steps_and_handoffs():
    skill = SKILL_MD.read_text(encoding="utf-8")
    text = _read("13-cross-role-workflow.md")
    assert "`templates/13-cross-role-workflow.md`" in skill
    assert "work ownership" in skill.lower()
    assert "Owner" in sections(text)["Table"]
    for owner, step in (("產品", "提出需求"), ("設計", "擬定流程"), ("工程", "實作流程")):
        assert re.search(rf"^\| [A-C] \| {owner} \| {step} \|", sections(text)["Table"], re.MULTILINE)
        assert f"[{owner}]" in sections(text)["ASCII"]
        assert step in sections(text)["ASCII"]
    (mermaid,) = [b for lang, b in fences(sections(text)["Mermaid"]) if lang == "mermaid"]
    for owner, role, node, step in (("Product", "產品", "A", "提出需求"),
                                   ("Design", "設計", "B", "擬定流程"),
                                   ("Engineering", "工程", "C", "實作流程")):
        assert re.search(rf'subgraph {owner}\["{role}"\]\s+{node}\["{node}: {step}"\]\s+end', mermaid)
    assert re.search(r'A -->\|"handoff: 需求說明"\| B', mermaid)
    assert re.search(r'B -->\|"handoff: 流程稿"\| C', mermaid)


def test_cross_role_workflow_is_not_message_only_sequence():
    text = _read("13-cross-role-workflow.md")
    assert any(pinned_sentence_ok(sentence, "use", ("`templates/06-actor-sequence.md`",
                                                      "message exchange ordered in time"))
               for sentence in gate_sentences(sections(text)["When to use"]))
    (mermaid,) = [b for lang, b in fences(sections(text)["Mermaid"]) if lang == "mermaid"]
    assert "sequenceDiagram" not in mermaid


def test_skill_declines_vault_target(tmp_path):
    text = SKILL_MD.read_text(encoding="utf-8")
    boundary = sections(text).get("Boundary", "")
    assert "scripts/detect_client.py --target" in boundary
    assert "obsidian:obsidian-mermaid-visualizer" in boundary

    vault = tmp_path / "vault"
    (vault / ".obsidian").mkdir(parents=True)
    note = vault / "notes" / "diagram.md"
    result = subprocess.run(
        [sys.executable, str(SCRIPTS / "detect_client.py"), "--target", str(note)],
        capture_output=True, text=True, check=True,
    )
    assert json.loads(result.stdout)["obsidian_vault"] is True


NEGATION_RE = re.compile(r"\b(?:not|never|no|none|without|unless|except|avoid)\b|n't", re.IGNORECASE)


def gate_sentences(block):
    return re.split(r"(?<=[.!?])\s+", " ".join(block.split()))


def pinned_sentence_ok(sentence, verb, literals):
    """True when every literal is in the sentence, an affirmative `verb`
    precedes the primary literal (literals[0]), and no negation token remains once the
    pinned literals themselves are removed."""
    if not all(lit in sentence for lit in literals):
        return False
    head = sentence[:sentence.index(literals[0])]
    if not re.search(rf"\b{re.escape(verb)}\b", head, re.IGNORECASE):
        return False
    rest = sentence
    for lit in literals:
        rest = rest.replace(lit, " ")
    return not NEGATION_RE.search(rest)


MERMAID_GATE = "loom-visualization.mermaid-only-when-confirmed"
MERMAID_PIN = ("Use", ("Mermaid only when you have no shell", "claude.ai", "Claude Desktop chat"))
TABLE_ASCII_PIN = ("gets", ("markdown table", "Everywhere else"))


def test_pinned_sentence_affirmative_example_accepted():
    sentence = ("Use Mermaid only when you have no shell and your own host is "
                "claude.ai or the Claude Desktop chat.")
    assert pinned_sentence_ok(sentence, *MERMAID_PIN)


def test_pinned_sentence_negated_example_rejected():
    sentence = ("Never use Mermaid only when you have no shell and your own host is "
                "claude.ai or the Claude Desktop chat.")
    assert not pinned_sentence_ok(sentence, *MERMAID_PIN)


def test_mermaid_gate_paragraph_present_requires_confirmed_host():
    text = SKILL_MD.read_text(encoding="utf-8")
    match = re.search(
        rf"<!--\s*gate:\s*{re.escape(MERMAID_GATE)}\s*-->(.*?)<!--\s*/gate\s*-->",
        text, re.DOTALL,
    )
    assert match, f"no {MERMAID_GATE} gate block in SKILL.md"
    sentences = gate_sentences(match.group(1))
    for verb, literals in (MERMAID_PIN, TABLE_ASCII_PIN):
        assert any(pinned_sentence_ok(s, verb, literals) for s in sentences), (
            f"no affirmative, un-negated sentence pins {literals!r}"
        )


OBSIDIAN_GATE = "loom-visualization.obsidian-boundary"
CHAT_PROCEEDS_PIN = ("proceeds", ("even when the working directory is inside an Obsidian vault",
                                  "chat answer"))


def test_chat_proceeds_pin_affirmative_example_accepted():
    sentence = ("A chat answer proceeds normally even when the working directory "
                "is inside an Obsidian vault.")
    assert pinned_sentence_ok(sentence, *CHAT_PROCEEDS_PIN)


def test_chat_proceeds_pin_negated_example_rejected():
    sentence = ("A chat answer never proceeds normally even when the working directory "
                "is inside an Obsidian vault.")
    assert not pinned_sentence_ok(sentence, *CHAT_PROCEEDS_PIN)


def test_obsidian_gate_paragraph_chat_in_vault_cwd_proceeds():
    text = SKILL_MD.read_text(encoding="utf-8")
    match = re.search(
        rf"<!--\s*gate:\s*{re.escape(OBSIDIAN_GATE)}\s*-->(.*?)<!--\s*/gate\s*-->",
        text, re.DOTALL,
    )
    assert match, f"no {OBSIDIAN_GATE} gate block in SKILL.md"
    block = match.group(1)
    assert "--target" in block
    assert any(pinned_sentence_ok(s, *CHAT_PROCEEDS_PIN) for s in gate_sentences(block)), (
        "no affirmative, un-negated sentence says a chat answer proceeds in a vault cwd"
    )


# Acceptance 8: a markdown table is the default form for shaped content, and
# the drawn form is chosen by the destination, never by the client.

CLIENT_MATRIX = SKILL_DIR / "references" / "client-matrix.md"
DETECT_CLIENT = SKILL_DIR / "scripts" / "detect_client.py"

# A rule that picks the drawn form because of the client the agent runs in.
ASCII_BY_CLIENT = re.compile(
    r"(?:remote[ _]viewer|terminal client|because of the client)[^.]*\bASCII\b"
    r"|\bstay ASCII\b",
    re.IGNORECASE,
)


def test_shaped_content_defaults_to_a_markdown_table():
    """A8 positive: the client matrix makes the table the default form."""
    matrix = CLIENT_MATRIX.read_text(encoding="utf-8")
    rows = [line for line in matrix.splitlines()
            if line.startswith("|") and not re.match(r"^\|[\s:|-]+\|\s*$", line)]
    header, body = rows[0], rows[1:]
    cells = [c.strip() for c in header.strip("|").split("|")]
    assert "Form in a chat reply" in cells, cells
    column = cells.index("Form in a chat reply")
    for row in body:
        form = [c.strip() for c in row.strip("|").split("|")][column]
        assert "markdown table" in form, row


def test_remote_viewer_no_longer_forces_ascii():
    """A8 negative: no rule picks the drawn form because of the client."""
    assert ASCII_BY_CLIENT.search(
        "When `remote_viewer` is `true`, send the ASCII form in a code block."
    ), "detector misses the client-driven rule it exists to catch"
    assert ASCII_BY_CLIENT.search("; remote viewer attached, stay ASCII")
    assert not ASCII_BY_CLIENT.search(
        "The drawn ASCII form is for a destination that does not render markdown."
    ), "detector flags a destination-driven rule"

    templates = sorted(TEMPLATES.glob("*.md"))
    assert templates, "no templates found to scan"
    for path in (SKILL_MD, CLIENT_MATRIX, DETECT_CLIENT, *templates):
        flat = " ".join(path.read_text(encoding="utf-8").split())
        hit = ASCII_BY_CLIENT.search(flat)
        assert not hit, f"{path.name}: {hit.group(0)!r}"


def test_w2_02_templates_adopt_node_structure():
    """REQ-2 / Acceptance #2: templates show the node structure in ASCII and Mermaid."""
    # Generated examples demonstrate structured nodes (title + body).
    # 02-linear-steps: at least one step carries {"title":..., "body":[...]}
    examples = generator_examples(_read("02-linear-steps.md"))
    assert examples, "02: no generator example"
    assert any(
        isinstance(step, dict) and "title" in step and "body" in step
        for _, payload, _ in examples
        for step in payload.get("steps", [])
    ), "02: payload must include at least one structured step"

    # 07-hierarchy: at least one node label is a structured dict
    def _has_structured_label(node):
        label = node.get("label")
        if isinstance(label, dict) and "title" in label and "body" in label:
            return True
        return any(_has_structured_label(child) for child in node.get("children") or [])

    examples = generator_examples(_read("07-hierarchy.md"))
    assert examples
    assert any(
        _has_structured_label(payload.get("node", {}))
        for _, payload, _ in examples
    ), "07: payload must include at least one structured node label"

    # 08-system-architecture: at least one layer name is a structured dict
    examples = generator_examples(_read("08-system-architecture.md"))
    assert examples
    assert any(
        isinstance(layer.get("name"), dict) and "title" in layer.get("name", {}) and "body" in layer.get("name", {})
        for _, payload, _ in examples
        for layer in payload.get("layers", [])
    ), "08: payload must include at least one structured layer name"

    # Hand-authored ASCII (03, 04, 05) use the three-segment box structure (tee separator)
    tee_separator = re.compile(r"├[─━]+┤")
    for name in ("03-branching-decision.md", "04-reasoning-chain.md", "05-state-lifecycle.md"):
        ascii_block = [b for lang, b in fences(sections(_read(name))["ASCII"]) if lang == ""][0]
        assert tee_separator.search(ascii_block), f"{name}: no tee separator in ASCII box"

    # Mermaid: rectangles use div-label structure (02, 04, 08), diamonds/states stay title-only (03, 05)
    div_label = "<div style='text-align:left'>"
    for name in ("02-linear-steps.md", "04-reasoning-chain.md", "08-system-architecture.md"):
        mermaid = [b for lang, b in fences(sections(_read(name))["Mermaid"]) if lang == "mermaid"][0]
        assert div_label in mermaid, f"{name}: Mermaid missing div-label structure for structured nodes"

    for name in ("03-branching-decision.md", "05-state-lifecycle.md"):
        mermaid = [b for lang, b in fences(sections(_read(name))["Mermaid"]) if lang == "mermaid"][0]
        assert div_label not in mermaid, f"{name}: Mermaid diamonds/states must stay title-only"


DIV_LABEL = re.compile(r"<div style='text-align:left'>.*?</div>")


def test_template_div_labels_pass_page_verifier_separator():
    """Acceptance 4: div labels in 02, 04, 08 use the verifier's six-U+2501 separator."""
    import verify_cot_html

    for name in ("02-linear-steps.md", "04-reasoning-chain.md", "08-system-architecture.md"):
        (mermaid,) = [b for lang, b in fences(sections(_read(name))["Mermaid"]) if lang == "mermaid"]
        labels = DIV_LABEL.findall(mermaid)
        assert labels, name
        report = verify_cot_html.Report()
        for i, label in enumerate(labels):
            verify_cot_html.check_node_label(f"{name}#{i}", label, report.scoped(name))
        assert report.fails == [], report.fails

    seven = verify_cot_html.Report()
    verify_cot_html.check_node_label("n", labels[0].replace("━" * 6, "━" * 7), seven.scoped("neg"))
    assert any("separator" in msg for msg in seven.fails), seven.fails
