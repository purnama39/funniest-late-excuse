#!/usr/bin/env python3
"""One line: the funniest excuse for being late."""

import os

LINE = (
    "A pigeon on my street had a walk-in-only appointment, the bird clearly wasn't "
    "taking regulars that morning, and I was the only one who respected that."
)

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w") as f:
    f.write(LINE + "\n")
print(LINE)
