"""Read each run's usage and folder breaches from the agents' transcripts.

Usage: usage.py <output-dir> <transcript>...
Adds to usage.json, which already holds each completion notice's total as `tokens`.
new_tokens is supplementary: input + cache writes + output, one count per
model response. Cache reads are recorded apart. Prints paths a run used outside its folder.
"""
import json
import re
import sys
from datetime import datetime
from pathlib import Path


def read(path):
    seen, tools, times, calls, text = {}, 0, [], [], ""
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        row = json.loads(line)
        if row.get("timestamp"):
            times.append(datetime.fromisoformat(row["timestamp"].replace("Z", "+00:00")))
        message = row.get("message") or {}
        if row.get("type") == "user" and not text:
            text = json.dumps(message.get("content"), ensure_ascii=False)
        if row.get("type") != "assistant":
            continue
        if message.get("usage"):
            seen[message.get("id")] = message["usage"]
        for part in message.get("content") or []:
            if isinstance(part, dict) and part.get("type") == "tool_use":
                tools += 1
                calls.append((part["name"], json.dumps(part["input"], ensure_ascii=False)))
    run = re.search(r"/runs/(r[0-9a-f]{8})", text)[1]
    new = sum(u.get("input_tokens", 0) + u.get("cache_creation_input_tokens", 0) + u.get("output_tokens", 0)
              for u in seen.values())
    cached = sum(u.get("cache_read_input_tokens", 0) for u in seen.values())
    output = sum(u.get("output_tokens", 0) for u in seen.values())
    return run, {"new_tokens": new, "output_tokens": output, "cache_read": cached, "tools": tools,
                 "seconds": round((max(times) - min(times)).total_seconds())}, calls


def main(argv):
    out = Path(argv[0])
    file = out / "usage.json"
    usage = json.loads(file.read_text()) if file.exists() else {}
    for path in argv[1:]:
        run, row, calls = read(path)
        usage[run] = {**usage.get(run, {}), **row}
        print(run, row)
        for name, body in calls:
            outside = [p for p in re.findall(r"(?<![\w.}])/(?:home|root|mnt|tmp)/[^\s\"'\\;)]*", body)
                       if f"/runs/{run}" not in p]
            if outside or name in ("Skill", "Agent", "WebFetch", "WebSearch"):
                print("  outside:", name, outside[:3])
    file.write_text(json.dumps(usage, indent=1))


if __name__ == "__main__":
    main(sys.argv[1:])
