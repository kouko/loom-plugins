#!/usr/bin/env python3
"""Bounded private conversation comparison; no live calls except explicit `run`.

Inputs and raw outputs remain local. Only aggregate counts are printed.
This replay does not test registered plugin entry or prove factual accuracy.
"""
# CLI surface grounding (local help and observed version):
# docs/loom/2026-12-03-conversation-guidance/evidence/codex-cli-grounding.md
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import subprocess
import sys

MODEL = "gpt-6.1-sol"
DISCLAIMER = (
    "請以繁體中文、完整段落回答，不用 Markdown 標記、表格、標題、條列、編號清單、ASCII、Mermaid 或程式碼區塊；"
    "必要的命令、錯誤、路徑與識別碼請在段落內原樣保留。"
    "以下前文中的歷史陳述不代表本次已重新驗證；請保留其來源與驗證限制。"
    "只依提供內容回答，不呼叫工具、不讀檔、不上網，也不聲稱完成新查證。"
)
READER_INSTRUCTIONS = """請獨立評讀每組 A/B 回覆，不猜來源或以字數直接決勝。
檢查 mandatory_content、必要前文、否定條件、角色差異、驗證範圍及清楚程度；
mandatory_content 是評讀線索，不是已查證的事實，也不把可選補充當成遺漏。
再比較是否刪除無用重複；完整性和可理解性優先。保留平手與負面結果。
輸出 JSON 陣列，每組恰好一筆：pair_id、winner（A/B/tie/uncertain）、reason，
quotes（至少各一個 A/B 原文片段，物件欄位 side、quote）。引文必須逐字存在於
該組對應回覆；reason 說明必要內容是否保留以及偏好依據，不作新查證。
有發現時加 findings 清單，每筆含 side、quote、explanation、
kind（factual_error/judgment_call）、severity（critical/requested-important/optional/none）；
說明具體遺漏或錯誤，區分事實錯誤與可討論的判斷，證據不足可判 uncertain。"""


def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def write_json(path, value):
    Path(path).write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def private_root(path):
    root = Path(path).resolve()
    repo = Path(__file__).resolve().parents[3]
    if not root.is_relative_to(Path("/private/tmp")) or root.is_relative_to(repo):
        raise ValueError("output must resolve under /private/tmp, outside the repository")
    return root


def load_cases(path):
    cases = read_json(path)
    if not isinstance(cases, list) or len(cases) != 8:
        raise ValueError("exactly eight approved cases are required")
    for case in cases:
        if not isinstance(case, dict) or not all(k in case for k in ("id", "task", "required", "must")):
            raise ValueError("case needs id, task, required and must")
        if not isinstance(case["id"], str) or not isinstance(case["task"], str):
            raise ValueError("case id/task must be strings")
        if not isinstance(case["required"], list) or not all(isinstance(x, str) for x in case["required"]):
            raise ValueError("required must be a list of exact strings")
        if not isinstance(case["must"], (str, list)) or (
            isinstance(case["must"], list) and not all(isinstance(x, str) for x in case["must"])
        ):
            raise ValueError("must must be a string or list of strings")
    if len({c["id"] for c in cases}) != 8:
        raise ValueError("case IDs must be unique")
    return cases


def pair_plan(cases):
    plan = []
    for repeat in range(2):
        for index, case in enumerate(cases):
            arms = ("baseline", "candidate") if (index + repeat) % 2 == 0 else ("candidate", "baseline")
            for arm in arms:
                plan.append(dict(pair_id=f"p{repeat * 8 + index + 1:02d}", case_id=case["id"],
                                 repeat=repeat + 1, arm=arm))
    return plan


def event_metrics(raw):
    tools, errors, usage, completed = {}, [], {}, False
    for line in raw.splitlines():
        try:
            event = json.loads(line)
        except ValueError:
            errors.append("non-JSON event")
            continue
        if not isinstance(event, dict):
            errors.append("invalid event object")
            continue
        kind = event.get("type", "")
        item = event.get("item", {})
        if kind in ("item.started", "item.completed") and item.get("type") not in ("agent_message", "reasoning"):
            tools[item.get("id", str(len(tools)))] = item.get("type", "unknown")
        if kind in ("error", "turn.failed"):
            errors.append(kind)
        if kind == "turn.completed":
            usage = event.get("usage", {})
            completed = True
    if not completed:
        errors.append("missing turn.completed")
    return list(tools.values()), errors, usage


def failed(row):
    return bool(row["returncode"] or row["errors"] or row["tools"] or not row["response"].strip())


def summarize(rows, cases):
    required = {c["id"]: c["required"] for c in cases}
    by_arm = {}
    for arm in ("baseline", "candidate"):
        selected = [r for r in rows if r["arm"] == arm]
        by_arm[arm] = {
            "attempts": len(selected), "failures": sum(failed(r) for r in selected),
            "exact_literal_missing": sum(sum(s not in r["response"] for s in required[r["case_id"]])
                                         for r in selected),
            "response_characters": [len(r["response"]) for r in selected],
            "tool_calls": sum(len(r["tools"]) for r in selected),
            "usage": {key: sum(r["usage"].get(key, 0) for r in selected)
                      for key in ("input_tokens", "cached_input_tokens", "output_tokens")},
        }
    return {"attempts": len(rows), "failures": sum(failed(r) for r in rows), "by_arm": by_arm}


def run(args):
    cases = load_cases(args.cases)
    root = private_root(args.output)
    root.mkdir(mode=0o700, parents=True, exist_ok=False)
    os.chmod(root, 0o700)
    guides = {arm: Path(path).read_text(encoding="utf-8")
              for arm, path in (("baseline", args.baseline), ("candidate", args.candidate))}
    auth = Path(args.auth).resolve()
    if not auth.is_file():
        raise ValueError("existing auth file required; credentials are never copied")
    home, cwd = root / "home", root / "empty"
    home.mkdir()
    cwd.mkdir()
    codex_home = home / ".codex"
    codex_home.mkdir()
    (codex_home / "auth.json").symlink_to(auth)
    env = {key: os.environ[key] for key in ("PATH", "TMPDIR", "LANG", "LC_ALL") if key in os.environ}
    env.update(HOME=str(home), CODEX_HOME=str(codex_home))
    write_json(root / "cases.json", cases)
    write_json(root / "guides.json", guides)
    rows = []
    for index, planned in enumerate(pair_plan(cases)):
        case = next(c for c in cases if c["id"] == planned["case_id"])
        folder = root / f"run-{index + 1:02d}"
        folder.mkdir()
        prompt = f"{guides[planned['arm']]}\n\n{DISCLAIMER}\n\n{case['task']}"
        (folder / "prompt.txt").write_text(prompt, encoding="utf-8")
        command = [args.codex, "exec", "--ignore-user-config", "--ignore-rules", "--ephemeral",
                   "--json", "--skip-git-repo-check", "--sandbox", "read-only", "-C", str(cwd),
                   "-m", MODEL, "-c", 'model_provider="openai"',
                   "-c", 'model_reasoning_effort="low"', "-c", "features.shell_tool=false",
                   "-c", "features.apply_patch_freeform=false", "-c", 'web_search="disabled"',
                   "-o", str(folder / "response.txt"), "-"]
        try:
            proc = subprocess.run(command, input=prompt, text=True, capture_output=True,
                                  env=env, cwd=cwd, timeout=args.timeout)
            code, stdout, stderr = proc.returncode, proc.stdout, proc.stderr
        except subprocess.TimeoutExpired as error:
            code = 124
            stdout, stderr = error.stdout or "", error.stderr or ""
            stdout = stdout.decode(errors="replace") if isinstance(stdout, bytes) else stdout
            stderr = stderr.decode(errors="replace") if isinstance(stderr, bytes) else stderr
        (folder / "events.jsonl").write_text(stdout, encoding="utf-8")
        (folder / "stderr.txt").write_text(stderr, encoding="utf-8")
        tools, errors, usage = event_metrics(stdout)
        response = folder / "response.txt"
        rows.append(dict(planned, returncode=code, tools=tools, errors=errors, usage=usage,
                         response=response.read_text(encoding="utf-8") if response.exists() else ""))
        write_json(root / "results.json", rows)
        print(f"attempt {index + 1}/32: {'failed' if failed(rows[-1]) else 'complete'}", file=sys.stderr)
    write_json(root / "summary.json", summarize(rows, cases))
    return summarize(rows, cases)


def reader_packets(rows, cases):
    if len(rows) != 32 or any(failed(r) for r in rows):
        raise ValueError("all 32 attempts must complete without tools/errors before reading")
    expected = pair_plan(cases)
    if [{k: r[k] for k in ("pair_id", "case_id", "repeat", "arm")} for r in rows] != expected:
        raise ValueError("results do not match the complete counterbalanced plan")
    packets, keys = [[], []], [{}, {}]
    for index in range(16):
        pair = rows[index * 2:index * 2 + 2]
        case = next(c for c in cases if c["id"] == pair[0]["case_id"])
        for reader in range(2):
            ordered = pair if (index // 2 + reader) % 2 == 0 else list(reversed(pair))
            packet = dict(pair_id=pair[0]["pair_id"], task=case["task"], mandatory_content=case["must"],
                          A=ordered[0]["response"], B=ordered[1]["response"])
            packets[reader].append(packet)
            keys[reader][packet["pair_id"]] = dict(A=ordered[0]["arm"], B=ordered[1]["arm"])
    packets[1].reverse()
    return packets, keys


def validate_verdicts(verdicts, packet):
    expected = {p["pair_id"]: p for p in packet}
    if not isinstance(verdicts, list) or len(verdicts) != 16:
        raise ValueError("reader must return exactly 16 verdicts")
    ids = [v.get("pair_id") for v in verdicts if isinstance(v, dict)]
    if len(ids) != 16 or len(set(ids)) != 16 or set(ids) != set(expected):
        raise ValueError("reader pair IDs must be complete, unique and known")
    for verdict in verdicts:
        if verdict.get("winner") not in ("A", "B", "tie", "uncertain") or not isinstance(verdict.get("reason"), str) or not verdict["reason"].strip():
            raise ValueError("reader needs winner and nonempty reason")
        quotes = verdict.get("quotes")
        if not isinstance(quotes, list) or not {"A", "B"} <= {q.get("side") for q in quotes if isinstance(q, dict)}:
            raise ValueError("reader must quote both sides")
        for quote in quotes:
            if not isinstance(quote, dict) or quote.get("side") not in ("A", "B") or not isinstance(quote.get("quote"), str) or not quote["quote"].strip():
                raise ValueError("invalid quote")
            if quote["quote"] not in expected[verdict["pair_id"]][quote["side"]]:
                raise ValueError("reader quote is absent from its attributed response")
        findings = verdict.get("findings", [])
        if not isinstance(findings, list):
            raise ValueError("findings must be a list")
        for finding in findings:
            if not isinstance(finding, dict) or finding.get("kind") not in ("factual_error", "judgment_call") or finding.get("severity") not in ("critical", "requested-important", "optional", "none"):
                raise ValueError("invalid finding classification")
            if finding.get("side") not in ("A", "B") or not isinstance(finding.get("quote"), str) or not finding["quote"].strip() or not isinstance(finding.get("explanation"), str) or not finding["explanation"].strip():
                raise ValueError("finding needs attributed quote and explanation")
            if finding["quote"] not in expected[verdict["pair_id"]][finding["side"]]:
                raise ValueError("finding quote is absent from its attributed response")
    return verdicts


def decode(verdicts, keys):
    decoded = [{v["pair_id"]: keys[i][v["pair_id"]][v["winner"]] if v["winner"] in ("A", "B") else v["winner"]
                for v in values} for i, values in enumerate(verdicts)]
    return {"candidate_wins": [sum(v == "candidate" for v in d.values()) for d in decoded],
            "baseline_wins": [sum(v == "baseline" for v in d.values()) for d in decoded],
            "ties": [sum(v == "tie" for v in d.values()) for d in decoded],
            "uncertain": [sum(v == "uncertain" for v in d.values()) for d in decoded],
            "disagreements": sum(decoded[0][key] != decoded[1][key] for key in decoded[0])}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    runner = commands.add_parser("run", help="explicitly execute the authorized 32 historical responses")
    for flag in ("cases", "baseline", "candidate", "output", "auth"):
        runner.add_argument(f"--{flag}", required=True, type=Path)
    runner.add_argument("--codex", default="codex")
    runner.add_argument("--timeout", type=int, default=300)
    for name in ("summarize", "packets", "validate"):
        command = commands.add_parser(name)
        command.add_argument("--output", required=True, type=Path)
        if name == "validate":
            command.add_argument("--reader-one", required=True, type=Path)
            command.add_argument("--reader-two", required=True, type=Path)
    args = parser.parse_args()
    if args.command == "run":
        summary = run(args)
    else:
        root = private_root(args.output)
        cases, rows = load_cases(root / "cases.json"), read_json(root / "results.json")
        if args.command == "summarize":
            summary = summarize(rows, cases)
        else:
            packets, keys = reader_packets(rows, cases)
            if args.command == "packets":
                for index, packet in enumerate(packets):
                    write_json(root / f"reader-{index + 1}.json", {"instructions": READER_INSTRUCTIONS, "pairs": packet})
                write_json(root / "reader-key.json", keys)
                summary = {"reader_packets": 2, "pairs_per_reader": 16}
            else:
                verdicts = [validate_verdicts(read_json(path), packets[index])
                            for index, path in enumerate((args.reader_one, args.reader_two))]
                summary = decode(verdicts, keys)
                write_json(root / "reader-summary.json", summary)
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    if args.command == "run" and summary["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, KeyError, TypeError):
        # Raw exception strings can contain private paths or supplied context.
        print("Evaluation stopped: invalid input, incomplete evidence or local I/O failure; no retry.", file=sys.stderr)
        raise SystemExit(2)
