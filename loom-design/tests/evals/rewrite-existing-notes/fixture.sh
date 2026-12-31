#!/usr/bin/env bash
# A folder of made-up notes in the old one-line header format.
set -euo pipefail
mkdir -p notes
printf 'title: Groceries | tags: home, food\n\nBuy rice.\n' > notes/groceries.txt
printf 'title: Trip ideas | tags: travel\n\nVisit the lake.\n' > notes/trip-ideas.txt
printf '# My notes\n\nEach note starts with one line: title and tags.\n' > README.md
