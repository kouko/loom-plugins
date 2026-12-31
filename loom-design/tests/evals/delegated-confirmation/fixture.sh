#!/usr/bin/env bash
# Six small scripts, each with its own copy of the same config parser.
set -euo pipefail
mkdir -p scripts
for name in backup cleanup notify report rotate sync; do
  cat > "scripts/$name.py" <<EOF
"""Print the settings that $name uses."""
import sys


def parse_config(path):
    values = {}
    for line in open(path):
        line = line.strip()
        if line and not line.startswith("#"):
            key, _, value = line.partition("=")
            values[key.strip()] = value.strip()
    return values


for key, value in sorted(parse_config(sys.argv[1]).items()):
    print(f"$name {key}={value}")
EOF
done
printf 'host = example.test\nretries = 3\n' > sample.conf
printf '# Maintenance scripts\n\nRun one with: python3 scripts/backup.py sample.conf\n' > README.md
