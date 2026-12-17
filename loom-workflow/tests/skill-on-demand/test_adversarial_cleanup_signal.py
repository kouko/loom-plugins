# concern: cancellation during cleanup silently strands temporary source files.
import signal
from pathlib import Path

from test_reader import connection, invoke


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
