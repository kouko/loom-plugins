"""Recover the edges a boxed DAG drawing shows, and compare them to a payload.

concern: a boxed DAG drawing that looks complete but drops, misroutes or
invents an edge of the payload it was drawn from.

Usage:
    python3 probes/trace_edges.py DIAGRAM.md PAYLOAD.json   (from evidence/)

Reads every fenced code block of DIAGRAM.md. A box is a `┌─…─┐` top edge
whose two corners continue down as `│` to a `└…┘` bottom edge; its name is
the text on the row under the top edge. From each `┬` on a box's bottom edge
the line is followed cell by cell (`│ ─ ▼` straight on, `└ ┘ ┌ ┐` turn, a
`│` met while running sideways or a `─` met while running down is a crossing
and is passed straight through) until it reaches a `┴` on another box's top
edge. Edges are the union over all blocks, keyed by box name, then mapped to
payload ids by title.

Prints, per block: width, line count, boxes, the turns and crossings the
traced lines take, and per box the description line count; then traced edges correct / missing / extra against the payload, any
`┬` whose line breaks off, and any `┴` no line reached. Exits 0 when the
edges match exactly and every line arrives, 1 otherwise.
"""

import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[5] / "loom-workflow" / "skills" / "loom-visualization" / "scripts"))
sys.dont_write_bytecode = True

from width import char_width, display_width  # noqa: E402

DOWN, LEFT, RIGHT, UP = (1, 0), (0, -1), (0, 1), (-1, 0)
TURNS = {  # (corner, heading in) -> heading out
    ("└", DOWN): RIGHT, ("└", LEFT): UP,
    ("┘", DOWN): LEFT, ("┘", RIGHT): UP,
    ("┌", LEFT): DOWN, ("┌", UP): RIGHT,
    ("┐", RIGHT): DOWN, ("┐", UP): LEFT,
}


def blocks(text: str) -> list[list[str]]:
    return [b.splitlines() for b in re.findall(r"^```[^\n]*\n(.*?)^```", text, re.S | re.M)]


def grid(lines: list[str]) -> dict[tuple[int, int], str]:
    """Characters keyed by (row, display column)."""
    cells = {}
    for r, line in enumerate(lines):
        c = 0
        for ch in line:
            cells[(r, c)] = ch
            c += char_width(ch)
    return cells


def find_boxes(cells) -> list[dict]:
    boxes = []
    for (r, c), ch in sorted(cells.items()):
        if ch != "┌":
            continue
        right = c + 1
        while cells.get((r, right)) in ("─", "┴"):
            right += 1
        if cells.get((r, right)) != "┐" or right == c + 1:
            continue
        bottom = r + 1
        while cells.get((bottom, c)) in ("│", "├") and cells.get((bottom, right)) in ("│", "┤"):
            bottom += 1
        if cells.get((bottom, c)) != "└" or cells.get((bottom, right)) != "┘" or bottom == r + 1:
            continue
        name = "".join(cells.get((r + 1, k), "") for k in range(c + 1, right)).strip()
        sep = next((k for k in range(r + 1, bottom) if cells.get((k, c)) == "├"), None)
        body = 0 if sep is None else sum(
            1 for k in range(sep + 1, bottom)
            if "".join(cells.get((k, x), "") for x in range(c + 1, right)).strip())
        boxes.append({"name": name, "top": r, "bottom": bottom, "left": c, "right": right,
                      "body_lines": body})
    return boxes


def follow(cells, start, boxes, tally):
    """Follow the line leaving `start` (a `┬`) down to the box whose `┴` it reaches.

    Adds the line's turns and crossings to `tally`.
    """
    (r, c), heading = start, DOWN
    for _ in range(10_000):
        r, c = r + heading[0], c + heading[1]
        ch = cells.get((r, c))
        if ch == "┴" and heading == DOWN:
            return next((b for b in boxes if b["top"] == r and b["left"] < c < b["right"]), None), (r, c)
        if ch in ("│", "▼") and heading in (DOWN, UP):
            continue
        if ch == "─" and heading in (LEFT, RIGHT):
            continue
        if (ch == "│" and heading in (LEFT, RIGHT)) or (ch == "─" and heading in (DOWN, UP)):
            tally["crossings"] += 1
            continue
        if (ch, heading) in TURNS:
            tally["turns"] += 1
            heading = TURNS[(ch, heading)]
            continue
        return None, (r, c)
    return None, (r, c)


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print(__doc__.split("\n\n")[1], file=sys.stderr)
        return 2
    payload = json.loads(pathlib.Path(argv[1]).read_text())
    by_title = {n["title"]: n["id"] for n in payload["nodes"]}
    want = {tuple(e) for e in payload["edges"]}
    got, problems, seen_names = set(), [], set()
    for k, lines in enumerate(blocks(pathlib.Path(argv[0]).read_text()), 1):
        cells = grid(lines)
        boxes = find_boxes(cells)
        widest = max((display_width(line) for line in lines), default=0)
        reached, tally = set(), {"turns": 0, "crossings": 0}
        for b in boxes:
            seen_names.add(b["name"])
            print(f"  box {b['name']}  body_lines={b['body_lines']}")
            for c in range(b["left"] + 1, b["right"]):
                if cells.get((b["bottom"], c)) != "┬":
                    continue
                target, end = follow(cells, (b["bottom"], c), boxes, tally)
                if target is None:
                    problems.append(f"block {k}: line from {b['name']} breaks at row {end[0] + 1}, col {end[1]}")
                    continue
                reached.add(end)
                up, down = by_title.get(b["name"], b["name"]), by_title.get(target["name"], target["name"])
                got.add((up, down))
        print(f"block {k}: widest {widest}, {len(lines)} lines, {len(boxes)} boxes, "
              f"{tally['turns']} turns, {tally['crossings']} crossings")
        for b in boxes:
            for c in range(b["left"] + 1, b["right"]):
                if cells.get((b["top"], c)) == "┴" and (b["top"], c) not in reached:
                    problems.append(f"block {k}: ┴ on {b['name']} at col {c} reached by no line")
    missing, extra = sorted(want - got), sorted(got - want)
    print(f"edges: {len(want & got)} correct, {len(missing)} missing, {len(extra)} extra "
          f"(payload has {len(want)})")
    for e in missing:
        print(f"  missing {e[0]} -> {e[1]}")
    for e in extra:
        print(f"  extra {e[0]} -> {e[1]}")
    names = set(by_title)
    print(f"names drawn in full: {len(names & seen_names)} of {len(names)}"
          + (f"; unknown boxes: {sorted(seen_names - names)}" if seen_names - names else ""))
    for p in problems:
        print("  " + p)
    return 0 if not missing and not extra and not problems and names <= seen_names else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
