# concern: a connection that closes early must not yield a verified document.
from http.client import HTTPResponse
from io import BytesIO
from types import SimpleNamespace

from test_reader import connection, invoke


def test_reader_truncated_rejects(connection, capsys):
    """A valid UTF-8 prefix cannot stand in for the complete source."""
    wire = BytesIO(b"HTTP/1.1 200 OK\r\nContent-Type: text/plain\r\n"
                   b"Content-Length: 28\r\n\r\ndocument")
    response = HTTPResponse(SimpleNamespace(makefile=lambda *args: wire))
    response.begin()
    connection.return_value.getresponse.return_value = response
    result = invoke(capsys, "--read", "pptx", code=1)
    assert result["error"] and "text" not in result
