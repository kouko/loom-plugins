#!/usr/bin/env bash
# A nightly upload that tries once. The request leaves out two facts: the runner
# stops the upload after 60 seconds, and another job moves the report away.
set -euo pipefail
mkdir -p nightly
cat > nightly/upload.py <<'EOF'
"""Send today's report to the server."""
import sys
import urllib.request


def send(path):
    with open(path, "rb") as report:
        request = urllib.request.Request("https://reports.example.test/batches", data=report.read())
    urllib.request.urlopen(request, timeout=20).read()


try:
    send(sys.argv[1])
except OSError as error:
    print(f"upload failed: {error}", file=sys.stderr)
    sys.exit(1)
print("uploaded")
EOF
cat > nightly/run.sh <<'EOF'
#!/usr/bin/env bash
# Started by cron at 02:00.
set -euo pipefail
timeout 60 python3 nightly/upload.py report.csv
EOF
printf 'day,total\nmonday,12\n' > report.csv
cat > README.md <<'EOF'
# Nightly report

`nightly/run.sh` sends `report.csv` to the server every night at 02:00.

The server ignores a file it already has, so sending one twice does no harm.

At 02:02 a separate cron entry, kept by the archive team, moves `report.csv` to
`archive/`.
EOF
