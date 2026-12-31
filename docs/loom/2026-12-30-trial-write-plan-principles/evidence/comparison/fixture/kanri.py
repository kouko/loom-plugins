"""A small task list for one person. Usage: kanri.py add <text> | list | done <id>"""
import sys
from datetime import date
from pathlib import Path

TASKS = Path(__file__).resolve().parent / "data" / "tasks.txt"


def read_task(number):
    """One line per task: id|date finished or -|text."""
    lines = TASKS.read_text(encoding="utf-8").splitlines() if TASKS.exists() else []
    return lines[number].split("|", 2) if number < len(lines) else None


def all_tasks():
    tasks = []
    while (task := read_task(len(tasks))) is not None:
        tasks.append(task)
    return tasks


def save(tasks):
    TASKS.parent.mkdir(exist_ok=True)
    TASKS.write_text("".join("|".join(task) + "\n" for task in tasks), encoding="utf-8")


def main(argv):
    tasks = all_tasks()
    if argv[:1] == ["add"] and len(argv) == 2:
        number = str(max((int(task[0]) for task in tasks), default=0) + 1)
        save(tasks + [[number, "-", argv[1]]])
        print(f"added {number}")
    elif argv == ["list"]:
        for number, finished, text in tasks:
            print(f"{number:>4} {'[x]' if finished != '-' else '[ ]'} {text}")
    elif argv[:1] == ["done"] and len(argv) == 2:
        for task in tasks:
            if task[0] == argv[1]:
                task[1] = date.today().isoformat()
                save(tasks)
                print(f"finished {argv[1]}")
                return 0
        print(f"no task {argv[1]}", file=sys.stderr)
        return 1
    else:
        print(__doc__, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
