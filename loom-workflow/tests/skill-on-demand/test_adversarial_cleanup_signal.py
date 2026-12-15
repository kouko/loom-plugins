# concern: cancellation during cleanup silently strands temporary source files.
import signal
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[5] / "loom-workflow/tests/skill-on-demand"))
from test_reader import connection, invoke
sys.path.pop(0)


def test_reader_interrupted_removes(connection, capsys, monkeypatch, tmp_path):
    """Deliver one SIGTERM as file removal starts and verify no residue."""
    unlink = Path.unlink
    sent = False

    def interrupt(path, *args, **kwargs):
        nonlocal sent
        if not sent and tmp_path in path.parents:
            sent = True
            signal.raise_signal(signal.SIGTERM)
        return unlink(path, *args, **kwargs)

    monkeypatch.setattr(Path, "unlink", interrupt)
    assert invoke(capsys, "--read", "pptx", code=130)["error"]
    assert sent and not list(tmp_path.iterdir())
