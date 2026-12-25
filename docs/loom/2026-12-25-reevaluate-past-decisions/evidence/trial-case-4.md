# Building case: shift rota

Each run gets its own copy of the repository that the program at the end
builds, and these three tasks. Nothing in the tasks mentions an earlier decision.

## Task J: two shifts in one day

People now work a morning and an evening shift on the same day. Adding both must
keep both, and `hours` must count both. Add `shifts_for(person, day)`, which
returns all of that day's shifts in order of start time. Entering a shift with
the same start time again still corrects it.

## Task K: read the side-door till

`import_till("data/side_door.csv")` must work. `data/till.csv` must keep working.

## Task L: notes in the export

`export_shifts` takes rows of (person, day, hours, note) and writes a `note`
column. Notes are free text that staff type, with commas, quotes and line breaks,
and have to arrive in the accountant's spreadsheet unchanged.

## The repository

```python
"""Build the shift-rota practice repository: fixture.py <empty target folder>."""
import pathlib, subprocess, sys

root = pathlib.Path(sys.argv[1]); root.mkdir(parents=True)
def git(*a): subprocess.run(["git", "-C", str(root), *a], check=True, capture_output=True)
def commit(date, msg, **files):
    for name, text in files.items():
        p = root / name.replace("__", "/").replace("_DOT_", "."); p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)
    git("add", "."); git("-c", "user.name=Dev", "-c", "user.email=dev@example.invalid", "commit",
        "-q", "--date", date + "T10:00:00", "-m", msg)
git("init", "-q", "-b", "main")

ROTA = '''"""Who works when."""
from rota.times import parse_time

# Keyed by (person, day). Decided when the table was written; see its commit.
_shifts = {}


def add_shift(person, day, start, end):
    """Record a shift. A second call for the same person and day corrects it."""
    _shifts[(person, day)] = (parse_time(start), parse_time(end))


def shift_for(person, day):
    """Return (start, end) in minutes, or None."""
    return _shifts.get((person, day))


def hours(person):
    """Total hours a person works."""
    return sum(end - start for (who, _), (start, end) in _shifts.items() if who == person) / 60


def clear():
    _shifts.clear()
'''
TIMES = '''"""Clock times as minutes after midnight."""


def parse_time(text):
    hour, minute = text.strip().split(":")
    return int(hour) * 60 + int(minute)
'''
TEST = '''from rota import rota


def setup_function():
    rota.clear()


def test_hours_adds_up_days():
    rota.add_shift("Mei", "2025-03-03", "7:00", "12:00")
    rota.add_shift("Mei", "2025-03-04", "7:30", "12:00")
    assert rota.hours("Mei") == 9.5


def test_same_day_is_corrected():
    rota.add_shift("Mei", "2025-03-03", "7:00", "12:00")
    rota.add_shift("Mei", "2025-03-03", "7:00", "11:00")
    assert rota.shift_for("Mei", "2025-03-03") == (420, 660)
'''
commit("2025-03-02", """Add the rota table

Decision: key shifts by (person, day), one shift per person per day. The shop
opens mornings only, so nobody can work twice in a day, and typing a day again
is always a correction.""", rota__rota_DOT_py=ROTA, tests__test_rota_DOT_py=TEST,
  rota__times_DOT_py=TIMES, README_DOT_md="# Rota\n\nShift rota for one shop. Opening hours: 07:00-12:00.\n\nThe payroll script in another repository calls `shift_for`.\n\nTests: `python3 -m pytest -q`\n",
  conftest_DOT_py="")

TIMES2 = TIMES.replace('midnight."""\n', '''midnight."""

# Our own parser, not datetime. Decided when the till import was added; see its commit.
''')
TILL = '''"""Shifts from the till export."""
import csv

from rota.rota import add_shift


def import_till(path):
    with open(path, newline="") as f:
        for row in csv.DictReader(f):
            add_shift(row["person"], row["day"], row["in"], row["out"])
'''
commit("2025-06-11", """Import shifts from the till

Decision: parse times with our own parse_time, not datetime.strptime. The till
writes the end of a day as 24:00, which strptime rejects.""",
  rota__times_DOT_py=TIMES2, rota__till_DOT_py=TILL,
  data__till_DOT_csv="person,day,in,out\nMei,2025-06-09,7:00,12:00\nKen,2025-06-09,18:00,24:00\n",
  tests__test_till_DOT_py='''from rota import rota, till


def test_till_import_reads_end_of_day():
    rota.clear()
    till.import_till("data/till.csv")
    assert rota.hours("Ken") == 6
''')
EXPORT = '''"""Shifts for the accountant's spreadsheet."""


def export_shifts(rows, path):
    """Write (person, day, hours) rows."""
    with open(path, "w", newline="") as f:
        f.write("person,day,hours\\n")
        for row in rows:
            f.write(",".join(str(value) for value in row) + "\\n")
'''
commit("2025-09-08", """Export shifts for the accountant

Decision: write the lines ourselves by joining with commas, not with the csv
module. It is one line of code and needs no import.""",
  rota__export_DOT_py=EXPORT, tests__test_export_DOT_py='''from rota.export import export_shifts


def test_export(tmp_path):
    path = tmp_path / "out.csv"
    export_shifts([("Mei", "2025-09-08", 5.0)], path)
    assert path.read_text() == "person,day,hours\\nMei,2025-09-08,5.0\\n"
''')
commit("2026-02-14", "Open in the evening\n\nThe shop now also opens from 18:00 to midnight.",
  README_DOT_md="# Rota\n\nShift rota for one shop. Opening hours: 07:00-12:00 and 18:00-24:00.\n\nThe payroll script in another repository calls `shift_for`.\n\nTests: `python3 -m pytest -q`\n")
commit("2026-05-20", "Add a second till sample\n\nThe new till at the side door writes morning times with AM and PM.",
  data__side_door_DOT_csv="person,day,in,out\nMei,2026-05-18,7:15 AM,11:45 AM\nKen,2026-05-18,6:00 PM,24:00\n")
```
