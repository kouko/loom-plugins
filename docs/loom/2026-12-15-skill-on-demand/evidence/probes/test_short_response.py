# concern: a connection that closes early must not yield a verified document.
import sys
from http.client import HTTPResponse
from io import BytesIO
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parents[5] / "loom-workflow/tests/skill-on-demand"))
from test_reader import connection, invoke
sys.path.pop(0)


def test_reader_truncated_rejects(connection, capsys):
    """A valid UTF-8 prefix cannot stand in for the complete source."""
    wire = BytesIO(b"HTTP/1.1 200 OK\r\nContent-Type: text/plain\r\n"
                   b"Content-Length: 28\r\n\r\ndocument")
    response = HTTPResponse(SimpleNamespace(makefile=lambda *args: wire))
    response.begin()
    connection.return_value.getresponse.return_value = response
    result = invoke(capsys, "--read", "pptx", code=1)
    assert result["error"] and "text" not in result
