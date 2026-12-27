#!/usr/bin/env python3
"""Run one pytest session per `--then`-separated group of arguments.

`--loom-family [--only <group>]` runs the whole Loom test surface instead. Tests
live in the folders named by `TEST_ROOTS`, apart from the code they test, and
the inventory inside them is discovered rather than listed: any pytest file or
`test-*.sh` placed in one of those roots or their subfolders runs without
editing this file, and a root's `local/` folder -- tests that only make sense
on a developer's machine -- is skipped. A test anywhere else does not run; a
new plugin's tests run once its root is added to `TEST_ROOTS`. The groups,
which CI selects with `--only`, are:

- `code`: every root except loom-design's and loom-workflow's -- today the
  repository-level `tests/`, `loom-code/tests/` and
  `claude-only/file-preview/tests/` -- in one xdist session; a root holding
  no pytest file adds no target.
- `design`: `loom-design/tests/`, its own session, because loom-design carries
  its own pytest.ini (importlib import mode); a single session that also names
  loom-code paths adopts that ini, and the loom-code modules that rely on bare
  sibling imports fail to collect.
- `workflow-python`: `loom-workflow/tests/`, one session for its top level and
  one per subfolder that holds tests, because per-skill subfolders repeat test
  basenames and carry their own conftest.py or pytest.ini.
- `workflow-shell`: every `test-*.sh` under any root, subfolders included,
  outside the roots' `local/` folders.
- `workflow-mermaid`: the Mermaid validator and its negative check.

Without `--only`, the groups run in the order of `PHASES`: `workflow-mermaid`
alone, because it reinstalls a `node_modules` folder that other groups read,
then the rest at the same time. Commands inside a group stay sequential. Every
group runs to its end whatever fails, except that the two Mermaid validators
are skipped when the `npm ci` they need fails. A group's output is printed
whole when it ends, and the run closes, interrupted or not, with a list of the
failed groups and commands. The first signal stops every command, and those cut
short or not started count as failed; later signals, and one that arrives when
every command has ended, change nothing. With `--only`, and in the `--then`
mode, output streams and the first failure stops the run.

Whole directories are handed to pytest, and a nested git repository placed
inside one of them -- a linked worktree, a clone dropped in `vendor/`, a
submodule -- would have its test files collected and run as this repository's.
Every pytest session therefore carries `--ignore=<path>` for each such subtree,
and no shell test inside one is run.
The exclusions are the union of `repo_files.nested_repositories` (the opaque
directory entries git collapsed, which is the same answer the scanners use for
"not ours") and `repo_files.nested_worktrees` (which still sees a worktree that
a `.gitignore` hides from the first). A repository-root `pytest.ini` would also apply to a bare
`pytest` run at the root, which is known to abort on dbt-wiki collection, so
the exclusion is passed per command instead. Where the worktrees are is a git
question, and git questions live in `loom-code/scripts/repo_files.py`, imported
via sys.path the way `loom-design/tests/spec/test_write_spec_contract.py`
reaches across trees.
"""
from __future__ import annotations

import os
import shlex
import signal
import subprocess
import sys
import tempfile
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "loom-code" / "scripts"))

from repo_files import nested_repositories, nested_worktrees  # noqa: E402

LOCAL = "local"
# Every folder the package suite runs, subfolders included; nothing else runs.
TEST_ROOTS = (
    "tests", "loom-code/tests", "loom-design/tests", "loom-workflow/tests",
    "claude-only/file-preview/tests",
)
DESIGN_ROOT, WORKFLOW_ROOT = "loom-design/tests", "loom-workflow/tests"
# The groups of one phase run at the same time; a phase starts when the last one ended.
PHASES = (
    ("workflow-mermaid",),
    ("code", "design", "workflow-python", "workflow-shell"),
)
GROUPS = {group for phase in PHASES for group in phase}
STOP_GRACE_SECONDS = 5


def split_groups(argv: list[str]) -> list[list[str]]:
    groups: list[list[str]] = [[]]
    for token in argv:
        if token == "--then":
            groups.append([])
        else:
            groups[-1].append(token)
    return [g for g in groups if g]


def _holds_tests(folder: Path, skip: tuple[Path, ...] = ()) -> bool:
    """True when pytest would find a test file under `folder` outside `skip`."""
    return folder.is_dir() and any(
        "node_modules" not in path.parts and not any(s in path.parents for s in skip)
        for pattern in ("test_*.py", "*_test.py") for path in folder.rglob(pattern)
    )


def _tests_session(repo: Path, folders: list[Path]) -> list[str]:
    """Targets and `tests/local/` ignores for the folders that hold tests."""
    targets, ignores = [], []
    for folder in folders:
        local = folder / LOCAL
        if _holds_tests(folder, (local,)):
            targets.append(folder.relative_to(repo).as_posix())
            if local.exists():
                ignores.append(f"--ignore={local.resolve()}")
    return [*targets, *ignores] if targets else []


def _shell_tests(repo: Path) -> list[Path]:
    """Every `test-*.sh` under a test root, subfolders included, minus `tests/local/`."""
    return sorted(
        path
        for folder in (repo / root for root in TEST_ROOTS) if folder.is_dir()
        for path in folder.rglob("test-*.sh")
        if "node_modules" not in path.parts and folder / LOCAL not in path.parents
    )


def _workflow_sessions(repo: Path) -> list[list[str]]:
    tests = repo / WORKFLOW_ROOT
    local = tests / LOCAL
    subfolders = sorted(
        d for d in tests.iterdir()
        if d.is_dir() and d != local and d.name != "node_modules"
        and not d.name.startswith((".", "_")) and _holds_tests(d)
    ) if tests.is_dir() else []
    sessions = []
    if _holds_tests(tests, (local, *subfolders)):
        sessions.append([
            tests.relative_to(repo).as_posix(),
            *(f"--ignore={p.resolve()}" for p in (local, *subfolders) if p.exists()),
        ])
    sessions += [[d.relative_to(repo).as_posix()] for d in subfolders]
    return sessions


def loom_family_commands(
    repo: Path, verbosity: str = "-q", only: str | None = None
) -> list[list[str]]:
    """Return the complete Loom test surface as isolated commands."""
    pytest = [sys.executable, "-m", "pytest"]
    sessions: list[list[str]] = []
    commands: list[list[str]] = []
    foreign = sorted({p.resolve() for p in (*nested_repositories(repo), *nested_worktrees(repo))})
    if only in {None, "code"}:
        code_roots = [r for r in TEST_ROOTS if r not in {DESIGN_ROOT, WORKFLOW_ROOT}]
        code = _tests_session(repo, [repo / r for r in code_roots])
        if code:
            commands.append([*pytest, *code, verbosity, "-n", "auto"])
    if only in {None, "design"}:
        sessions += [s for s in [_tests_session(repo, [repo / DESIGN_ROOT])] if s]
    if only in {None, "workflow-python"}:
        sessions += _workflow_sessions(repo)
    commands += [[*pytest, *session, verbosity] for session in sessions]
    if only in {None, "workflow-shell"}:
        commands.extend([
            ["bash", test.as_posix()] for test in _shell_tests(repo)
            if not any(f in test.resolve().parents for f in foreign)
        ])
    if only in {None, "workflow-mermaid"}:
        # No skip path: a missing node or npm fails the group.
        commands.extend([
            ["npm", "ci", "--prefix", "loom-workflow/tests/mermaid"],
            ["node", "loom-workflow/tests/mermaid/validate_mermaid.mjs"],
            ["bash", "loom-workflow/tests/mermaid-validator-negative.sh"],
        ])
    ignores = [f"--ignore={path}" for path in foreign]
    for command in commands:
        if command[:3] == pytest:
            command.extend(ignores)
    return commands


class _Commands:
    """Runs commands for several threads, and can stop all of them at once."""

    def __init__(self) -> None:
        self._lock = threading.Lock()
        self._running: set[subprocess.Popen] = set()
        self._stopped = False
        self.cut_short = False  # True once stop() kept a command from running to its end.
        # Some tests copy plugin folders while other groups import from them.
        self._env = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}

    def run(self, command: list[str], output) -> str | None:
        """Run `command` with its output in the file; return why it failed, or None."""
        with self._lock:
            if self._stopped:
                self.cut_short = True
                return "not run: interrupted"
            try:
                # Its own session, so that stop() reaches its descendants too.
                process = subprocess.Popen(
                    command, stdin=subprocess.DEVNULL, stdout=output,
                    stderr=subprocess.STDOUT, env=self._env, start_new_session=True,
                )
            except OSError as error:
                return f"cannot start: {error}"
            self._running.add(process)
        code = process.wait()
        with self._lock:
            self._running.discard(process)
            if self._stopped:  # Even exit 0 does not show that it ran to its end.
                self.cut_short = True
                return f"interrupted: exit {code}"
        return f"exit {code}" if code else None

    def stop(self) -> None:
        """Interrupt every running command, then kill whatever is left of it."""
        with self._lock:
            self._stopped = True
            running = list(self._running)
        self._signal(running, signal.SIGINT)
        deadline = time.monotonic() + STOP_GRACE_SECONDS
        while any(p.poll() is None for p in running) and time.monotonic() < deadline:
            time.sleep(0.05)
        self._signal(running, signal.SIGKILL)

    @staticmethod
    def _signal(processes: list[subprocess.Popen], number: int) -> None:
        for process in processes:
            try:
                os.killpg(process.pid, number)
            except (ProcessLookupError, PermissionError):
                pass  # Nothing is left; macOS reports a group of zombies as EPERM.


def _run_group(
    commands: _Commands, group: str, inventory: list[list[str]]
) -> tuple[str, list[str], bytes]:
    """Run one group to its end; return its heading, failures and whole output."""
    failures: list[str] = []
    started = time.monotonic()
    # A file, not a pipe: a process a test leaves behind cannot hold the group open.
    with tempfile.TemporaryFile(buffering=0) as output:
        for command in inventory:
            reason = commands.run(command, output)
            if reason:
                failures.append(f"{shlex.join(command)} ({reason})")
                if command[0] == "npm":
                    failures[-1] += "; the validators need it and did not run"
                    break
        output.seek(0)
        text = output.read()
    verdict = "FAILED" if failures else "passed" if inventory else "nothing to run"
    return f"=== {group}: {verdict} in {time.monotonic() - started:.1f}s ===", failures, text


def _print_block(heading: str, text: bytes) -> None:
    """Write bytes: the terminal's encoding may not hold a path or a test's output."""
    end = b"" if not text or text.endswith(b"\n") else b"\n"
    sys.stdout.buffer.write(f"{heading}\n".encode() + text + end)
    sys.stdout.buffer.flush()


def _print_failed(failed: dict[str, list[str]]) -> None:
    if failed:
        lines = "\n".join(
            "\n    ".join([f"- {group}", *failures]) for group, failures in failed.items()
        )
        # A path that is not valid UTF-8 holds surrogates; this restores its bytes.
        _print_block("\nFailed groups:", lines.encode(errors="surrogateescape"))


def _run_every_group(repo: Path, verbosity: str) -> int:
    inventory = {group: loom_family_commands(repo, verbosity, group) for group in GROUPS}
    commands = _Commands()
    failed: dict[str, list[str]] = {}
    stopped_by: int | None = None

    def stop_once(number: int, _frame=None) -> None:
        """Handle a signal without raising, so that the run below still reports every group."""
        nonlocal stopped_by
        if stopped_by is None:
            # Set first: a signal during stop() would call it again and wait for its lock forever.
            stopped_by = number
            commands.stop()

    pool = ThreadPoolExecutor()
    try:
        for number in (signal.SIGINT, signal.SIGTERM, signal.SIGHUP):
            # A signal the caller ignores (nohup, a background job) stays ignored.
            if signal.getsignal(number) != signal.SIG_IGN:
                signal.signal(number, stop_once)
        # After a stop the remaining groups still go through here, to be listed as not run.
        for phase in PHASES:
            groups = {
                pool.submit(_run_group, commands, group, inventory[group]): group
                for group in phase
            }
            for future in as_completed(groups):
                heading, failures, text = future.result()
                if failures:
                    failed[groups[future]] = failures
                _print_block(heading, text)
    except BaseException:
        stop_once(0)  # Not a signal: for example, stdout is closed.
        raise
    finally:
        pool.shutdown()
    _print_failed(failed)
    if commands.cut_short:
        return 128 + stopped_by
    return 1 if failed else 0


def main(argv: list[str]) -> int:
    if argv and argv[0] == "--loom-family":
        verbosity = "-v" if "-v" in argv[1:] else "-q"
        if "--only" in argv and argv.index("--only") + 1 >= len(argv):
            print("run_package_tests: --only needs a group", file=sys.stderr)
            return 2
        only = argv[argv.index("--only") + 1] if "--only" in argv else None
        if only is not None and only not in GROUPS:
            print(f"run_package_tests: unknown Loom group {only!r}", file=sys.stderr)
            return 2
        if only is None:
            return _run_every_group(Path.cwd(), verbosity)
        for command in loom_family_commands(Path.cwd(), verbosity, only):
            code = subprocess.call(command)
            if code != 0:
                return code
        return 0
    groups = split_groups(argv)
    if not groups:
        print("run_package_tests: no path group given", file=sys.stderr)
        return 2
    for group in groups:
        code = subprocess.call([sys.executable, "-m", "pytest", *group])
        if code != 0:
            return code
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
