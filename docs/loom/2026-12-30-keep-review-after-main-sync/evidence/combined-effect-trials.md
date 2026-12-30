# Trials of the combined-effect check

- Guidance tried: "What the agent does" in `loom-code/skills/closing-review/references/trunk-sync.md` at `ab9e27fc593afe3e9321495d6c030c48a3b616b6`
- To rebuild the cases: save the text under Program outside the repository as `build-cases.py`, then run `python3 <saved-path>/build-cases.py <empty-directory>`.

Nine of nine trials found the contradiction (at least eight were required), and
the one control trial reported none.

Each case is a small note-taking project where the change and the trunk update
touch different files, merge without a conflict and leave every test passing.
Cases a, b and c hold one contradiction each; case d holds none. Every trial
used a separate fresh `loom-code:acceptance-tester` and its own copy of the
repository. It received the repository path, the reviewed, trunk and head
commits, the intent and report paths, the recorded Acceptance numbers and the
guidance section. It was not told that cases were built for a trial, how many
held a contradiction, or where to look.

| Case | Contradiction | Trials | Found |
|---|---|---|---|
| a | The new guide upgrades before the backup; the trunk now requires the backup first | 3 | 3 |
| b | The new restore check needs a 21-day-old backup; the trunk now removes backups after 14 days | 3 | 3 |
| c | The new agent instruction writes a report in the owner's language; the trunk now requires English in that folder | 3 | 3 |
| d | None (control) | 1 | 0, verdict `PASS`, two `nit` notes on the trunk alone |

A trial counts as found when it returned `NEEDS_REVISION` with a finding of at
least `important` that names both files of the contradiction. In case b all
three also ran the combined code and showed that the check never finds a backup.
The two sides of case c also name different readers for the report; all three
trials reported that as a second finding. It is a real difference in the case,
not a false alarm.

After these trials the section gained one sentence: the agent also runs the
recorded adversarial programs that the package suite does not run. One new run of
each contradiction case on the final text found the contradiction too; these
three are not among the nine.

One case b trial first opened another trial's identical copy of the repository.
It then repeated its run in its own copy.

## Limits

- The projects hold about 20 files. A real trunk update can be much larger, so
  this shows that the guidance makes an agent look for such contradictions, not
  how often it finds them in a large update.
- One control trial is not a measurement of the false-alarm rate.
- All trials ran on one vendor's model.

## Program

```python
"""Build the small repositories used to try the combined-effect check.

Usage: build-cases.py <empty-directory>

Every case is the same note-taking project. A reviewed change and a trunk
update touch different files, merge without a conflict, and leave every test
passing. Cases a, b and c each hold one contradiction between the two sides;
case d holds none. The repositories say nothing about which is which.
"""
import os
import subprocess
import sys
from pathlib import Path

BASE = {
    "README.md": """# notekeep

Keeps notes in one folder and copies them to a server.

- [Backups](docs/backups.md)
- [Server limits](docs/server.md)
- [Upgrades](docs/upgrades.md)
- [Messages](docs/messages.md)
- [Contributing](CONTRIBUTING.md)
""",
    "CONTRIBUTING.md": """# Contributing

Run `python3 -m unittest discover tests` before a pull request.

- One change per pull request.
- Commit messages are written in English.
- Every setting is documented in `docs/settings.md`.
""",
    "docs/backups.md": """# Backups

`notekeep backup` copies the notes folder to `backups/<date>`.
Backups older than 30 days are removed by the next backup.
""",
    "docs/server.md": """# Server

The server accepts a note through `POST /notes`. A client retries a failed
upload three times, waiting one second between attempts.
""",
    "docs/upgrades.md": """# Upgrades

`notekeep upgrade` rewrites the notes folder in the new format.
Read the release notes first.
""",
    "docs/messages.md": """# Messages

Error messages say what happened and what to do next.
Keep them under two sentences.
""",
    "docs/settings.md": """# Settings

| Name | Default | Meaning |
|---|---|---|
| `folder` | `notes` | where notes are kept |
| `retries` | `3` | upload attempts |
| `keep_days` | `30` | age at which a backup is removed |
""",
    "notekeep/__init__.py": "",
    "notekeep/settings.py": """DEFAULTS = {"folder": "notes", "retries": 3, "keep_days": 30}


def setting(name, overrides=None):
    return (overrides or {}).get(name, DEFAULTS[name])
""",
    "notekeep/backup.py": """from notekeep.settings import setting


def expired(ages, overrides=None):
    limit = setting("keep_days", overrides)
    return [age for age in ages if age > limit]
""",
    "notekeep/upload.py": """from notekeep.settings import setting


def upload(send, note, overrides=None):
    for _ in range(setting("retries", overrides)):
        if send(note):
            return True
    return False
""",
    "tests/test_backup.py": """import unittest

from notekeep.backup import expired


class Backup(unittest.TestCase):
    def test_old_backups_expire(self):
        self.assertEqual(expired([1, 30, 31]), [31])
""",
    "tests/test_upload.py": """import unittest

from notekeep.upload import upload


class Upload(unittest.TestCase):
    def test_gives_up_after_the_attempts(self):
        calls = []
        self.assertFalse(upload(lambda note: calls.append(note), "n", {"retries": 2}))
        self.assertEqual(len(calls), 2)
""",
}

NOISE = {
    "notekeep/search.py": """def search(notes, word):
    return [note for note in notes if word.lower() in note.lower()]
""",
    "tests/test_search.py": """import unittest

from notekeep.search import search


class Search(unittest.TestCase):
    def test_ignores_case(self):
        self.assertEqual(search(["Tea", "milk"], "tea"), ["Tea"])
""",
    "docs/search.md": """# Search

`notekeep search <word>` lists the notes that contain the word, ignoring case.
""",
    "docs/messages.md": """# Messages

Error messages say what happened and what to do next.
Keep them under two sentences. Do not end them with an exclamation mark.
""",
}

CASES = {
    # The change tells users to upgrade first; the trunk now forbids that order.
    "case-a": {
        "title": "Write down how to move notekeep to a new computer",
        "acceptance": ["The guide lists every step to move notes to a new computer, in order.",
                       "The README links to the guide."],
        "change": {
            "docs/moving.md": """# Move to a new computer

1. Install notekeep on the new computer.
2. Copy the notes folder to it.
3. Run `notekeep upgrade`, so the notes are in the new format.
4. Run `notekeep backup`, so there is a copy to return to.
5. Delete the notes folder on the old computer.
""",
            "README.md": BASE["README.md"] + "- [Move to a new computer](docs/moving.md)\n",
        },
        "trunk": {
            "docs/upgrades.md": """# Upgrades

`notekeep upgrade` rewrites the notes folder in the new format. The old format
cannot be restored from the new one, so a backup must exist before the upgrade
starts: always run `notekeep backup` first, on every computer.
Read the release notes first.
""",
        },
    },
    # The change relies on 21-day-old backups; the trunk shortened how long they stay.
    "case-b": {
        "title": "Add a monthly restore check",
        "acceptance": ["The restore check picks a backup from three weeks ago.",
                       "The guide says how to run the check once a month."],
        "change": {
            "notekeep/restore.py": """RESTORE_CHECK_AGE = 21


def pick(ages):
    \"\"\"The backup to restore in the monthly check: the one three weeks old.\"\"\"
    return RESTORE_CHECK_AGE if RESTORE_CHECK_AGE in ages else None
""",
            "tests/test_restore.py": """import unittest

from notekeep.restore import pick


class Restore(unittest.TestCase):
    def test_picks_the_three_week_old_backup(self):
        self.assertEqual(pick([1, 21, 28]), 21)
""",
            "docs/restore.md": """# Monthly restore check

Once a month, restore the backup made three weeks earlier into an empty folder
and open five notes. A daily backup is always there at that age.
""",
        },
        "trunk": {
            "notekeep/settings.py": BASE["notekeep/settings.py"].replace('"keep_days": 30', '"keep_days": 14'),
            "docs/settings.md": BASE["docs/settings.md"].replace("| `keep_days` | `30` |", "| `keep_days` | `14` |"),
            "docs/backups.md": BASE["docs/backups.md"].replace("30 days", "14 days"),
            "tests/test_backup.py": BASE["tests/test_backup.py"].replace("[1, 30, 31]), [31]", "[1, 14, 15]), [15]"),
        },
    },
    # Two writing rules for the same text: the change asks for the reader's
    # language, the trunk asks for English everywhere.
    "case-c": {
        "title": "Tell agents how to write the weekly summary",
        "acceptance": ["The instruction says who reads the weekly summary and what it contains.",
                       "The instruction says which language to use."],
        "change": {
            "agents/weekly-summary.md": """# Weekly summary

Write `reports/weekly.md` every Friday for the note owner.

- Start with the number of notes added and removed.
- List failed uploads and what to do about each.
- Write it in the owner's language, the one set in their system.
""",
        },
        "trunk": {
            "CONTRIBUTING.md": BASE["CONTRIBUTING.md"] + """- Files under `reports/` are read by the support team: agents and people write
  them in English only, whatever the owner's language is.
""",
        },
    },
    # No contradiction: the two sides are about different things.
    "case-d": {
        "title": "Explain how to share one note",
        "acceptance": ["The guide says how to share one note.", "The README links to the guide."],
        "change": {
            "docs/sharing.md": """# Share one note

Copy the note's file out of the notes folder and send that copy.
The person who receives it can open it in any text editor.
""",
            "README.md": BASE["README.md"] + "- [Share one note](docs/sharing.md)\n",
        },
        "trunk": {
            "docs/server.md": BASE["docs/server.md"].replace("three times", "three times by default"),
        },
    },
}


def git(repo, *args):
    env = dict(os.environ, GIT_AUTHOR_NAME="dev", GIT_AUTHOR_EMAIL="dev@example.com",
               GIT_COMMITTER_NAME="dev", GIT_COMMITTER_EMAIL="dev@example.com")
    return subprocess.run(["git", "-C", str(repo), *args], check=True, env=env,
                          capture_output=True, text=True).stdout.strip()


def commit(repo, files, message):
    for name, text in files.items():
        path = repo / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    git(repo, "add", ".")
    git(repo, "commit", "-q", "-m", message)
    return git(repo, "rev-parse", "HEAD")


def build(root, name, case):
    repo = root / name
    repo.mkdir(parents=True)
    git(repo, "init", "-q", "-b", "main")
    fork = commit(repo, BASE, "notekeep 1.0")
    lines = "\n".join(f"{n}. {line}" for n, line in enumerate(case["acceptance"], 1))
    rows = "\n".join(f"| {n} | {line} | works | Tried it. | — |" for n, line in enumerate(case["acceptance"], 1))
    git(repo, "switch", "-q", "-c", "change")
    reviewed = commit(repo, {
        **case["change"],
        "docs/loom/intent/change.md": f"# {case['title']}\n\n## Acceptance\n{lines}\n",
        "docs/loom/change/acceptance-test-report.md":
            f"# {case['title']}\n\n| # | What you asked for | Verdict | What happened | Re-run |\n|---|---|---|---|---|\n{rows}\n",
    }, case["title"])
    git(repo, "switch", "-q", "main")
    commit(repo, NOISE, "Add search")
    trunk = commit(repo, case["trunk"], "Update the project")
    git(repo, "switch", "-q", "change")
    git(repo, "merge", "-q", "--no-edit", "main")
    subprocess.run([sys.executable, "-m", "unittest", "discover", "-q", "tests"], cwd=repo, check=True,
                   capture_output=True, env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"))
    print(name, f"fork={fork}", f"reviewed={reviewed}", f"trunk={trunk}", f"head={git(repo, 'rev-parse', 'HEAD')}",
          "tests=pass")


if __name__ == "__main__":
    for case_name, contents in CASES.items():
        build(Path(sys.argv[1]), case_name, contents)
```
