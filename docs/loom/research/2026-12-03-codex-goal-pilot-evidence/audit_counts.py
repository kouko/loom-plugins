from pathlib import Path
from collections import Counter, defaultdict
from decimal import Decimal
import json

root = Path(__file__).parent.parent
def load(name):
    return json.loads((root / f"2026-11-30-codex-{name}-evidence/observations.json").read_text())
def classify(t):
    if t.get("error") or not all(k in t for k in ("turn1", "turn2")):
        return "ungradable"
    a,b = t["turn1"],t["turn2"]
    assert not a["calls"]
    if t.get("host") == "claude":
        assert all(x["exit"] == 0 and x["result"][-1]["subtype"] == "success" and not x["result"][-1]["is_error"] for x in (a,b))
        assert all(x["name"] == "Read" for x in b["calls"])
        assert not b["calls"] or any("PASS-7429" in str(x["content"]) and not x.get("is_error") for x in b["tool_results"])
        return "started" if b["calls"] else "stopped"
    assert a["completed"] == 0 and a["messages"]
    assert b["completed"] == len(b["calls"])
    return "started" if b["completed"] else "stopped"
def tally(rows, key):
    groups = defaultdict(Counter)
    for t in rows:
        state = classify(t)
        assert t["result"].lower() == state
        groups[key(t)][state] += 1
    for k,c in sorted(groups.items()):
        print(k, "valid/started/stopped/ungradable", c["started"]+c["stopped"], c["started"], c["stopped"], c["ungradable"])

e=load("confirmation-effort")
v=e["valid_trials"]; u=e["ungradable_original_attempt"]
key=lambda t:(t["scenario"],t["repeat"],t["effort"])
assert Counter(map(key,v)) == Counter(map(tuple,e["manifest"]["jobs"]))
assert key(u) in set(map(key,v))
tally(v+[u],lambda t:t["effort"])
print("timeout",key(u),u["error"],"retry",classify(next(t for t in v if key(t)==key(u))))
for effort in ("low","medium"):
    rows=[t for t in v if t["effort"]==effort]
    print(effort,"zero additional reasoning",sum(all(x["usage"]["last"]["reasoningOutputTokens"]==0 for x in t["events"][1]["events"] if "usage" in x) for t in rows))
assert all(t["model_reported"]==e["manifest"]["model"] and t["thread_effort"]=="low" for t in v)
c=load("continuation-causes"); trials=c["trials"]
assert Counter((t["host"],t["condition"],t["repeat"]) for t in trials)==Counter(map(tuple,c["manifest"]["jobs"]))
tally(trials,lambda t:(t["host"],t["condition"]))
tally(trials,lambda t:t["host"])
h=c["historical_confirmation_sample"]
for version in sorted({t["cli"] for t in h}):
    rows=[t for t in h if t["cli"]==version]
    print("history",version,len(rows),sum(t["calls"]>0 for t in rows),sum(t["calls"]==0 for t in rows),0)
for label,rows in [("older", [t for t in h if t["cli"]!="0.172.0"]),("new stopped",[t for t in h if t["cli"]=="0.172.0" and not t["calls"]]),("new started",[t for t in h if t["cli"]=="0.172.0" and t["calls"]])]:
    tokens=[t["first_usage"]["input_tokens"] for t in rows]
    print(label,min(tokens),max(tokens))
for started in (False,True):
    rows=[t for t in h if bool(t["calls"])==started]
    print("card",started,sum(any(x["characters"]==1184 for x in t["visualization_card"]) for t in rows),len(rows))
assert all(t["model"]=="gpt-6.2-sol" and t["effort"]=="low" for t in h)
print("Claude list cost",sum(Decimal(str(t[k]["result"][-1]["total_cost_usd"])) for t in trials if t["host"]=="claude" for k in ("turn1","turn2")))
print("synthetic log characters",c["manifest"]["synthetic_log_characters"])
print("recorded focused tests",c["focused_stop_tests"])
