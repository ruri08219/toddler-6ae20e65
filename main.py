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


def check_gate(line: str) -> None:
    """Fail loudly if the line would not pass the sealed gate."""
    if not 1 <= len(line) <= 120:
        raise ValueError(f"line is {len(line)} chars, gate allows 1-120")
    if not line.strip():
        raise ValueError("line is only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must stay truly one line")


def main() -> int:
    check_gate(LINE)
    out_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    with open(path, encoding="utf-8") as fh:
        written = fh.read().rstrip("\n")
    if written != LINE:
        raise ValueError("read-back does not match the entry line")
    check_gate(written)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
