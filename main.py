#!/usr/bin/env python3
"""Toddler's One-Line Negotiation entry for make.fun.

Writes one funny line, at most 120 characters, that a toddler says
while negotiating bedtime and one more story with a parent.
The mechanism is a toddler loophole: bedtime was tied to darkness,
but the dino nightlight made the room not dark, so the toddler
claims a win and asks for one more story. The punchline lands last.

Standard library only. Deterministic. No network access.
"""

import os
import sys

LINE = (
    "Mama, you said bedtime when it's dark, but my dino nightlight "
    "made it not dark, so I win one more story."
)


def main() -> int:
    out_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
