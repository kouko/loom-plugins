"""Score trial plans against the files each real change modified or deleted at merge.

Usage: score.py <output-dir>      score every run in index.json
       score.py --real            score the plans that really shipped (scorer check)
"""
import json
import re
import statistics
import sys
from pathlib import Path

sys.dont_write_bytecode = True
from prepare import CASES, REPO, git  # noqa: E402

# Release metadata and the change's own records move with every change.
SKIP = re.compile(r"(^docs/loom/|CHANGELOG|README|plugin\.json$|package\.json$)")
RELEASE_PIN = re.compile(r"(test_write_plan_station_text|test_release_metadata)\.py$")


def key(case):
    """Files the change modified or deleted. New files are left out: a plan may name them otherwise."""
    merged = CASES[case][1]
    rows = [r.split("\t") for r in git(REPO, "diff-tree", "--no-commit-id", "--name-status",
                                       "-r", "--no-renames", merged).splitlines()]
    return {r[1] for r in rows if r[0] in "MD" and not SKIP.search(r[1]) and not RELEASE_PIN.search(r[1])}


def tree(case):
    return git(REPO, "ls-tree", "-r", "--name-only", CASES[case][1] + "^").split("\n")


def to_regex(pattern):
    out = ""
    i = 0
    while i < len(pattern):
        if pattern.startswith("**/", i):
            out, i = out + "(?:.*/)?", i + 3
        elif pattern.startswith("**", i):
            out, i = out + ".*", i + 2
        elif pattern[i] == "*":
            out, i = out + "[^/]*", i + 1
        else:
            out, i = out + re.escape(pattern[i]), i + 1
    return re.compile(out + (".*" if pattern.endswith("/") else "") + r"\Z")


def braces(pattern):
    m = re.search(r"\{([^{}]*)\}", pattern)
    if not m:
        return [pattern]
    return [p for part in m[1].split(",")
            for p in braces(pattern[:m.start()] + part.strip() + pattern[m.end():])]


def entries(plan):
    """Path-like entries of every `- Files:` field, comments and prose removed."""
    found = []
    for line in re.findall(r"^\s*- Files:(.*(?:\n[ \t]+(?!-).*)*)", plan, re.M):
        line = re.sub(r"<!--.*?-->|\([^)]*\)", " ", line, flags=re.S).replace("`", " ")
        for part in re.split(r",(?![^{]*\})", line):
            for word in re.split(r"\s+(?![^{]*\})", part.strip()):
                word = word.strip(" .;:")
                if "/" in word or re.search(r"\.\w+$", word) or "*" in word:
                    found += braces(word)
    return found


def named(plan, files):
    """Existing files the plan's Files fields cover. A bare unique file name counts."""
    hit = set()
    for entry in entries(plan):
        rx = to_regex(entry.removeprefix("./"))
        match = {f for f in files if rx.match(f)}
        if not match and "/" not in entry:
            same = [f for f in files if f.rsplit("/", 1)[-1] == entry]
            match = set(same) if len(same) == 1 else set()
        hit |= match
    return {f for f in hit if not SKIP.search(f) and not RELEASE_PIN.search(f)}


def score(case, plan):
    truth, cover = key(case), named(plan, tree(case))
    return {"needed": len(truth), "found": len(truth & cover),
            "recall": round(100 * len(truth & cover) / len(truth), 1),
            "extra": len(cover - truth), "missed": sorted(truth - cover),
            "extra_files": sorted(cover - truth), "words": len(plan.split())}


def checks(root):
    log = root / "checks.log"
    rows = [r.split("\t", 1) for r in log.read_text().splitlines()] if log.exists() else []
    failed = sum(1 for rc, args in rows if rc != "0" and re.search(r"--repair (plan|intake) ", args))
    last = {}
    for rc, args in rows:
        m = re.search(r"--repair (plan|intake) ", args)
        if m:
            last[m[1]] = rc
    return failed, last.get("plan") == "0" and last.get("intake") == "0"


def main(argv):
    if argv == ["--real"]:
        for case, (change, merged) in CASES.items():
            s = score(case, git(REPO, "show", f"{merged}:docs/loom/{change}/plan.md"))
            print(case, change, f"found {s['found']}/{s['needed']} extra {s['extra']}", s["missed"])
        return
    out = Path(argv[0]).resolve()
    usage = json.loads((out / "usage.json").read_text()) if (out / "usage.json").exists() else {}
    rows = []
    for row in json.loads((out / "index.json").read_text()):
        root = out / row["run"]
        plan = root / "repo/docs/loom" / row["change"] / "plan.md"
        row = {**row, **usage.get(row["run"], {}), "plan": plan.exists()}
        row["failed_checks"], row["passes"] = checks(root)
        rows.append({**row, **(score(row["case"], plan.read_text(encoding="utf-8")) if plan.exists()
                               else {"recall": 0.0, "extra": None})})
    (out / "scores.json").write_text(json.dumps(rows, indent=1, ensure_ascii=False))
    print("| Run | Case | Version | Found | Recall % | Extra | Failed checks | Passes | Tokens | Tools | Seconds |")
    print("|---|---|---|---|---|---|---|---|---|---|---|")
    for r in sorted(rows, key=lambda r: (r["case"], r["version"], r["repeat"])):
        print(f"| {r['run']} | {r['case']} | {r['version']} | {r.get('found')}/{r.get('needed')} | {r['recall']} | "
              f"{r['extra']} | {r['failed_checks']} | {r['passes']} | {r.get('tokens')} | {r.get('tools')} | "
              f"{r.get('seconds')} |")
    for version in "xy":
        mine = [r for r in rows if r["version"] == version]
        for field in ("recall", "extra", "failed_checks", "tokens", "tools", "seconds"):
            values = [r[field] for r in mine if r.get(field) is not None]
            if values:
                print(f"{version} {field}: mean {statistics.mean(values):.1f}, "
                      f"range {min(values)}-{max(values)}, n {len(values)}")


if __name__ == "__main__":
    main(sys.argv[1:])
