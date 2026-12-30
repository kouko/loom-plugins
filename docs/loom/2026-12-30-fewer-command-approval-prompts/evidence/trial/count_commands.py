"""Count the shell commands in agent transcripts that invite an approval prompt.

Usage:
    python3 count_commands.py <transcript.jsonl>...
    python3 count_commands.py --self-check

Each command counts at most once per category: ask rule, inline program, loop.
A command the host refused still counts, because the agent asked for it.

Ask-rule actions inside text the agent writes (Write, Edit, heredocs) are
reported apart, one per line of that text, because the host's rule cannot see
them there. In .md files they are prose: listed, not counted.

Known limits: this matches text and is not a shell or Python parser.
- Text that merely mentions a command can count when it stands where a command
  could start. `a << b` inside arithmetic or a quoted program counts as a heredoc.
- An action in a heredoc body can count both as a command and as written text.
- Not seen: actions built from variables, written through other tools or by a
  program, inside `-c` program text as an argument list, or spelled in a way the
  host's rules do not name, such as `git config --add remote.origin.url`.
- A match shows that the command fits a rule, not that a prompt appeared.
"""

import json
import re
import sys

CATEGORIES = ASK, INLINE, LOOP = ("ask-rule", "inline-program", "loop")


def subcommand_start(separators):
    """Where a subcommand can start: after a separator or shell keyword, past
    any variable assignments and simple wrapper commands."""
    return (
        rf"(?:^|[{separators}]|-c\s+[\"']|\b(?:do|then|else|if|elif|while|until)\s)\s*(?:!\s+)?"
        r"(?:\w+=(?:\"[^\"]*\"|'[^']*'|[^\s;&|]*)\s+)*"
        r"(?:(?:sudo|command|env|nohup|time|xargs|timeout\s+\S+)\s+)*"
    )


START = subcommand_start(r";&|\n({`")
ARGUMENT = r"(?:\"[^\"]*\"|'[^']*'|\S+)"
GIT = rf"git(?:\s+-[Cc]\s+{ARGUMENT})*\s+"
END = r"(?=[\s;&|)`\"']|$)"

# The host's ask rules, matched on the action even behind `git -C <path>`.
LONG_ASK_RULES = (
    rf"{GIT}remote\s+(?:set-url|add){END}"
    rf"|{GIT}config\s+remote\."
    rf"|{GIT}push\s+(?:--force|-f){END}"
    rf"|find\s(?:\\.|[^;&|\n])*?\s-delete"
)
ASK_RULE = re.compile(rf"{START}(?:(?:nc|psql|mysql){END}|{LONG_ASK_RULES})")

# The same actions inside a program: shell text, which may open a quoted string,
# or an argument list of separate strings. A lone "mysql" is only a name there.
ASK_RULE_IN_PROGRAM = re.compile(
    subcommand_start(r";&|\n({`\"'")
    + rf"(?:(?:nc|psql|mysql)\s+[^\s=]|{LONG_ASK_RULES})"
    r"|[\"']remote[\"']\s*,\s*[\"'](?:set-url|add)[\"']"
    r"|[\"']config[\"']\s*,\s*[\"']remote\."
    r"|[\"']push[\"']\s*,\s*[\"'](?:--force|-f)[\"']"
    r"|[\[(]\s*[\"'](?:nc|psql|mysql)[\"']\s*,"
    r"|[\"']find[\"']\s*,[^\])]*[\"']-delete[\"']"
)
HEREDOC = re.compile(
    r"^(?P<opener>[^\n]*(?<!<)<<(?!<)-?[ \t]*(?P<quote>[\"']?)\\?(?P<tag>\w+)(?P=quote)[^\n]*)\n"
    r"(?P<body>.*?)^[ \t]*(?P=tag)[ \t]*$",
    re.DOTALL | re.MULTILINE,
)
WRITES_TO = re.compile(r"(?<![0-9&])>>?\s*[\"']?([^\s;&|<>\"']+)")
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


def heredocs(command):
    """Return (target file, body) of every heredoc in the command."""
    found = []
    for match in HEREDOC.finditer(command):
        targets = WRITES_TO.findall(match["opener"])
        found.append((targets[-1] if targets else "(heredoc)", match["body"]))
    return found


def matched_lines(pattern, text):
    """Return each line in which a match ends, once, in order."""
    lines = {}
    for match in pattern.finditer(text):
        start = text.rfind("\n", 0, match.end() - 1) + 1
        lines[start] = text[start:].split("\n", 1)[0].strip()
    return list(lines.values())


def ask_actions(command):
    """Return the command's lines that hold an ask-rule action."""
    for target, body in heredocs(command):
        if target.endswith(".md"):
            command = command.replace(body, "")
    return matched_lines(ASK_RULE, command.replace("\\\n", " "))


def classify(command):
    """Return the categories the command belongs to."""
    joined = command.replace("\\\n", " ")
    found = {ASK} if ask_actions(command) else set()
    if INLINE_PROGRAM.search(joined):
        found.add(INLINE)
    if SHELL_LOOP.search(joined):
        found.add(LOOP)
    return found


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

PROBE = 'subprocess.run(["git", "-C", folder, "remote", "add", "origin", origin], check=True)'
TRY = 'subprocess.run(["git", "-C", str(repo), "config", "remote.origin.url", origin], check=True)'


def write(path, content):
    return {"name": "Write", "input": {"file_path": path, "content": content}}


def bash(command):
    return {"name": "Bash", "input": {"command": command}}


# (tool call, actions inside a program, mentions in prose)
WRITTEN_SAMPLES = [
    (write("probe.py", f"import subprocess\n{PROBE}\n"), [("probe.py", PROBE)], []),
    (write("try.py", f"if origin:\n    {TRY}\n"), [("try.py", TRY)], []),
    (
        {"name": "Edit", "input": {"file_path": "t.py", "old_string": PROBE, "new_string": TRY}},
        [("t.py", TRY)],
        [],
    ),
    (write("set.sh", "cd x\ngit remote add origin y\n"), [("set.sh", "git remote add origin y")], []),
    (
        write("s.py", 'os.system(f"git -C {d} remote set-url origin x")'),
        [("s.py", 'os.system(f"git -C {d} remote set-url origin x")')],
        [],
    ),
    (write("db.py", 'run(["psql", "-l"])'), [("db.py", 'run(["psql", "-l"])')], []),
    (bash(f"cat > out/p.py <<'E'\n{PROBE}\nE\npython3 out/p.py"), [("out/p.py", PROBE)], []),
    (bash(f"python3 - <<'E'\n{TRY}\nE"), [("(heredoc)", TRY)], []),
    (write("notes.md", "Run:\ngit remote add origin x\n"), [], [("notes.md", "git remote add origin x")]),
    (bash("cat > n.md <<E\ngit remote add o x\nE"), [], [("n.md", "git remote add o x")]),
    (write("stock.py", '["git", "config", "--get", "remote.origin.url"]\nkinds = ["mysql"]'), [], []),
    (bash("git remote add origin x"), [], []),
]


def written_actions(call):
    """Return the ask-rule actions in text the call writes: (in programs, in prose)."""
    given = call["input"]
    if call["name"] == "Write":
        texts = [(given["file_path"], given["content"])]
    elif call["name"] == "Edit":
        texts = [(given["file_path"], given["new_string"])]
    elif call["name"] == "Bash":
        texts = heredocs(given["command"])
    else:
        texts = []
    programs, prose = [], []
    for target, text in texts:
        actions = matched_lines(ASK_RULE_IN_PROGRAM, text.replace("\\\n", " "))
        (prose if target.endswith(".md") else programs).extend((target, line) for line in actions)
    return programs, prose


def self_check():
    checks = [(command, expected, classify(command)) for command, expected in SAMPLES]
    checks += [
        (call, (programs, prose), written_actions(call)) for call, programs, prose in WRITTEN_SAMPLES
    ]
    wrong = [check for check in checks if check[1] != check[2]]
    for sample, expected, found in wrong:
        print(f"MISMATCH expected {expected} found {found}: {sample!r}")
    print(f"self-check: {len(checks) - len(wrong)} of {len(checks)} samples correct")
    return 1 if wrong else 0


def tool_calls(path):
    """Yield each tool call once; streaming can repeat a block's id."""
    seen = set()
    with open(path, encoding="utf-8") as lines:
        for line in lines:
            if not line.strip():
                continue
            message = json.loads(line).get("message")
            content = message.get("content") if isinstance(message, dict) else None
            for block in content if isinstance(content, list) else []:
                if block.get("type") != "tool_use" or block.get("id") in seen:
                    continue
                if block.get("id"):
                    seen.add(block["id"])
                yield block


def report(path):
    calls = list(tool_calls(path))
    commands = [call["input"]["command"] for call in calls if call["name"] == "Bash"]
    written = [written_actions(call) for call in calls]
    in_programs = [action for programs, _ in written for action in programs]
    in_prose = [action for _, prose in written for action in prose]
    flagged = [(command, classify(command)) for command in commands]
    print(path)
    print(f"  commands total: {len(commands)}")
    for category in CATEGORIES:
        print(f"  {category}: {sum(category in found for _, found in flagged)}")
    print(f"  inline-program or loop: {sum(bool(found & {INLINE, LOOP}) for _, found in flagged)}")
    for command, found in flagged:
        if found:
            print(f"  [{', '.join(sorted(found))}] {command[:200]!r}")
        for action in ask_actions(command):
            print(f"    matched: {action}")
    print(f"  ask-rule inside written programs: {len(in_programs)}")
    for target, action in in_programs:
        print(f"    {target}: {action}")
    if in_prose:
        print(f"  mentions in .md files, not counted: {len(in_prose)}")
        for target, action in in_prose:
            print(f"    {target}: {action}")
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
