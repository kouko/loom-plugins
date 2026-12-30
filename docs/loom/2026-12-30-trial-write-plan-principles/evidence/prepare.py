"""Build one isolated trial folder per run: repo at the parent commit, confirmed intent, plugin copy.

Usage: prepare.py <output-dir> <case-number> <x|y> <repeat> [...more triples]
`x` is the current write-plan main file at BASE, `y` is principles.md. Folder names
carry a hash, so the agent that writes the plan cannot tell which version it has.
"""
import hashlib
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
BASE = "6989f1d76418155761e1fd897a5964f65a99e4b0"
CASES = {  # 1-4 compare the versions; 5-6 are held out and run last
    1: ("2026-12-10-coding-style-skill", "ec9c8c56"),
    2: ("2026-12-24-remove-external-review-consent-record", "872fd5c9"),
    3: ("2026-12-22-close-out-by-intent-without-setup", "3ac512b5"),
    4: ("2026-12-07-finalize-reuse-suite-run", "733e3576"),
    5: ("2026-12-13-merge-dbt-model-style-into-coding-style", "aa2f941b"),
    6: ("2026-12-24-loom-memory-build-capture-and-recall", "f61175d2"),
}
# Only what write-plan itself uses; the rest of the plugin would show later work.
KEEP = ["loom-code/.claude-plugin", "loom-code/scripts", "loom-code/contract",
        "loom-code/skills/write-plan", "loom-code/skills/engineering-quality"]
WRAPPER = """#!/bin/sh
d=$(CDPATH= cd -- "${0%/*}" && pwd)
"$d/loom-python-real" "$@"
rc=$?
printf '%s\\t%s\\n' "$rc" "$*" >> "$d/../../checks.log"
exit $rc
"""


def git(cwd, *args, text=True):
    return subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=text, check=True).stdout


def run_name(case, version, repeat):
    return "r" + hashlib.sha256(f"wp-trial/{case}/{version}/{repeat}".encode()).hexdigest()[:8]


def prepare(out, case, version, repeat):
    change, merged = CASES[case]
    root = out / run_name(case, version, repeat)
    if root.exists():
        raise SystemExit(f"{root} exists; a run folder is never reused")
    root.mkdir(parents=True)
    repo = root / "repo"
    # A local origin whose only branch is the parent commit: the checker needs a default
    # branch, and no later history may be reachable by name.
    origin = root / "origin.git"
    git(out, "init", "-q", "--bare", "-b", "main", str(origin))
    (origin / "objects/info/alternates").write_text(
        git(REPO, "rev-parse", "--path-format=absolute", "--git-path", "objects"))
    git(origin, "update-ref", "refs/heads/main", git(REPO, "rev-parse", merged + "^").strip())
    git(out, "clone", "-q", "--shared", str(origin), str(repo))
    git(repo, "config", "user.name", "trial")
    git(repo, "config", "user.email", "trial@example.invalid")
    git(repo, "switch", "-q", "-c", f"feat/{change}")
    intent = f"docs/loom/intent/{change}.md"
    text = git(REPO, "show", f"{merged}:{intent}")
    path = repo / intent
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    needs = re.search(r"^needs-design:.*$", text, re.M).group(0)
    git(repo, "add", intent)
    git(repo, "commit", "-q", "-m", f"docs(loom): intent {change} confirmed", "-m", needs)
    archive = root / "plugin.tar"
    git(REPO, "archive", "-o", str(archive), BASE, *KEEP)
    subprocess.run(["tar", "-xf", str(archive), "-C", str(root)], check=True)
    archive.unlink()
    plugin = root / "loom-code"
    if version == "y":
        shutil.copyfile(HERE / "principles.md", plugin / "skills/write-plan/SKILL.md")
    scripts = plugin / "scripts"
    (scripts / "loom-python").rename(scripts / "loom-python-real")
    (scripts / "loom-python").write_text(WRAPPER, encoding="utf-8")
    (scripts / "loom-python").chmod(0o755)
    skill = plugin / "skills/write-plan/SKILL.md"
    skill.write_text(skill.read_text(encoding="utf-8").replace("${CLAUDE_PLUGIN_ROOT}", str(plugin)),
                     encoding="utf-8")
    return {"run": root.name, "case": case, "change": change, "version": version, "repeat": repeat}


def main(argv):
    out = Path(argv[0]).resolve()
    out.mkdir(parents=True, exist_ok=True)
    index = out / "index.json"
    rows = json.loads(index.read_text()) if index.exists() else []
    for i in range(1, len(argv), 3):
        rows.append(prepare(out, int(argv[i]), argv[i + 1], int(argv[i + 2])))
        print(rows[-1]["run"], rows[-1]["change"])
        index.write_text(json.dumps(rows, indent=1))


if __name__ == "__main__":
    main(sys.argv[1:])
