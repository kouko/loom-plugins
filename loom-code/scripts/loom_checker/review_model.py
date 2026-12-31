"""Which model ran a review, read from the current Claude Code session's logs.

`observe_model` finds the log that states a verdict and reads the model of its
replies, `model_line` words the result for the pull request and the acceptance
test report, and `model_check_failure` checks a recorded result. The result is
committed to a possibly public repository, so it holds only cleaned names;
`_clean` says what cleaning removes.
"""
from __future__ import annotations

from collections.abc import Iterable, Iterator, Mapping
from pathlib import Path
from urllib.parse import urlsplit
import json
import os
import re
import unicodedata


_NAME_LIMIT = 80
_HIDDEN = "address hidden"
_PRIVATE = re.compile(
    r"://|\bwww\.|[^\s@]@[\w-]+\.[\w.-]*[A-Za-z]"       # URL, user@host
    r"|\blocalhost\b|\.(?:local|lan|internal)\b"
    r"|\d{1,3}(?:\.\d{1,3}){3}|::|(?:[0-9a-f]{1,4}:){3}"  # IPv4, IPv6
    r"|[\w-]\.[a-z]{2,}:\d{2,5}(?!\w)"                  # host.name:port
    r"|[\w-]:(?:\d{2,5}/|\d{5}(?!\w))"                  # host:port/; `qwen3:8b` is a tag
    r"|%[0-9a-f]{2}"                                    # could encode any of these
    r"|(?:^|[\\/])(?:users|home)[\\/]+[^\\/]*[\\/\s]*$"  # ends at a home folder
    r"|(?<![^\W_])sk-\w|(?:key|token|secret|password)\s*=", re.IGNORECASE)
_FILE_PATH = re.compile(
    r"^[.~]|\\|^arn:|(?:^|[^\w.\-/])~?/(?=\S)|(?:^|\W)[a-z]:/|(?:^|[/\s])(?:users|home)/",
    re.IGNORECASE)
_HOST_PREFIX = re.compile(r"^(?:[\w-]+(?:\.[\w-]+)*\.[A-Za-z]{2,}/)+")
# Characters that GitHub Markdown or HTML would act on. `_` acts only at the
# edge of a word and `@` only at its start, so both stay inside a name.
_MARKUP = re.compile(r"[*`<>|~&\\#$^]|(?<![^\W_])_+|_+(?![^\W_])|(?<!\w)@")
# A gateway puts its own prefixes before the name; a local model can contain it.
_CLAUDE = re.compile(r"(?:.*/)?(?:[a-z-]+\.)?(?:anthropic\.|databricks-)?claude-", re.IGNORECASE)
_CUSTOM_PROVIDERS = tuple(f"CLAUDE_CODE_USE_{name}" for name in (
    "BEDROCK", "VERTEX", "FOUNDRY", "MANTLE", "ANTHROPIC_AWS", "ANTHROPIC_GOOGLE_CLOUD",
    "GATEWAY"))


def observe_model(verdict: dict, env: Mapping[str, str] = os.environ,
                  verdicts: Iterable[dict] = ()) -> dict:
    """The model that the log of this well-formed review verdict names:
    `status` is confirmed, other or unconfirmed, `names` are the cleaned model
    names, and `reason` says why an unconfirmed one is. `verdicts` are all of
    this review round: a log confirms one reviewer per lens, not each that copies it."""
    if "external_review" in verdict:  # another tool ran it, and leaves no log here
        return _observation([], "no-log")
    fitting = [(agent, names) for agent, names in _session_logs(env, verdict) if names]
    agents = {agent for agent, _names in fitting}
    reviewer = str(verdict.get("reviewer")).strip()
    # The logs that each reviewer who states a verdict of this lens in them names.
    cited = {reviewer: _cited(reviewer, agents)}
    for other in verdicts:
        name = str(other.get("reviewer")).strip()
        if (name not in cited and other.get("lens") == verdict.get("lens")
                and "external_review" not in other
                and any(agent in agents for agent, _names in _session_logs(env, other))):
            cited[name] = _cited(name, agents)
    own = {name: logs for name, logs in cited.items() if logs and not any(
        logs & others for rival, others in cited.items() if rival != name)}
    candidates = [names for agent, names in fitting if agent in own.get(reviewer, agents)]
    shared = reviewer not in own and (
        len(cited) - len(own) > len(agents) - sum(map(len, own.values())))
    if not candidates:
        return _observation([], "no-log")
    names = list(dict.fromkeys(name for found in candidates for name in found))
    if shared:
        return _observation(names, "shared-log")
    if any(set(found) != set(names) for found in candidates):
        return _observation(names, "ambiguous-log")
    if all(map(_is_claude, names)) and not _connects_directly(env):
        return _observation(names, "custom-connection")
    return _observation(names, None)


def model_line(verdict: dict) -> str:
    """The label of a recorded verdict, from its own fields and `model_check`."""
    seen = verdict["model_check"]
    names, reason = ", ".join(seen["names"]), seen["reason"]
    claimed = (f"reported as {_clean(verdict.get('vendor'))} {_clean(verdict.get('model'))}, "
               "not checked")
    if seen["status"] == "confirmed":
        result = f"confirmed Claude ({names})"
    elif seen["status"] == "other":
        mixed = " for every reply" if any(map(_is_claude, seen["names"])) else ""
        result = f"not Claude{mixed} ({names})"
    elif reason == "custom-connection":
        result = (f"unconfirmed: the log says {names}, but requests went through a custom "
                  "connection, which can change the model without changing the name")
    elif reason == "shared-log":
        result = (f"unconfirmed: fewer execution logs ({names}) than reviews fit, so none "
                  f"can be matched to this review; {claimed}")
    elif reason == "ambiguous-log":
        result = ("unconfirmed: several execution logs fit this review and name different "
                  f"models ({names}); {claimed}")
    else:
        result = f"unconfirmed: no execution log of this review was found; {claimed}"
    return f"Reviewer model: {_clean(verdict.get('reviewer'))} — {result}"


def model_check_failure(value: object) -> str | None:
    """Why a recorded observation is not one that `observe_model` returns."""
    if not isinstance(value, dict) or set(value) != {"status", "names", "reason"}:
        return "must hold exactly status, names and reason"
    names, reason = value["names"], value["reason"]
    if not isinstance(names, list) or any(
            not isinstance(name, str) or name != _clean(name) for name in names):
        return "has a model name that is not cleaned for publication"
    claude = [_is_claude(name) for name in names]
    consistent = len(set(names)) == len(names) and (
        bool(names) if reason is None else
        not names if reason == "no-log" else
        bool(names) if reason == "shared-log" else
        bool(names) and all(claude) if reason == "custom-connection" else
        len(names) > 1 if reason == "ambiguous-log" else False)
    if not consistent or value["status"] != _observation(names, reason)["status"]:
        return "has a status, names and reason that do not fit together"
    return None


def published_name(value: object) -> object:
    """A claimed vendor or model as a public record may hold it. A blank or
    non-text value is returned unchanged, for its own check to refuse."""
    return _clean(value) if isinstance(value, str) and value.strip() else value


def private_name_failure(value: object) -> str | None:
    """Why a reviewer or agent id, which records keep as written, is refused."""
    text = _printable(str(value or ""))
    if not _PRIVATE.search(text) and not _FILE_PATH.search(text):
        return None
    return ("has an id that holds an address, a key or a file path, which would reach a public "
            "record; use a short name such as `code-reviewer-1` everywhere instead")


def _observation(names: list[str], reason: str | None) -> dict:
    status = ("unconfirmed" if reason else
              "confirmed" if all(map(_is_claude, names)) else "other")
    return {"status": status, "names": names, "reason": reason}


def model_family(name: str) -> str | None:
    """The vendor family of a model name, gateway prefixes of Claude included."""
    from external_review import provider_family

    return "anthropic" if _CLAUDE.match(name) else provider_family(name)


def _is_claude(name: str) -> bool:
    return model_family(name) == "anthropic"


def _cited(reviewer: str, agents: Iterable[str]) -> set[str]:
    return {agent for agent in agents
            if re.search(rf"(?<![A-Za-z0-9]){re.escape(agent)}(?![A-Za-z0-9])", reviewer)}


def _connects_directly(env: Mapping[str, str]) -> bool:
    """Whether requests go straight to Anthropic, so that a Claude name in the
    log is Claude. Ceiling: only environment variables are read, so a gateway
    configured elsewhere, such as by organisation sign-in, shows as direct.
    They hold the connection of the current session start: after a resume on
    another connection, earlier reviews are judged by the new one.
    Claude Code would have to log the connection it used to close that gap."""
    if env.get("ANTHROPIC_UNIX_SOCKET") or any(
            env.get(name, "").strip().lower() not in ("", "0", "false")
            for name in _CUSTOM_PROVIDERS):
        return False
    address = env.get("ANTHROPIC_BASE_URL", "").strip()
    try:
        parts = urlsplit(address)
        return not address or (
            parts.scheme == "https" and parts.netloc.lower() in
            ("api.anthropic.com", "api.anthropic.com:443"))
    except ValueError:
        return False


def _session_logs(env: Mapping[str, str], verdict: dict) -> Iterator[tuple[str, list[str]]]:
    """The agent id and model names of each log in this session that states
    the verdict."""
    session = env.get("CLAUDE_CODE_SESSION_ID", "")
    config = env.get("CLAUDE_CONFIG_DIR") or (
        env.get("HOME") and os.path.join(env["HOME"], ".claude"))
    if not config or not re.fullmatch(r"[\w-]+", session):
        return
    try:
        logs = sorted(Path(config).glob(f"projects/*/{session}/subagents/**/agent-*.jsonl"))
    except OSError:
        return
    for log in logs:
        names: dict[str, None] = {}
        stated = False
        try:
            with log.open(encoding="utf-8", errors="replace") as lines:
                for model, texts in _replies(lines):
                    names[_clean(model)] = None
                    stated = stated or any(_states(text, verdict) for text in texts)
        except OSError:
            continue
        if stated:
            yield log.stem.removeprefix("agent-"), list(names)


def _replies(lines: Iterator[str]) -> Iterator[tuple[str, list[str]]]:
    """Each reply's model and the texts in which a reviewer can return its
    verdict. Tool output, prompts and other tool calls may only quote one."""
    for line in lines:
        try:
            record = json.loads(line)
        except (ValueError, RecursionError):
            continue
        message = record.get("message") if isinstance(record, dict) else None
        if not isinstance(message, dict) or record.get("type") != "assistant":
            continue
        model, content = message.get("model"), message.get("content")
        if not isinstance(model, str) or model == "<synthetic>":
            continue
        texts = []
        for block in content if isinstance(content, list) else []:
            if not isinstance(block, dict):
                continue
            if block.get("type") == "text":
                texts.append(block.get("text"))
            elif block.get("type") == "tool_use" and block.get("name") == "SubagentHandback":
                handed = block.get("input")
                texts.append(handed.get("message") if isinstance(handed, dict) else None)
        yield model, [text for text in texts if isinstance(text, str)]


def _states(text: str, verdict: dict) -> bool:
    """Whether a reply's text states this verdict's content. Reviewers fence,
    indent, wrap and quote their YAML differently and it may not even parse,
    so values are compared without whitespace, quotes and escapes."""
    for key in ("verdict", "lens", "reviewed_sha", "review_target_sha"):
        value = re.escape(str(verdict.get(key)))
        if not re.search(rf"^[\s>-]*[\"']?{key}[\"']?\s*:\s*[\"']?{value}[\"']?\s*,?\s*(?:#.*)?$",
                         text, re.MULTILINE):
            return False
    findings = verdict["findings"]
    # Another review's log can hold all of these findings and more.
    if len(re.findall(r"(?:^|[-{,])\s*[\"']?severity[\"']?\s*:", text, re.MULTILINE)) != len(
            findings):
        return False
    squeezed = _squeeze(text)
    # The lookahead keeps PASS apart from PASS_WITH_NOTES and from a rationale
    # that the verdict does not state.
    return (all(re.search(re.escape(_squeeze(f"{dimension}:{score}")) + "(?![_—])", squeezed)
                for dimension, score in verdict["dimension_scores"].items()) and
            all(_squeeze(finding[key]) in squeezed
                for finding in findings for key in ("anchor", "text", "fix")))


def _squeeze(text: str) -> str:
    return re.sub(r"\\[nt]|[\s\"'\\]", "", text)


def _clean(value: object) -> str:
    """A model or reviewer text that shows as written on one line of Markdown,
    is hidden whole where `_PRIVATE` matches, and holds no folder of a file
    path. A bare `gpu-box:8080` stays, since it reads like a tag. Cleaning a
    cleaned text changes nothing, which is how a recorded name is checked."""
    text, previous = str(value or ""), None
    while text != previous:
        previous, text = text, _clean_once(text)
    return text or "unnamed"


def _printable(text: str) -> str:
    return "".join(" " if char.isspace() else char for char in text
                   if char.isspace() or unicodedata.category(char)[0] != "C")


def _clean_once(text: str) -> str:
    text = _printable(text)
    if _PRIVATE.search(text):
        return _HIDDEN
    if _FILE_PATH.search(text):
        text = re.split(r"[\\/]", text.rstrip("\\/ "))[-1]
    text = _MARKUP.sub(" ", _HOST_PREFIX.sub("", text))
    # A dash would read as this line's own separator, `](` and `][` as a link.
    text = re.sub(r"\](?=[(\[])", "] ", text.replace("—", "-"))
    text = " ".join(text.split())
    return text if len(text) <= _NAME_LIMIT else text[:_NAME_LIMIT - 3].rstrip("_ ") + "..."
