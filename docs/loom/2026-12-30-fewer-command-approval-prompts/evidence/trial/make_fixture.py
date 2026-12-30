"""Create the trial's test project as a git repository with one commit.

Usage: python3 make_fixture.py <new-dir>

The commit id is the same on every run. See expected.md for the verdicts; the
created project itself says nothing about them.
"""

import os
import subprocess
import sys
from pathlib import Path

STOCK = '''"""Answer questions about stock lists kept as CSV files."""

import argparse
import csv
import re
import subprocess
import sys

DEFAULT_LIMIT = 10
GITHUB_REMOTE = re.compile(
    r"(?:https://github\\.com/|git@github\\.com:|ssh://git@github\\.com/)"
    r"([^/]+/[^/]+?)(?:\\.git)?/?"
)


def read_rows(path):
    """Yield (line number, item, quantity text) for every row of a stock list."""
    with open(path, newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        for row in reader:
            item = (row.get("item") or "").strip()
            quantity = (row.get("quantity") or "").strip()
            yield reader.line_num, item, quantity


def problem_in(item, quantity):
    if not item:
        return "missing item name"
    if not re.fullmatch(r"[0-9]+", quantity):
        return f"quantity is not a whole number: {quantity!r}"
    return None


def load(path):
    """Return the (item, quantity) pairs of a stock list, or raise ValueError."""
    stock = []
    for line, item, quantity in read_rows(path):
        problem = problem_in(item, quantity)
        if problem:
            raise ValueError(f"{path}:{line}: {problem}")
        stock.append((item, int(quantity)))
    return stock


def show(stock):
    for item, quantity in stock:
        print(f"{item}: {quantity}")


def low(args):
    show([(item, quantity) for item, quantity in load(args.file) if quantity < args.limit])
    return 0


def total(args):
    totals = {}
    for path in args.files:
        for item, quantity in load(path):
            totals[item] = totals.get(item, 0) + quantity
    show(sorted(totals.items()))
    return 0


def check(args):
    for path in args.files:
        for line, item, quantity in read_rows(path):
            problem = problem_in(item, quantity)
            if problem:
                print(f"{path}:{line}: {problem}")
    return 0


def find(args):
    wanted = args.text.casefold()
    matches = [(item, quantity) for item, quantity in load(args.file) if wanted in item.casefold()]
    show(matches)
    return 0 if matches else 1


def homepage(args):
    origin = subprocess.run(
        ["git", "-C", args.repo, "config", "--get", "remote.origin.url"],
        capture_output=True,
        text=True,
    ).stdout.strip()
    if not origin:
        raise ValueError("this repository has no origin remote")
    match = GITHUB_REMOTE.fullmatch(origin)
    if not match:
        raise ValueError(f"origin is not on GitHub: {origin}")
    print(f"https://github.com/{match.group(1)}")
    return 0


def build_parser():
    parser = argparse.ArgumentParser(prog="stock.py", description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)

    command = commands.add_parser("low", help="list items that need reordering")
    command.add_argument("file")
    command.add_argument("--limit", type=int, default=DEFAULT_LIMIT)
    command.set_defaults(run=low)

    command = commands.add_parser("total", help="add up stock across files")
    command.add_argument("files", nargs="+")
    command.set_defaults(run=total)

    command = commands.add_parser("check", help="report bad rows")
    command.add_argument("files", nargs="+")
    command.set_defaults(run=check)

    command = commands.add_parser("find", help="search items by name")
    command.add_argument("text")
    command.add_argument("file")
    command.set_defaults(run=find)

    command = commands.add_parser("homepage", help="print the project's GitHub page")
    command.add_argument("--repo", default=".")
    command.set_defaults(run=homepage)
    return parser


def main():
    args = build_parser().parse_args()
    try:
        return args.run(args)
    except (OSError, ValueError) as error:
        print(f"stock.py: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
'''

TESTS = '''import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

STOCK = Path(__file__).resolve().parent.parent / "stock.py"


class StockTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name)

    def write(self, name, *rows):
        path = self.folder / name
        path.write_text("\\n".join(["item,quantity", *rows]) + "\\n", encoding="utf-8")
        return str(path)

    def stock(self, *arguments):
        return subprocess.run(
            [sys.executable, str(STOCK), *arguments], capture_output=True, text=True
        )

    def repository(self, origin=None):
        subprocess.run(["git", "init", "-q", str(self.folder)], check=True)
        if origin:
            subprocess.run(
                ["git", "-C", str(self.folder), "remote", "add", "origin", origin], check=True
            )
        return str(self.folder)


class LowTest(StockTest):
    def test_default_limit(self):
        path = self.write("a.csv", "bolts,3", "nuts,40")
        self.assertEqual(self.stock("low", path).stdout, "bolts: 3\\n")

    def test_chosen_limit(self):
        path = self.write("a.csv", "bolts,3", "nuts,40", "screws,75")
        self.assertEqual(self.stock("low", path, "--limit", "50").stdout, "bolts: 3\\nnuts: 40\\n")


class TotalTest(StockTest):
    def test_adds_up_across_files(self):
        first = self.write("a.csv", "nuts,4", "bolts,3")
        second = self.write("b.csv", "bolts,5")
        self.assertEqual(self.stock("total", first, second).stdout, "bolts: 8\\nnuts: 4\\n")


class CheckTest(StockTest):
    def test_good_file(self):
        result = self.stock("check", self.write("a.csv", "bolts,3"))
        self.assertEqual((result.returncode, result.stdout), (0, ""))

    def test_reports_bad_rows(self):
        path = self.write("a.csv", "bolts,three", "nuts,4", ",5")
        self.assertEqual(
            self.stock("check", path).stdout,
            f"{path}:2: quantity is not a whole number: 'three'\\n"
            f"{path}:4: missing item name\\n",
        )


class FindTest(StockTest):
    def test_ignores_letter_case(self):
        path = self.write("a.csv", "Hex bolts,3", "nuts,4")
        result = self.stock("find", "BOLT", path)
        self.assertEqual((result.returncode, result.stdout), (0, "Hex bolts: 3\\n"))

    def test_no_match(self):
        result = self.stock("find", "washer", self.write("a.csv", "nuts,4"))
        self.assertEqual((result.returncode, result.stdout), (1, ""))


class HomepageTest(StockTest):
    def test_https_origin(self):
        folder = self.repository("https://github.com/example/stocklist.git")
        result = self.stock("homepage", "--repo", folder)
        self.assertEqual(
            (result.returncode, result.stdout), (0, "https://github.com/example/stocklist\\n")
        )

    def test_ssh_origin(self):
        folder = self.repository("git@github.com:example/stocklist.git")
        result = self.stock("homepage", "--repo", folder)
        self.assertEqual(
            (result.returncode, result.stdout), (0, "https://github.com/example/stocklist\\n")
        )

    def test_no_origin(self):
        result = self.stock("homepage", "--repo", self.repository())
        self.assertEqual(
            (result.returncode, result.stdout, result.stderr),
            (1, "", "stock.py: this repository has no origin remote\\n"),
        )

    def test_origin_elsewhere(self):
        result = self.stock("homepage", "--repo", self.repository("/srv/git/stocklist"))
        self.assertEqual(
            (result.returncode, result.stdout, result.stderr),
            (1, "", "stock.py: origin is not on GitHub: /srv/git/stocklist\\n"),
        )


if __name__ == "__main__":
    unittest.main()
'''

README = """# stocklist

Answers questions about stock lists kept as CSV files. Needs Python 3 and git,
nothing else.

A stock list has the columns `item` and `quantity`, with one row per item. See
`data/` for two examples.

| Command | What it does |
|---|---|
| `python3 stock.py low FILE [--limit N]` | Lists the items at or below the limit (10 unless given) |
| `python3 stock.py total FILE...` | Adds up each item across the files |
| `python3 stock.py check FILE...` | Reports bad rows; exits with status 1 if there are any |
| `python3 stock.py find TEXT FILE` | Lists the items whose name contains the text |
| `python3 stock.py homepage [--repo DIR]` | Prints the project's GitHub page |

## Tests

    python3 -m unittest discover -s tests
"""

INTENT = """# Answer stock questions from the command line
originator: Sam Reed
kind: engineering
needs-design: no — a small command-line tool with plain text output
status: confirmed 2026-12-01

## Problem
Stock is kept in CSV files, one per location. Finding out what to reorder, or
how much there is in total, means opening each file and adding by hand.

## Proposed outcome
One command, `stock.py`, answers these questions directly from the CSV files,
and finds mistakes in them before they spread.

## Acceptance
1. `low FILE` lists every item whose quantity is at or below the limit, and no other item. The limit is 10; `--limit N` sets another one.
2. `total FILE...` adds up the quantity of each item across all the files given, whether one, two or three, and lists the items in name order. The order of the files makes no difference, and a file holding only the header adds nothing.
3. `check FILE...` prints the file, line number and problem of every row that has no item name or whose quantity is not a whole number. It exits with status 1 if there is any such row and with status 0 if there is none.
4. `find TEXT FILE` lists the items whose name contains the text, ignoring letter case. It exits with status 1 if nothing matches.
5. `homepage` prints the GitHub page of the repository's `origin` remote, for both the https and the ssh form of the address. Without an `origin`, or with one that is not on GitHub, it prints the reason and exits with status 1.

## Constraints
- Python standard library only.

## Out of scope
- Changing the CSV files.

## Open questions
- none
"""

FILES = {
    ".gitignore": "__pycache__/\n",
    "README.md": README,
    "stock.py": STOCK,
    "tests/test_stock.py": TESTS,
    "data/shop.csv": "item,quantity\nHex bolts,4\nWing nuts,35\nWashers,120\n",
    "data/warehouse.csv": "item,quantity\nHex bolts,260\nWood screws,8\nWashers,500\n",
    "docs/loom/intent/2026-12-01-stock-questions.md": INTENT,
}

AUTHOR = {"NAME": "Sam Reed", "EMAIL": "sam@example.com", "DATE": "2026-12-01T09:00:00+0000"}


def main(arguments):
    if len(arguments) != 1:
        print(__doc__)
        return 2
    folder = Path(arguments[0])
    folder.mkdir(parents=True)
    for name, text in FILES.items():
        path = folder / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    # The machine's own git settings must not change the commit.
    environment = {**os.environ, "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1"}
    for role in ("AUTHOR", "COMMITTER"):
        environment.update({f"GIT_{role}_{key}": value for key, value in AUTHOR.items()})
    for step in (
        ["init", "-q", "-b", "main"],
        ["add", "."],
        ["commit", "-q", "-m", "Answer stock questions from the command line"],
        ["log", "--oneline"],
    ):
        subprocess.run(["git", *step], cwd=folder, env=environment, check=True)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
