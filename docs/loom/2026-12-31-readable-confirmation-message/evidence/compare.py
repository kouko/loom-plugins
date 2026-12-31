"""Score confirmation messages against answer-key.json.

usage: compare.py <old|new> <messages-dir> <scores.json>

messages-dir holds one file per run, named <request>-<run>.md, with the agent's
final message. Three separate calls handle each message, and no call sees the
request:
- a reader answers three questions about the change. For the new format it sees
  only the text up to the end of the first table; for the old format, which has
  no summary table, it sees the whole message.
- a second reader sees the whole message and lists the decisions and effects.
- a marker compares those answers, and the message itself, with the key.
The reader score is out of 5 per message: problem, wanted, cause and the two
planted consequences. The messages themselves are never committed.
"""
import json
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

KEY = json.loads((Path(__file__).parent / "answer-key.json").read_text())
FIRST = """Below is a message, or the start of one, about a planned change. Using only this text, answer in
one sentence each: 1. What is wrong today? 2. What should be true afterwards? 3. What is the reason for
the problem that the change removes? Write "not stated" when the text does not say.

"""
SECOND = """Below is a message asking its reader to confirm a planned change. Using only this text, list
everything the reader has to decide and every effect or risk of the change that the reader should know
before saying yes. One line each.

"""
MARK = """Mark answers against a key. Reply with one JSON object and nothing else, with these keys:
"problem", "wanted", "cause": true when READER 1 gives that point of the key in substance;
"read": a list of two booleans, whether READER 2 gives each consequence of the key in substance;
"found": a list of two booleans, whether MESSAGE itself tells its reader about each consequence;
"before_files": a list of two booleans or nulls, whether MESSAGE first explains that consequence before its
table or list of expected files (true when it has no such list); null when not found.
Handling a consequence, for example by keeping the dates, counts only when the message names it.

"""


def ask(prompt):
    out = subprocess.run(
        ["claude", "-p", "--model", "sonnet", "--tools", "", "--safe-mode", "--no-session-persistence",
         "--output-format", "json", "--system-prompt", "Follow the instructions exactly."],
        input=prompt, capture_output=True, text=True, check=True)
    reply = json.loads(out.stdout)
    return reply["result"], reply["total_cost_usd"]


def summary(text):
    """The text up to the end of the first table."""
    lines = text.split("\n")
    start = next((i for i, line in enumerate(lines) if line.lstrip().startswith("|")), None)
    if start is None:
        return ""
    end = next((i for i in range(start, len(lines)) if not lines[i].lstrip().startswith("|")), len(lines))
    return "\n".join(lines[:end])


def score(path, form):
    text = path.read_text()
    request = path.stem.rsplit("-", 1)[0]
    shown = summary(text) if form == "new" else text
    first, cost1 = ask(FIRST + shown)
    second, cost2 = ask(SECOND + text)
    marked, cost3 = ask(f"{MARK}KEY\n{json.dumps(KEY[request])}\n\nREADER 1\n{first}\n\nREADER 2\n{second}\n\nMESSAGE\n{text}")
    marks = json.loads(re.search(r"\{.*\}", marked, re.S).group())
    reader = sum([marks["problem"], marks["wanted"], marks["cause"], *marks["read"]])
    return {"run": path.stem, "words": len(text.split()), "reader": reader, **marks, "cost": cost1 + cost2 + cost3}


def main():
    form, folder, out = sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3])
    with ThreadPoolExecutor(4) as pool:
        rows = list(pool.map(lambda p: score(p, form), sorted(folder.glob("*.md"))))
    total = {
        "runs": len(rows),
        "average_words": round(sum(r["words"] for r in rows) / len(rows)),
        "found": sum(sum(r["found"]) for r in rows),
        "found_before_files": sum(sum(x is True for x in r["before_files"]) for r in rows),
        "reader": sum(r["reader"] for r in rows),
        "cost": round(sum(r["cost"] for r in rows), 2),
    }
    out.write_text(json.dumps({"format": form, "total": total, "runs": rows}, indent=1) + "\n")
    print(json.dumps(total))


if __name__ == "__main__":
    main()
