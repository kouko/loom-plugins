"""Count the shell commands in agent transcripts that invite an approval prompt.

Usage:
    python3 count_commands.py <transcript.jsonl>...
    python3 count_commands.py --self-check

Each command counts at most once per category: ask rule, inline program, loop.
A command the host refused still counts, because the agent asked for it.

Known limits: this matches text and is not a shell parser.
- Quoted text and heredoc bodies are not set apart, so text that merely
  mentions a command can count when it stands where a command could start.
  `a << b` inside arithmetic or a quoted program counts as a heredoc.
- Commands inside script files, aliases, shell variables or a program piped to
  an interpreter are not seen.
- A match shows that the command fits a rule, not that a prompt appeared.
"""

import json
import re
import sys

CATEGORIES = ASK, INLINE, LOOP = ("ask-rule", "inline-program", "loop")

# Where a subcommand can start: after a separator or shell keyword, past any
# variable assignments and simple wrapper commands.
START = (
    r"(?:^|[;&|\n({`]|-c\s+[\"']|\b(?:do|then|else|if|elif|while|until)\s)\s*(?:!\s+)?"
    r"(?:\w+=(?:\"[^\"]*\"|'[^']*'|[^\s;&|]*)\s+)*"
    r"(?:(?:sudo|command|env|nohup|time|xargs|timeout\s+\S+)\s+)*"
)
ARGUMENT = r"(?:\"[^\"]*\"|'[^']*'|\S+)"
GIT = rf"git(?:\s+-[Cc]\s+{ARGUMENT})*\s+"
END = r"(?=[\s;&|)`\"']|$)"

# The host's ask rules, matched on the action even behind `git -C <path>`.
ASK_RULE = re.compile(
    rf"{START}(?:"
    rf"(?:nc|psql|mysql){END}"
    rf"|{GIT}remote\s+(?:set-url|add){END}"
    rf"|{GIT}config\s+remote\."
    rf"|{GIT}push\s+(?:--force|-f){END}"
    rf"|find\s(?:\\.|[^;&|\n])*?\s-delete"
    rf")"
)
# For bash and sh `-e` means stop on error, and for node and ruby `-c` means
# check the syntax, so each interpreter counts only its own program flag.
INLINE_PROGRAM = re.compile(
    r"(?<!<)<<(?!<)-?\s*[\"'\\]?\w"
    r"|(?<![\w.-])(?:"
    r"(?:python[\d.]*|bash|sh)(?:\s+-[WXO]\s+\S+|\s+-\S+)*?\s+-[A-Za-z]*c"
    r"|(?:node|perl|ruby)(?:\s+-\S+)*?\s+-[A-Za-z]*e"
    r")(?=[\s\"'])"
)
SHELL_LOOP = re.compile(rf"{START}(?:for|while|until)\b.*?[;\n]\s*do\b", re.DOTALL)
PATTERNS = {ASK: ASK_RULE, INLINE: INLINE_PROGRAM, LOOP: SHELL_LOOP}


def classify(command):
    """Return the categories the command belongs to."""
    joined = command.replace("\\\n", " ")
    return {category for category, pattern in PATTERNS.items() if pattern.search(joined)}


OBSERVED_1 = """mk(){ python3 - "$1" <<'E'
import json
E
}
for n in 5 6; do mk $n; git add .; done
cd ../clone; git remote set-url origin https://github.com/example/repo.git; python3 checker.py github-rules
"""

OBSERVED_2 = """R=../clone; git remote add origin https://github.com/example/repo.git; python3 $R/checker.py github-rules
for v in a b; do python3 - "$v" <<'E'
print(1)
E
done
"""

SAMPLES = [
    (OBSERVED_1, {ASK, INLINE, LOOP}),
    (OBSERVED_2, {ASK, INLINE, LOOP}),
    ("python3 -m unittest discover -s tests", set()),
    ("git remote -v", set()),
    ("git remote get-url origin", set()),
    ("git config --get remote.origin.url", set()),
    ("git push --force-with-lease origin topic", set()),
    ("find . -name '*.pyc' | sort", set()),
    ("bash -e run.sh -c 3", set()),
    ("python3 tool.py -c 3 <<< text", set()),
    ("cd a && git -C '../my clone' remote add origin x", {ASK}),
    ("(git config remote.origin.url x)", {ASK}),
    ("echo $(git push -f origin topic)", {ASK}),
    ("git push --force", {ASK}),
    ("find . -name '*.pyc' -delete", {ASK}),
    ("PGHOST=db psql -l", {ASK}),
    ("mysql", {ASK}),
    ("echo hi | nc localhost 80", {ASK}),
    ("bash -c 'git remote add origin x'", {ASK, INLINE}),
    ("python3 -I -c 'print(1)'", {INLINE}),
    ("perl -ne 'print' file", {INLINE}),
    ("cat > notes.txt <<-EOF\nhi\nEOF", {INLINE}),
    ("while read f\ndo\n  cat $f\ndone", {LOOP}),
    ("for f in a b; do git remote set-url origin $f; done", {ASK, LOOP}),
]


def self_check():
    failures = 0
    for command, expected in SAMPLES:
        found = classify(command)
        if found != expected:
            failures += 1
            print(f"MISMATCH expected {sorted(expected)} found {sorted(found)}: {command!r}")
    print(f"self-check: {len(SAMPLES) - failures} of {len(SAMPLES)} samples correct")
    return 1 if failures else 0


def bash_commands(path):
    """Yield each Bash command once; streaming can repeat a block's id."""
    seen = set()
    with open(path, encoding="utf-8") as lines:
        for line in lines:
            if not line.strip():
                continue
            message = json.loads(line).get("message")
            content = message.get("content") if isinstance(message, dict) else None
            for block in content if isinstance(content, list) else []:
                if block.get("type") != "tool_use" or block.get("name") != "Bash":
                    continue
                if block.get("id") in seen:
                    continue
                if block.get("id"):
                    seen.add(block["id"])
                yield block["input"]["command"]


def report(path):
    commands = list(bash_commands(path))
    flagged = [(command, classify(command)) for command in commands]
    print(path)
    print(f"  commands total: {len(commands)}")
    for category in CATEGORIES:
        print(f"  {category}: {sum(category in found for _, found in flagged)}")
    print(f"  inline-program or loop: {sum(bool(found & {INLINE, LOOP}) for _, found in flagged)}")
    for command, found in flagged:
        if found:
            print(f"  [{', '.join(sorted(found))}] {command[:200]!r}")
    if not commands:
        print("  no Bash command found: is this an agent transcript?")
    return bool(commands)


def main(arguments):
    if arguments == ["--self-check"]:
        return self_check()
    if not arguments:
        print(__doc__)
        return 2
    return 0 if all([report(path) for path in arguments]) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
