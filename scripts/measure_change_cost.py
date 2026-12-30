#!/usr/bin/env python3
"""Measure what each loom change cost, from local Claude Code session logs.

    python3 scripts/measure_change_cost.py \\
        --since 2026-12-16T00:00:00Z --until 2026-12-30T06:00:00Z \\
        --split-version 3.140.0 --split-time 2026-12-29T21:02:37Z

It opens the logs for reading only, uses no network, and prints Markdown holding
change ids of this repository, loom station names, loom and built-in agent
types, model ids and numbers.
The report never holds conversation text, paths or other projects' names; the
error for a missing log folder names that folder. The log format is undocumented;
it was read from Claude Code 2.1.358, and a line that does not fit, or a log or
folder that cannot be opened, is skipped and counted. A link to a missing folder
is not counted.

How a number is made:

- Change: the dated id in the record's Git branch. A subagent whose branch names
  none takes the change its session was on when it started, else the only change
  id its prompt names, because sessions often dispatch from the main branch. Ids
  without an intent file in this repository are counted, never named; records
  with no id are counted as unattributed.
- Stage: the last loom station the session entered, through the Skill tool, a
  change of the skill Claude Code attributes replies to, or a Read or Bash call
  naming the installed skill file of exactly one station. Utility skills do not
  end it.
- Subagent stage: the session's, unless the role settles it, because work redone
  after a later station was loaded would land there. An implementer or adversary
  is build, except in closing-review, where it is a fix round. An acceptance
  tester is closing-review, and so is a reviewer started in build or ship. When
  a session redoes work after loading a later station without reopening an
  earlier one, agents whose role settles nothing (such as general-purpose) and
  the main agent stay under the later station.
- Role: the agent type in the subagent's meta file, not the name it was given.
  Only agents of the three loom plugins and Claude Code's built-in ones are printed; every
  other name could be private, so they share one row per stage, "其他 agent".
- Main-agent time: gaps between consecutive records, except a gap that ends with
  a user message, an answer to a question, or injected text while no work is
  open. A tool call opens work, and so does its result unless that ends the turn;
  a finished turn, a user message, an interruption or a compaction summary closes
  it; other injected text changes nothing. A gap that ends with a background-task
  notification always counts, and it changes nothing either. So waiting for a
  subagent is included, except when other injected text ends the wait, and
  main-agent time and subagent time overlap and are not added together. A
  permission prompt leaves no mark, so waiting on one is counted as work. A
  change without any main-agent record shows no time instead of zero.
- Subagent time: first to last record, less the idle time before it was resumed.
  Text arriving more than 60 seconds after a finished turn is a resume; after a
  shorter pause, or with a background-task notification, the run just goes on.
  A subagent that started before --since is left out whole; one still active
  after it is counted as left out.
- Review round: reviewers of closing-review whose work overlaps in time, so a
  confirmation resumed after more than those 60 seconds is a new round, unless
  another reviewer was working then.
- Copied history: a log repeating another's records adds no time or tokens for
  them, but they still tell which station and change the log was in.
- Tokens: one count per reply id, at its largest value, because one reply spans
  several lines. Steps are ranked by fresh tokens (input + cache write + output);
  cache reads are listed beside them.
- Before or after: the version in the folder of the last loom-code skill the
  session loaded, else the start time; with neither, the run is on no side. An
  install under plugins/synced/ has no version in its folder, so a run that shows
  no other version is placed by start time.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import statistics
import sys
from bisect import bisect_right
from collections import defaultdict
from collections.abc import Iterable
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path

STATIONS = {"capture-intent", "write-spec", "write-plan", "build", "closing-review", "ship", "maintain"}
NO_STAGE = "（站點之外）"
MAIN_ROLE = "主 agent"
OTHER_ROLE = "其他 agent"
PRINTED_ROLE = re.compile(r"loom-(?:code|design|workflow):[a-z-]+|general-purpose|Explore|Plan|claude|claude-code-guide"
                          r"|statusline-setup|web-fetch|fork")
CHANGE_ID = r"\d{4}-\d{2}-\d{2}-[a-z0-9][a-z0-9-]*"
BRANCH_CHANGE = re.compile(rf"(?:^|/)({CHANGE_ID})$")
PROMPT_CHANGE = re.compile(rf"(?<!\d){CHANGE_ID}")
LOADED_VERSION = re.compile(r"Base directory for this skill:[^\n]*/plugins/cache/[^/\n]+/loom-code/(\d+)\.(\d+)\.(\d+)/")
STATION_FILE = re.compile(rf"(.*?)skills/({'|'.join(sorted(STATIONS))})/SKILL\.md")
INSTALLED_PLUGIN = re.compile(r"/plugins/(?:[^/]+/)*loom-[^/]+/(?:[^/]+/)?$")
BETWEEN_PATHS = re.compile(r"[\s\"';|&,=(){}<>]+")
OPENING_TOOLS = {"Read": "file_path", "Bash": "command"}
QUESTION_TOOLS = {"AskUserQuestion", "ExitPlanMode"}
INTERRUPTION = "[Request interrupted"
RESUME_SECONDS = 60
MIN_SAMPLE = 10
SLOWEST = 12
Version = tuple[int, int, int]


@dataclass
class Usage:
    fresh: int = 0
    output: int = 0
    cache_read: int = 0

    def add(self, other: "Usage") -> None:
        self.fresh += other.fresh
        self.output += other.output
        self.cache_read += other.cache_read


@dataclass
class Record:
    time: float
    uuid: str
    branch_change: str | None
    is_reply: bool
    station: str | None
    has_text: bool  # a user record that is not a tool result
    is_injected: bool  # written by Claude Code or another agent, not typed
    is_notification: bool
    ends_turn: bool  # a reply that calls no tool, or a result that hands the turn back
    leaves_work_open: bool | None  # None: whatever was open before it stays so
    answers_question: bool


@dataclass
class Log:
    path: Path
    session: str = ""
    records: list[Record] = field(default_factory=list)
    replies: dict[str, tuple[Record, str, Usage]] = field(default_factory=dict)
    versions: list[tuple[float, Version]] = field(default_factory=list)
    attributed: str | None = None
    own_type: str | None = None
    prompt_change: str | None = None
    unreadable: int = 0


@dataclass
class Run:
    role: str
    stage: str
    start: float
    seconds: float
    legs: list[tuple[float, float]]
    usage: Usage
    models: set[str]


@dataclass
class Change:
    stage_seconds: dict[str, float] = field(default_factory=lambda: defaultdict(float))
    stage_usage: dict[str, Usage] = field(default_factory=lambda: defaultdict(Usage))
    main_models: dict[str, set[str]] = field(default_factory=lambda: defaultdict(set))
    runs: list[Run] = field(default_factory=list)
    has_main: bool = False

    @property
    def main_seconds(self) -> float:
        return sum(self.stage_seconds.values())

    @property
    def usage(self) -> Usage:
        total = Usage()
        for part in [*self.stage_usage.values(), *(run.usage for run in self.runs)]:
            total.add(part)
        return total

    @property
    def models(self) -> set[str]:
        return set().union(*self.main_models.values(), *(run.models for run in self.runs))

    @property
    def review_rounds(self) -> int:
        legs = sorted(leg for run in self.runs
                      if run.role.endswith("reviewer") and run.stage == "closing-review" for leg in run.legs)
        rounds, end = 0, float("-inf")
        for start, stop in legs:
            rounds += start > end
            end = max(end, stop)
        return rounds


@dataclass
class Result:
    changes: dict[str, Change] = field(default_factory=dict)
    before: list[Run] = field(default_factory=list)
    after: list[Run] = field(default_factory=list)
    split: bool = False
    acceptance_elsewhere: int = 0
    version_unknown: int = 0
    on_no_side: int = 0
    unattributed: int = 0
    unattributed_usage: Usage = field(default_factory=Usage)
    elsewhere: int = 0
    elsewhere_usage: Usage = field(default_factory=Usage)
    started_early: int = 0
    unreadable: int = 0
    unreadable_files: int = 0


def parse_time(text: str) -> float:
    moment = datetime.fromisoformat(text)
    if moment.tzinfo is None:
        raise ValueError(f"time without a zone: {text}")
    return moment.timestamp()


def parse_version(text: str) -> Version:
    major, minor, patch = (int(part) for part in text.split("."))
    return major, minor, patch


def _station(name: object) -> str | None:
    plugin, _, skill = str(name).partition(":")
    return skill if plugin.startswith("loom-") and skill in STATIONS else None


def _opened_station(call: dict) -> str | None:
    """The only station whose installed skill file this call names; other copies are just being read."""
    if call["name"] not in OPENING_TOOLS:
        return None
    words = BETWEEN_PATHS.split(str(call["input"].get(OPENING_TOOLS[call["name"]])))
    installed = {found[2] for found in map(STATION_FILE.match, words) if found and INSTALLED_PLUGIN.search(found[1])}
    return installed.pop() if len(installed) == 1 else None


def _stage_of(role: str, session_stage: str) -> str:
    if role.endswith(("implementer", "adversary")) and session_stage != "closing-review":
        return "build"
    if role.endswith("acceptance-tester") or (role.endswith("reviewer") and session_stage in ("build", "ship")):
        return "closing-review"
    return session_stage


def read_log(path: Path, until: float) -> Log:
    log = Log(path)
    tools: dict[str, dict] = {}
    with path.open(encoding="utf-8", errors="replace") as lines:
        for line in lines:
            if not line.strip():
                continue
            try:
                data = json.loads(line)
                if data.get("type") in ("user", "assistant"):
                    _read_record(log, data, tools, until)
            except (ValueError, TypeError, AttributeError, KeyError):
                log.unreadable += 1
    log.records.sort(key=lambda record: record.time)
    return log


def _read_record(log: Log, data: dict, tools: dict[str, dict], until: float) -> None:
    time = parse_time(data["timestamp"])
    if time > until:
        return
    message = data["message"]
    content = message.get("content") or []
    blocks = [{"type": "text", "text": content}] if isinstance(content, str) else content
    is_reply = data["type"] == "assistant"
    calls = [block for block in blocks if block["type"] == "tool_use"]
    results = [block for block in blocks if block["type"] == "tool_result"]
    text = "".join(block.get("text", "") for block in blocks if block["type"] == "text")

    station = None
    # The attribution repeats on later replies, so only a change of it is an entry.
    if is_reply and data.get("attributionSkill") != log.attributed:
        log.attributed = data.get("attributionSkill")
        station = _station(log.attributed)
    for call in calls:
        tools[call["id"]] = call
        if call["name"] == "Skill":
            station = _station(call["input"].get("skill")) or station
        station = _opened_station(call) or station
    asked = [tools.get(result.get("tool_use_id"), {}) for result in results]

    log.session = log.session or data.get("sessionId", "")
    log.own_type = log.own_type or data.get("attributionAgent")
    # Any other text can quote a path, so only the head of injected skill text proves a version.
    if data.get("isMeta") and (found := LOADED_VERSION.match(text)):
        major, minor, patch = (int(part) for part in found.groups())
        log.versions.append((time, (major, minor, patch)))

    if not log.records:
        named = set(PROMPT_CHANGE.findall(text))
        log.prompt_change = named.pop() if len(named) == 1 else None

    interrupted = text.startswith(INTERRUPTION)
    is_notification = (data.get("origin") or {}).get("kind") == "task-notification"
    if interrupted or data.get("isCompactSummary"):
        leaves_work_open = False
    elif calls or results:
        leaves_work_open = data.get("toolEndsTurn") is not True
    else:
        leaves_work_open = None if is_notification or data.get("isMeta") else False

    branch = BRANCH_CHANGE.search(data.get("gitBranch") or "")
    record = Record(
        time=time, uuid=data["uuid"], branch_change=branch.group(1) if branch else None, is_reply=is_reply,
        station=station, has_text=not is_reply and not results,
        is_injected=bool(data.get("isMeta") or data.get("isCompactSummary")) and not interrupted,
        is_notification=is_notification,
        ends_turn=(is_reply and not calls) or data.get("toolEndsTurn") is True,
        leaves_work_open=leaves_work_open,
        answers_question=any(call.get("name") in QUESTION_TOOLS for call in asked))
    usage = message.get("usage")
    if is_reply and usage and message["model"] != "<synthetic>":
        made = usage.get("output_tokens") or 0
        fresh = (usage.get("input_tokens") or 0) + (usage.get("cache_creation_input_tokens") or 0) + made
        read = usage.get("cache_read_input_tokens") or 0
        first, model, seen = log.replies.get(message["id"], (record, message["model"], Usage()))
        log.replies[message["id"]] = (first, model, Usage(
            max(seen.fresh, fresh), max(seen.output, made), max(seen.cache_read, read)))
    log.records.append(record)


def _is_agent(path: Path) -> bool:
    return path.name.startswith("agent-")


def _legs(records: list[Record]) -> list[tuple[float, float]]:
    """Split a subagent's records where it had finished and was resumed later."""
    legs = [[records[0].time, records[0].time]]
    for previous, record in zip(records, records[1:]):
        resumed = (previous.ends_turn and record.has_text and not record.is_notification
                   and record.time - previous.time > RESUME_SECONDS)
        if resumed:
            legs.append([record.time, record.time])
        legs[-1][1] = record.time
    return [(start, end) for start, end in legs]


def _find_logs(roots: Iterable[Path]) -> tuple[set[Path], int]:
    """Every log's real path, and how many folders could not be listed.

    Config and project folders can link to one another, so a real folder is entered once.
    """
    paths: set[Path] = set()
    entered: set[str] = set()
    unlisted: set[str] = set()
    for root in roots:
        for folder, subfolders, files in os.walk(root, followlinks=True,
                                                 onerror=lambda error: unlisted.add(os.path.realpath(str(error.filename)))):
            real = os.path.realpath(folder)
            if real in entered:
                subfolders.clear()
                continue
            entered.add(real)
            paths.update(Path(os.path.realpath(os.path.join(folder, name)))
                         for name in [*subfolders, *files] if name.endswith(".jsonl"))
    return paths, len(unlisted)


def measure(roots: Iterable[Path], known: set[str], *, since: float = float("-inf"), until: float = float("inf"),
            split_version: Version | None = None, split_time: float | None = None) -> Result:
    paths, unlisted = _find_logs(roots)
    result = Result(split=split_version is not None or split_time is not None, unreadable_files=unlisted)
    logs = []
    for path in sorted(paths, key=lambda path: (_is_agent(path), str(path))):
        try:
            logs.append(read_log(path, until))
        except OSError:
            result.unreadable_files += 1
    result.unreadable = sum(log.unreadable for log in logs)
    changes: dict[str, Change] = defaultdict(Change)
    seen_records: set[str] = set()
    seen_replies: set[str] = set()
    timelines: dict[str, list[tuple[float, str | None, str]]] = defaultdict(list)
    versions: dict[str, list[tuple[float, Version]]] = defaultdict(list)
    for log in logs:
        if not _is_agent(log.path):
            versions[log.session] += log.versions

    def own(change: str | None, usage: Usage) -> Change | None:
        if change in known:
            return changes[change]
        if change:
            result.elsewhere += 1
            result.elsewhere_usage.add(usage)
        else:
            result.unattributed += 1
            result.unattributed_usage.add(usage)
        return None

    for log in logs:
        fresh_records = [record for record in log.records if record.uuid not in seen_records]
        fresh_ids = {record.uuid for record in fresh_records}
        seen_records |= fresh_ids
        replies = {key: value for key, value in log.replies.items() if key not in seen_replies}
        seen_replies.update(replies)
        if not fresh_records:
            continue
        if _is_agent(log.path):
            if replies:
                _add_run(log, fresh_records, replies, result, own, known, timelines[log.session],
                         versions[log.session], since, split_version, split_time)
            continue

        stage, previous, work_open, stage_at = NO_STAGE, None, False, {}
        for record in log.records:
            stage = record.station or stage
            stage_at[record.uuid] = stage
            timelines[log.session].append((record.time, record.branch_change, stage))
            user_wait = record.answers_question or (
                record.has_text and not record.is_notification
                and not (record.is_injected and work_open))
            if record.uuid in fresh_ids and record.time >= since and record.branch_change in known:
                change = changes[record.branch_change]
                change.has_main = True
                if previous and not user_wait:
                    change.stage_seconds[stage] += record.time - max(previous.time, since)
            previous = record
            if record.leaves_work_open is not None:
                work_open = record.leaves_work_open
        timelines[log.session].sort(key=lambda entry: entry[0])
        for record, model, usage in replies.values():
            if record.time < since:
                continue
            if change := own(record.branch_change, usage):
                where = stage_at.get(record.uuid, NO_STAGE)
                change.stage_usage[where].add(usage)
                change.main_models[where].add(model)
    result.changes = dict(changes)
    return result


def _add_run(log, records, replies, result, own, known, timeline, versions,
             since, split_version, split_time) -> None:
    start = records[0].time
    if start < since:
        result.started_early += records[-1].time >= since
        return
    index = bisect_right(timeline, start, key=lambda entry: entry[0]) - 1
    _, parent_change, stage = timeline[index] if index >= 0 else (0, None, NO_STAGE)
    branch = next((record.branch_change for record in records if record.branch_change), None)
    change = branch or parent_change or log.prompt_change
    role = _own_type(log.path) or log.own_type or ""
    usage, models = Usage(), set()
    for _, model, part in replies.values():
        usage.add(part)
        models.add(model)
    legs = _legs(records)
    run = Run(role, _stage_of(role, stage), start, sum(end - begin for begin, end in legs), legs, usage, models)
    if owner := own(change, usage):
        owner.runs.append(run)

    if not result.split or not role.endswith("acceptance-tester"):
        return
    loaded = [version for time, version in sorted(versions) if time <= start]
    if loaded and split_version:
        is_after = loaded[-1] >= split_version
    else:
        if split_time is None:
            result.on_no_side += 1
            return
        result.version_unknown += not loaded
        is_after = start >= split_time
    result.acceptance_elsewhere += change not in known
    (result.after if is_after else result.before).append(run)


def _own_type(path: Path) -> str | None:
    try:
        meta = json.loads(path.with_suffix(".meta.json").read_text(encoding="utf-8"))
        # For an agent that was given a name, agentType repeats that name.
        return meta.get("customAgentType") or meta.get("agentType")
    except (OSError, ValueError, AttributeError):
        return None


def top_share(seconds: list[float], count: int) -> float | None:
    total = sum(seconds)
    return sum(sorted(seconds, reverse=True)[:count]) / total if total else None


def _minutes(seconds: float) -> str:
    return f"{seconds / 60:.1f}"


def _table(header: list[str], rows: Iterable[list[object]]) -> list[str]:
    lines = [header, ["---"] * len(header), *rows]
    return ["| " + " | ".join(str(cell) for cell in line) + " |" for line in lines] + [""]


def _steps(changes: Iterable[Change]) -> list[tuple[tuple[str, str], int, float, Usage, set[str]]]:
    """One entry per (stage, role) over the given changes, most fresh tokens first."""
    totals: dict[tuple[str, str], list] = defaultdict(lambda: [0, 0.0, Usage(), set()])

    def add(key: tuple[str, str], count: int, seconds: float, usage: Usage, models: set[str]) -> None:
        entry = totals[key]
        entry[0] += count
        entry[1] += seconds
        entry[2].add(usage)
        entry[3] |= models

    for change in changes:
        for stage in {*change.stage_seconds, *change.stage_usage}:
            add((stage, MAIN_ROLE), 1, change.stage_seconds.get(stage, 0.0),
                change.stage_usage.get(stage, Usage()), change.main_models.get(stage, set()))
        for run in change.runs:
            role = run.role if PRINTED_ROLE.fullmatch(run.role) else OTHER_ROLE
            add((run.stage, role), 1, run.seconds, run.usage, run.models)
    return sorted(((key, *entry) for key, entry in totals.items()), key=lambda step: (-step[3].fresh, step[0]))


def _names(models: set[str]) -> str:
    return "、".join(sorted(models)) or "—"


def _comparison(result: Result) -> list[str]:
    sides = {"前": [run.seconds for run in result.before], "後": [run.seconds for run in result.after]}
    rows = []
    for name, seconds in sides.items():
        share = top_share(seconds, SLOWEST)
        rows.append([name, len(seconds), _minutes(sum(seconds)),
                     _minutes(statistics.median(seconds)) if seconds else "—",
                     f"{share:.0%}" if share is not None else "—"])
    lines = ["## 驗收時間：分界前後", "",
             *_table(["分界", "驗收次數", "總分鐘", "中位數分鐘", f"最慢 {SLOWEST} 次占比"], rows)]
    if min(map(len, sides.values())) < MIN_SAMPLE:
        lines.append(f"資料不足：任一邊少於 {MIN_SAMPLE} 次，不判斷變快或變慢。")
    else:
        old, new = (statistics.median(seconds) for seconds in sides.values())
        lines.append(f"中位數變化：{_minutes(old)} → {_minutes(new)} 分鐘。這是觀察到的差異，不證明原因。")
    return [*lines, "", f"其中 {result.acceptance_elsewhere} 次不屬於本 repo 的已知變更；"
            f"{result.version_unknown} 次看不出版本，依開始時間分邊。",
            f"另有 {result.on_no_side} 次看不出版本，也沒有給分界時間，所以前後都沒有算進去。", ""]


def render(result: Result) -> str:
    lines = ["# 變更成本量測", "", "## 每個變更", ""]
    changes = sorted(result.changes.items())
    lines += _table(["變更", "主 agent 分鐘", "審查輪數", "subagent 數", "新 token", "其中輸出", "快取讀取", "實際模型"],
                    ([name, _minutes(change.main_seconds) if change.has_main else "未歸屬", change.review_rounds,
                      len(change.runs), f"{change.usage.fresh:,}", f"{change.usage.output:,}", f"{change.usage.cache_read:,}", _names(change.models)]
                     for name, change in changes))
    lines += ["## 每個變更的階段", ""]
    lines += _table(["變更", "階段", "執行者", "次數", "分鐘", "新 token"],
                    ([name, stage, role, count, _minutes(seconds), f"{usage.fresh:,}"]
                     for name, change in changes for (stage, role), count, seconds, usage, _ in _steps([change])))
    lines += ["## 步驟用量排名", ""]
    lines += _table(["名次", "階段", "執行者", "次數", "分鐘", "新 token", "快取讀取", "實際模型"],
                    ([rank, stage, role, count, _minutes(seconds), f"{usage.fresh:,}", f"{usage.cache_read:,}", _names(models)]
                     for rank, ((stage, role), count, seconds, usage, models)
                     in enumerate(_steps(result.changes.values()), 1)))
    if result.split:
        lines += _comparison(result)
    lines += ["## 沒有算進上面的紀錄", "",
              *_table(["情況", "數量", "新 token"], [
                  ["未歸屬：分支與 subagent 提示都沒有指出單一變更（回覆或 subagent）", result.unattributed,
                   f"{result.unattributed_usage.fresh:,}"],
                  ["代號不在本 repo（回覆或 subagent）", result.elsewhere, f"{result.elsewhere_usage.fresh:,}"],
                  ["在 --since 之前開始、之後仍有紀錄的 subagent", result.started_early, "—"],
                  ["讀不懂而略過的行", result.unreadable, "—"],
                  ["打不開而略過的紀錄檔或資料夾", result.unreadable_files, "—"]])]
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    parser.add_argument("--logs", type=Path, action="append",
                        help="log folder, repeatable (default: projects/ under CLAUDE_CONFIG_DIR or ~/.claude)")
    parser.add_argument("--repo", type=Path, default=Path(__file__).resolve().parents[1],
                        help="checkout whose docs/loom/intent names the known changes")
    parser.add_argument("--since", type=parse_time, default=float("-inf"), help="ISO time with a zone")
    parser.add_argument("--until", type=parse_time, default=float("inf"),
                        help="ISO time with a zone; fix it to repeat a measurement while logs keep growing")
    parser.add_argument("--split-version", type=parse_version, help="first loom-code version of the 'after' side")
    parser.add_argument("--split-time", type=parse_time, help="merge time, used when a run's version is unknown")
    options = parser.parse_args(argv)
    config = Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude")
    roots = options.logs or [config / "projects"]
    for root in roots:
        if not root.is_dir():
            parser.error(f"no log folder at {root}")
    known = {path.stem for path in (options.repo / "docs/loom/intent").glob("*.md")}
    print(render(measure(roots, known, since=options.since, until=options.until,
                         split_version=options.split_version, split_time=options.split_time)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
