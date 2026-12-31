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
import json
import os
import re
import unicodedata


_NAME_LIMIT = 80
_HIDDEN = "address hidden"
# No name may hold these, a reviewer or agent id included: a URL, a user@host
# (`@q4_k_m` is a tag), or a key, known by its prefix, its label or its length.
_SECRET = re.compile(
    r"(?i)://|[^\s@]@(?!((i?q|b?f)?\d\w*|latest|default)(?![\w.-]))[\w-]"
    r"|(?<![^\W_])((sk[-_]|gh[a-z]_|akia|aiza)\w|bearer\s+\S"
    r"|((api)?key|token|secret|password)[\"']?\s*[:=]|(?=[a-z]*\d)[a-z0-9]{20}|[a-z0-9]{30})")
_HOME = re.compile(r"(?i)(?<![\w.-])([a-z]:|/mnt/\w)?[\\/](users|home)[\\/]+\w")
_HOME_END = re.compile(r"(?i)(^|[\\/])(users|home)[\\/]+[^\\/]*[\\/\s]*$")
_FILE_PATH = re.compile(
    r"(?i)^[.~]|\\|^arn:|(^|[^\w.\-/])~?/(?=\S)|(^|\W)[a-z]:/|(^|[/\s])(users|home)/")
_HOST_PREFIX = re.compile(r"^([\w-]+(\.[\w-]+)*\.[A-Za-z]{2,}/)+")
_WEIGHTS = r"(?i:gguf|safetensors|bin|mlx|onnx)\b"  # the endings of a local model's file
# What no model name holds: a query or escape, an IP address, a port, a host.name.
_HOST = re.compile(
    r"(?i)[=?%]|::|([0-9a-f]{1,4}:){3}|\d{1,3}(\.\d{1,3}){3}|:\d{2,}(?!\w)|\blocalhost\b"
    r"|[\w-]\.(?!" + _WEIGHTS + r")[a-z]{2,}(?![\w-]|\.\w)")
# Characters that GitHub Markdown or HTML would act on. `_` acts only at the
# edge of a word and `@` only at its start, so both stay inside a name.
_MARKUP = re.compile(r"[*`<>|~&\\#$^]|(?<![^\W_])_+|_+(?![^\W_])|(?<!\w)@")
# The words that a gateway joins before a GPT or Gemini name.
_GATEWAY = re.compile(
    r"(?i)^((openai|google|azure|foundry|bedrock|vertex(_ai)?|databricks|snowflake|openrouter"
    r"|litellm|github|copilot|global|us|eu|apac)[:._-]+)+")
_CLAUDE_WORD = re.compile(r"(?i)claude|anthropic|(^|/)(opus|sonnet|haiku)")
_PLAIN_CLAUDE = re.compile(r"claude-(?!.*\." + _WEIGHTS + r")[\w.-]+(?:\[1m\])?")
_FAMILY_WORD = {"anthropic": "claude", "google": "gemini", "openai": "gpt"}
_CUSTOM_PROVIDERS = tuple(f"CLAUDE_CODE_USE_{name}" for name in (
    "BEDROCK", "VERTEX", "FOUNDRY", "MANTLE", "ANTHROPIC_AWS", "ANTHROPIC_GOOGLE_CLOUD",
    "GATEWAY"))


def observe_model(verdict: dict, env: Mapping[str, str] = os.environ,
                  verdicts: Iterable[dict] = ()) -> dict:
    """The model that the log of this well-formed review verdict names:
    `status` is confirmed, other or unconfirmed, `names` are the cleaned model
    names, and `reason` says why an unconfirmed one is. `verdicts` are all of
    this review round, in which one log backs one reviewer, whatever its lenses."""
    # Another tool runs an outside review, and leaves no log here.
    logs = {} if "external_review" in verdict else dict(_session_logs(env, verdict))
    if not logs:
        return _observation([], "no-log")
    reviewer = str(verdict.get("reviewer")).strip()
    others = [(name, logs.keys() & dict(_session_logs(env, row))) for row in verdicts
              if "external_review" not in row
              and (name := str(row.get("reviewer")).strip()) != reviewer]
    owners = {agent: name for name, found in others for agent in _cited(name, found)}
    rivals = {name for name, found in others if found} - set(owners.values())
    own = _cited(reviewer, logs)
    free = (own or logs.keys()) - owners.keys()
    shared = not free or (not own and len(rivals) >= len(free))
    candidates = [logs[agent] for agent in (logs if shared else free)]
    names = list(dict.fromkeys(name for found in candidates for name in found))
    if shared:
        return _observation(names, "shared-log")
    if any(set(found) != set(names) for found in candidates):
        return _observation(names, "ambiguous-log")
    # Only the plain name on a direct connection is known to be Claude.
    if all(map(_is_claude, names)) and not (
            _connects_directly(env) and all(map(_PLAIN_CLAUDE.fullmatch, names))):
        return _observation(names, "custom-connection")
    return _observation(names, None)


def model_line(verdict: dict) -> str:
    """The label of a recorded verdict, from its own fields and `model_check`."""
    seen = verdict["model_check"]
    names, reason = ", ".join(seen["names"]), seen["reason"]
    claimed = (f"reported as {_clean(verdict.get('vendor'))} {_clean(verdict.get('model'))}, "
               "not checked")
    mixed = " for every reply" if any(map(_is_claude, seen["names"])) else ""
    result = {
        None: (f"confirmed Claude ({names})" if seen["status"] == "confirmed" else
               f"not Claude{mixed} ({names})"),
        "custom-connection": (
            f"unconfirmed: the log says {names}, but requests went through a custom "
            "connection, which can change the model without changing the name"),
        "shared-log": (f"unconfirmed: fewer execution logs ({names}) than reviews fit, so none "
                       f"can be matched to this review; {claimed}"),
        "ambiguous-log": ("unconfirmed: several execution logs fit this review and name different "
                          f"models ({names}); {claimed}"),
        "no-log": f"unconfirmed: no execution log that matches this review was found; {claimed}",
    }[reason]
    reviewer = verdict.get("reviewer")  # an id, whose path or colons are no address
    shown = _clean(reviewer) if private_name_failure(reviewer) else _on_one_line(str(reviewer))
    return f"Reviewer model: {shown} — {result}"


def model_check_failure(value: object) -> str | None:
    """Why a recorded observation is not one that `observe_model` returns."""
    if not isinstance(value, dict) or set(value) != {"status", "names", "reason"}:
        return "must hold exactly status, names and reason"
    names, reason = value["names"], value["reason"]
    if not isinstance(names, list) or any(
            not isinstance(name, str) or name != _clean(name) for name in names):
        return "has a model name that is not cleaned for publication"
    claude = all(map(_is_claude, names))
    fits = len(set(names)) == len(names) and bool(names) == (reason != "no-log") and (
        not claude or all(map(_PLAIN_CLAUDE.fullmatch, names)) if reason is None else
        claude if reason == "custom-connection" else
        len(names) > 1 if reason == "ambiguous-log" else reason in ("no-log", "shared-log"))
    if not fits or value["status"] != _observation(names, reason)["status"]:
        return "has a status, names and reason that do not fit together"
    return None


def published_name(value: object) -> object:
    """A claimed vendor or model as a public record may hold it. A blank or
    non-text value is returned unchanged, for its own check to refuse."""
    return _clean(value) if isinstance(value, str) and value.strip() else value


def private_name_failure(value: object) -> str | None:
    """Why a reviewer or agent id, which records keep as written, is refused."""
    text = _printable(str(value or ""))
    if not _SECRET.search(text) and not _HOME.search(text):
        return None
    return ("has an id that holds an address, a key or a home folder, which would reach a public "
            "record; use a short name such as `code-reviewer-1` everywhere instead")


def _observation(names: list[str], reason: str | None) -> dict:
    status = ("unconfirmed" if reason else
              "confirmed" if all(map(_is_claude, names)) else "other")
    return {"status": status, "names": names, "reason": reason}


def model_family(name: str) -> str | None:
    """The vendor family of a model name. One that mentions Claude, Anthropic or
    a Claude tier counts as Anthropic, so that it is never called "not Claude";
    the folders of a file path do not count. Otherwise a prefix only says who
    serves the model, so `openai/qwen3` is no OpenAI model."""
    from external_review import provider_family

    name = _printable(name)
    last = re.split(r"[\\/]", name.rstrip("\\/ "))[-1].strip()
    if _CLAUDE_WORD.search(last if _FILE_PATH.search(name) else name):
        return "anthropic"
    return provider_family(_GATEWAY.sub("", last))


def _recorded(logged: str) -> str:
    """The cleaned form of a logged model name. It keeps the vendor family, so
    that hiding an address never makes the name another vendor's, and does not
    show a Claude name as plain when it was not."""
    name, family = _clean(logged), model_family(logged)
    kept = family in (None, model_family(name)) and (
        name == logged or not _PLAIN_CLAUDE.fullmatch(name))
    return name if kept else f"{_FAMILY_WORD[family]}-[{_HIDDEN}]"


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
    custom = env.get("ANTHROPIC_UNIX_SOCKET") or any(
        env.get(name, "").strip().lower() not in ("", "0", "false") for name in _CUSTOM_PROVIDERS)
    return not custom and re.fullmatch(r"(?i)(https://api\.anthropic\.com(:443)?(/.*)?)?",
                                       env.get("ANTHROPIC_BASE_URL", "").strip()) is not None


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
                    names[_recorded(model)] = None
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
            key = "text"
            if block.get("type") == "tool_use" and block.get("name") == "SubagentHandback":
                block, key = block.get("input"), "message"
            elif block.get("type") != "text":
                continue
            if isinstance(block, dict) and isinstance(block.get(key), str):
                texts.append(block[key])
        yield model, texts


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
    """A vendor or model text that shows as written on one line of Markdown, is
    hidden whole where it holds an address or a key, and is cut to its last part
    where it is a file path. Cleaning a cleaned text changes nothing, which is
    how a recorded name is checked. Ceiling: a computer name without dots or
    port, or a short key of an unknown kind, reads like a model name and shows,
    and a model name that looks like a host name, such as `Z.ai`, is hidden;
    only a list of allowed model names would close that."""
    text, previous = str(value or ""), None
    while text != previous:
        previous, text = text, _printable(text)
        if _SECRET.search(text) or _HOME_END.search(text):
            return _HIDDEN
        if _FILE_PATH.search(text):
            text = re.split(r"[\\/]", text.rstrip("\\/ "))[-1]
        text = _HOST_PREFIX.sub("", text)
        if _HOST.search(text):
            return _HIDDEN
        text = _on_one_line(text)
    return text or "unnamed"


def _printable(text: str) -> str:
    return "".join(" " if char.isspace() else char for char in text
                   if char.isspace() or unicodedata.category(char)[0] != "C")


def _on_one_line(text: str) -> str:
    text = _MARKUP.sub(" ", _printable(text))
    # A dash would read as this line's own separator, `](` and `][` as a link.
    text = " ".join(re.sub(r"\](?=[(\[])", "] ", text.replace("—", "-")).split())
    return text if len(text) <= _NAME_LIMIT else text[:_NAME_LIMIT - 3].rstrip("_ ") + "..."
