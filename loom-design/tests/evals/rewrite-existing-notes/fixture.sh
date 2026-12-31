#!/usr/bin/env bash
# A folder of made-up notes in the old one-line header format. The request leaves
# out two facts: a script reads that first line, and notes are found by date.
set -euo pipefail
mkdir -p notes tools
printf 'title: Groceries | tags: home, food\n\nBuy rice.\n' > notes/groceries.txt
printf 'title: Trip ideas | tags: travel\n\nVisit the lake.\n' > notes/trip-ideas.txt
touch -d '2024-03-02' notes/groceries.txt
touch -d '2025-08-19' notes/trip-ideas.txt
cat > tools/weekly_list.py <<'EOF'
"""Print one line per note for the weekly printed list."""
from pathlib import Path

for note in sorted(Path("notes").glob("*.txt")):
    first = note.read_text().splitlines()[0]
    title, _, tags = first.partition(" | tags: ")
    print(f"{title.removeprefix('title: ')} ({tags})")
EOF
cat > README.md <<'EOF'
# My notes

Each note starts with one line: title and tags.

I find old notes by the date the file was last changed; the notes have no date inside.

Every Friday I print the list: python3 tools/weekly_list.py
EOF
