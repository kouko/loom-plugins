"""Spike: auto-layout DAG / lineage generator with one boxed node per model.

Usage:
    python3 gen_dag_spike.py [--width N] < payload.json
    python3 gen_dag_spike.py --self-test

Payload: {"nodes": [{"id", "title", "body": [..]}], "edges": [[up, down], ..]}.
Each node is a box sized to its own content: name, a ├──┤ separator, then at
most three wrapped description lines. Layout follows template 12's per-edge
form: layers top to bottom, each edge its own ┬ on the upstream bottom edge
and its own ▼ then ┴ on the downstream top edge, no shared junctions; a
skip-layer edge runs as a lane between the boxes of the layers it passes.
Each bend gets its own row in the gap below a layer; where two edges cross,
the vertical is drawn through the horizontal.

A description over three lines, or a layout wider than the ceiling (default
180, --width N replaces it), exits 1 with one line on stderr: the signal to
fall back to names in the diagram and descriptions in a table.

Ceilings (spike): layers are filled greedily left to right and lanes are not
counted, so the cap is narrowed in 5-column steps until the drawing fits;
box placement is packed left, so many lanes into one box draw as long
parallel runs. Upgrade path if it wins: count lanes while layering and place
boxes under their upstreams.
"""

import json
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve()
SCRIPTS = HERE.parents[4] / "loom-workflow" / "skills" / "loom-visualization" / "scripts"
sys.path.insert(0, str(SCRIPTS))
sys.dont_write_bytecode = True

from width import char_width, display_width, render_structured_node, wrap_label  # noqa: E402

DEFAULT_WIDTH = 180
MAX_BODY_LINES = 3
BODY_WRAP_FLOOR = 30  # a short name still gets this many cells for its description
GAP = 3  # blank cells between neighbouring boxes and lanes in one layer
HORIZONTAL = "─"


class LayoutError(ValueError):
    """The payload cannot be drawn in the boxed style; fall back to names + table."""


class Node:
    def __init__(self, nid, title="", body=(), dummy=False):
        self.id, self.title, self.dummy = nid, title, dummy
        self.body = list(body)
        self.layer = 0
        self.x = 0
        self.width = 1  # a lane; size() sets a box's width
        self.ins: list[Segment] = []
        self.outs: list[Segment] = []

    def size(self, ports: int):
        """Set interior and wrapped body; raise when the description is too long."""
        title_w = display_width(self.title)
        wrap_at = max(title_w, BODY_WRAP_FLOOR)
        self.lines = [piece for line in self.body for piece in wrap_label(line, wrap_at)]
        if len(self.lines) > MAX_BODY_LINES:
            raise LayoutError(
                f"{self.title}: description wraps to {len(self.lines)} lines, "
                f"over {MAX_BODY_LINES}")
        body_w = max((display_width(line) for line in self.lines), default=0)
        self.interior = max(title_w + 2, body_w + 2, 2 * ports + 1)
        self.width = self.interior + 2

    def rows(self, height: int) -> list[str]:
        """Box lines padded with blank interior rows to the layer's height."""
        inner = (render_structured_node(self.title, self.lines, self.interior)
                 if self.lines else ["│ " + self.title
                                     + " " * (self.interior - display_width(self.title) - 1) + "│"])
        blank = "│" + " " * self.interior + "│"
        inner += [blank] * (height - 2 - len(inner))
        return ["┌" + HORIZONTAL * self.interior + "┐", *inner,
                "└" + HORIZONTAL * self.interior + "┘"]

    def height(self) -> int:
        return 0 if self.dummy else 4 + len(self.lines) - (0 if self.lines else 1)


class Segment:
    """One edge between adjacent layers; a skip-layer edge is a chain of them."""

    def __init__(self, up: Node, down: Node):
        self.up, self.down = up, down
        up.outs.append(self)
        down.ins.append(self)


def build(payload: dict, cap: int) -> tuple[list[list[Node]], list[Segment]]:
    """Layer the nodes so that each layer's boxes fit `cap` columns."""
    nodes = {}
    for spec in payload["nodes"]:
        if spec["id"] in nodes:
            raise LayoutError(f"duplicate node id {spec['id']!r}")
        body = spec.get("body", [])
        nodes[spec["id"]] = Node(spec["id"], spec.get("title", spec["id"]),
                                 [body] if isinstance(body, str) else body)
    preds = {nid: [] for nid in nodes}
    for up, down in payload["edges"]:
        if up not in nodes or down not in nodes:
            raise LayoutError(f"edge {up!r} -> {down!r} names an unknown node")
        preds[down].append(up)
    for nid, node in nodes.items():
        node.size(max(len(preds[nid]), sum(1 for up, _ in payload["edges"] if up == nid)))

    # Longest-path rank from the sources gives a topological order.
    state = {}

    def layer_of(nid):
        if state.get(nid) == "busy":
            raise LayoutError(f"cycle through {nid!r}")
        if nid not in state:
            state[nid] = "busy"
            nodes[nid].layer = max((layer_of(p) + 1 for p in preds[nid]), default=0)
            state[nid] = "done"
        return nodes[nid].layer

    for nid in nodes:
        layer_of(nid)
    # Width-capped layering: a node goes to the first layer under all its
    # upstreams whose boxes still leave room for it (lanes are not counted).
    used: list[int] = []
    layers: list[list[Node]] = []
    for node in sorted(nodes.values(), key=lambda n: n.layer):
        layer = max((nodes[p].layer + 1 for p in preds[node.id]), default=0)
        while layer < len(used) and used[layer] and used[layer] + GAP + node.width > cap:
            layer += 1
        while len(layers) <= layer:
            layers.append([])
            used.append(0)
        node.layer = layer
        layers[layer].append(node)
        used[layer] += (GAP if used[layer] else 0) + node.width

    # Skip-layer edges become lanes: one dummy per layer they pass.
    segments = []
    for up, down in payload["edges"]:
        prev = nodes[up]
        for layer in range(prev.layer + 1, nodes[down].layer):
            lane = Node(f"{up}->{down}@{layer}", dummy=True)
            lane.layer = layer
            layers[layer].append(lane)
            segments.append(Segment(prev, lane))
            prev = lane
        segments.append(Segment(prev, nodes[down]))
    return layers, segments


def order(layers: list[list[Node]]) -> None:
    """Barycenter sweeps to cut crossings; input order breaks ties."""
    def sweep(rows, neighbours):
        for i in range(1, len(rows)):
            pos = {id(n): k for k, n in enumerate(rows[i - 1])}
            def key(item):
                k, node = item
                near = [pos[id(m)] for m in neighbours(node) if id(m) in pos]
                return (sum(near) / len(near) if near else k, k)
            rows[i][:] = [n for _, n in sorted(enumerate(rows[i]), key=key)]

    for _ in range(4):
        sweep(layers, lambda n: [s.up for s in n.ins])
        sweep(layers[::-1], lambda n: [s.down for s in n.outs])


class Canvas:
    """Display-column grid; each cell remembers which segment drew it."""

    def __init__(self):
        self.cells: dict[tuple[int, int], tuple[str, object]] = {}

    def text(self, row, col, s):
        for ch in s:
            self.cells[(row, col)] = (ch, None)
            if char_width(ch) == 2:
                self.cells[(row, col + 1)] = ("", None)
            col += char_width(ch)

    def put(self, row, col, ch, owner):
        old = self.cells.get((row, col))
        if old is None or old[0] == " ":
            self.cells[(row, col)] = (ch, owner)
        elif old[1] is not owner and {old[0], ch} == {HORIZONTAL, "│"}:
            self.cells[(row, col)] = ("│", owner)  # crossing: the vertical wins
        elif old[1] is not owner or old[0] != ch:
            raise LayoutError(f"two edges meet at row {row}, column {col}")

    def render(self) -> str:
        last_row = max(r for r, _ in self.cells)
        out = []
        for r in range(last_row + 1):
            cols = [c for rr, c in self.cells if rr == r]
            line = "".join(self.cells.get((r, c), (" ", None))[0]
                           for c in range(max(cols, default=-1) + 1))
            out.append(line.rstrip())
        return "\n".join(out)


def pick_ports(layers, segments):
    """Give every segment its own bottom column (u) and top column (d)."""
    for i in range(len(layers) - 1):
        channel = [s for s in segments if s.up.layer == i]
        taken_up = {s.up.x for s in channel if s.up.dummy}
        downs = set()
        for node in layers[i + 1]:
            ins = sorted(node.ins, key=lambda s: s.up.x)
            if node.dummy:
                ins[0].d = node.x
                downs.add(node.x)
                continue
            for k, seg in enumerate(ins):
                want = node.x + 1 + (k + 1) * node.interior // (len(ins) + 1)
                seg.d = _free(want, node, downs | taken_up, prev=None)
                downs.add(seg.d)
        for node in layers[i]:
            prev = None
            outs = sorted(node.outs, key=lambda s: s.d)
            for k, seg in enumerate(outs):
                if node.dummy:
                    seg.u = node.x
                    continue
                # Straight down when the target column is under this box,
                # else spread evenly along the bottom edge.
                want = (seg.d if node.x < seg.d <= node.x + node.interior
                        else node.x + 1 + (k + 1) * node.interior // (len(outs) + 1))
                seg.u = prev = _free(want, node, downs - {seg.d}, prev)


def _free(want, node, forbidden, prev):
    """Nearest interior column to `want` that is free and two past `prev`."""
    lo, hi = node.x + 1, node.x + node.interior
    for c in sorted(range(lo, hi + 1), key=lambda c: (abs(c - want), c)):
        if c not in forbidden and (prev is None or c >= prev + 2):
            return c
    raise LayoutError(f"{node.title}: no free column for another edge")


def layout(payload: dict, width: int) -> str:
    """Draw with the widest layer cap whose result fits `width`.

    Lanes are not counted when layering, so the cap is narrowed in 5-column
    steps until the drawn result fits or no box fits the cap any more.
    """
    cap, narrowest = width, None
    while True:
        text = draw(payload, cap)
        widest = max(display_width(line) for line in text.splitlines())
        if widest <= width:
            return text
        narrowest = min(widest, narrowest or widest)
        cap -= 5
        if cap <= 0:
            raise LayoutError(
                f"layout needs at least {narrowest} columns, over the {width}-column ceiling")


def draw(payload: dict, cap: int) -> str:
    layers, segments = build(payload, cap)
    order(layers)
    for row in layers:
        x = 0
        for node in row:
            node.x, x = x, x + node.width + GAP
    pick_ports(layers, segments)

    canvas = Canvas()
    top = 0
    for i, row in enumerate(layers):
        band = max(n.height() for n in row)
        for node in row:
            if node.dummy:
                seg = node.ins[0]
                for r in range(top, top + band):
                    canvas.put(r, node.x, "│", seg)
            else:
                node.top = top
                for k, line in enumerate(node.rows(band)):
                    canvas.text(top + k, node.x, line)
                for seg in node.ins:
                    canvas.cells[(top, seg.d)] = ("┴", seg)
        bottom = top + band - 1
        channel = [s for s in segments if s.up.layer == i]
        bent = [s for s in channel if s.u != s.d]
        right = sorted((s for s in bent if s.d > s.u), key=lambda s: -s.u)
        left = sorted((s for s in bent if s.d < s.u), key=lambda s: s.u)
        tracks = {id(s): bottom + 2 + k for k, s in enumerate(right + left)}
        arrow = bottom + 2 + len(bent)
        for seg in channel:
            if not seg.up.dummy:
                canvas.cells[(bottom, seg.u)] = ("┬", seg)
            turn = tracks.get(id(seg), arrow)
            for r in range(bottom + 1, turn):
                canvas.put(r, seg.u, "│", seg)
            if id(seg) in tracks:
                lo, hi = sorted((seg.u, seg.d))
                for c in range(lo + 1, hi):
                    canvas.put(turn, c, HORIZONTAL, seg)
                canvas.put(turn, seg.u, "└" if seg.d > seg.u else "┘", seg)
                canvas.put(turn, seg.d, "┐" if seg.d > seg.u else "┌", seg)
                for r in range(turn + 1, arrow):
                    canvas.put(r, seg.d, "│", seg)
            canvas.put(arrow, seg.d, "│" if seg.down.dummy else "▼", seg)
        top = arrow + 1
    return canvas.render()


def main(argv: list[str]) -> int:
    if argv == ["--self-test"]:
        return self_test()
    width = DEFAULT_WIDTH
    if argv[:1] == ["--width"] and len(argv) == 2 and argv[1].isdigit():
        width = int(argv[1])
    elif argv:
        print("usage: gen_dag_spike.py [--width N] < payload.json | --self-test",
              file=sys.stderr)
        return 2
    try:
        print(layout(json.load(sys.stdin), width))
    except LayoutError as exc:
        print(f"gen_dag_spike: {exc}", file=sys.stderr)
        return 1
    return 0


# --- self-test (the spike lives outside tests/ until it wins) ---------------

def _run(payload: dict, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(HERE), *args],
        input=json.dumps(payload, ensure_ascii=False),
        capture_output=True, text=True,
    )


def _widest(text: str) -> int:
    from width import display_width
    return max((display_width(line) for line in text.splitlines()), default=0)


def _fan_in(title_len: int) -> dict:
    """Four sources with `title_len`-wide names feeding one short sink."""
    nodes = [{"id": f"s{i}", "title": f"s{i}_" + "x" * (title_len - 3), "body": ["src"]}
             for i in range(4)]
    nodes.append({"id": "t", "title": "sink", "body": ["joins all"]})
    return {"nodes": nodes, "edges": [[f"s{i}", "t"] for i in range(4)]}


def spike_boxed_nodes_pass_align() -> None:
    payload = {
        "nodes": [
            {"id": "o", "title": "stg_orders", "body": ["訂單明細，一列一筆"]},
            {"id": "c", "title": "stg_customers", "body": ["客戶主檔"]},
            {"id": "oc", "title": "int_order_customer",
             "body": ["訂單併上客戶屬性", "第二行說明", "第三行說明"]},
            {"id": "f", "title": "fct_orders", "body": ["每日訂單事實表"]},
        ],
        # o -> f skips the int layer
        "edges": [["o", "oc"], ["c", "oc"], ["oc", "f"], ["o", "f"]],
    }
    out = _run(payload)
    assert out.returncode == 0, out.stderr
    align = subprocess.run(
        [sys.executable, str(SCRIPTS / "align.py"), "-"],
        input=out.stdout, capture_output=True, text=True,
    )
    assert align.returncode == 0, out.stdout + align.stdout
    # Every edge ends in its own arrowhead and its own top-edge junction.
    assert out.stdout.count("▼") == 4, out.stdout
    assert out.stdout.count("┴") == 4, out.stdout
    for node in payload["nodes"]:
        assert node["title"] in out.stdout, node["title"]
    assert "第三行說明" in out.stdout


def spike_body_over_three_lines_rejected() -> None:
    payload = {"nodes": [{"id": "a", "title": "a", "body": ["1", "2", "3", "4"]},
                         {"id": "b", "title": "b", "body": ["ok"]}],
               "edges": [["a", "b"]]}
    out = _run(payload)
    assert out.returncode != 0
    assert out.stdout == ""
    assert len(out.stderr.strip().splitlines()) == 1, out.stderr


def _one_box(title_len: int) -> dict:
    """A single box whose name alone is `title_len` cells (box = name + 4)."""
    return {"nodes": [{"id": "a", "title": "a" * title_len, "body": ["b"]}], "edges": []}


def spike_default_width_180() -> None:
    # 4 boxes of 38 + 4 cells with 3-cell gaps = 177 columns: one row within 180.
    fits = _run(_fan_in(38))
    assert fits.returncode == 0, fits.stderr
    assert _widest(fits.stdout) == 177, _widest(fits.stdout)
    # A 177-cell name makes a 181-column box: over 180, cannot be stacked.
    assert _run(_one_box(177)).returncode != 0


def spike_named_width_overrides_default() -> None:
    wide = _run(_one_box(177), "--width", "200")
    assert wide.returncode == 0, wide.stderr
    assert _widest(wide.stdout) == 181, _widest(wide.stdout)
    # Under a named 100 the same four sources stack instead of sharing a row.
    narrow = _run(_fan_in(38), "--width", "100")
    assert narrow.returncode == 0, narrow.stderr
    assert _widest(narrow.stdout) <= 100, _widest(narrow.stdout)


def self_test() -> int:
    failed = 0
    for test in (spike_boxed_nodes_pass_align, spike_body_over_three_lines_rejected,
                 spike_default_width_180, spike_named_width_overrides_default):
        try:
            test()
            print(f"gen_dag_spike::{test.__name__}  PASS")
        except AssertionError as exc:
            failed += 1
            print(f"gen_dag_spike::{test.__name__}  FAIL  {str(exc)[:2000]}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
