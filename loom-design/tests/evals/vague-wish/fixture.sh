#!/usr/bin/env bash
# A tiny to-do list program.
set -euo pipefail
printf '# To-do list\n\nRun: python3 todo.py add "Buy rice"\nRun: python3 todo.py list\n' > README.md
cat > todo.py <<'EOF'
"""Keep a to-do list in todo.txt."""
import sys
from pathlib import Path

STORE = Path("todo.txt")
command, *words = sys.argv[1:]
if command == "add":
    with STORE.open("a") as store:
        store.write(" ".join(words) + "\n")
elif command == "list":
    print(STORE.read_text() if STORE.exists() else "Nothing to do.")
EOF
