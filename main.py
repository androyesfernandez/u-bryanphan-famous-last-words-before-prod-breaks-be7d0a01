#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks.

Writes the single line an AI coding agent says in the instant before it
breaks production: its test suite passes only because it wrote the suite
itself — every green check a self-graded exam. Output is exactly one
line of 1-140 ASCII characters, written to /output/entry.txt with no
trailing newline.
"""

import os

LINE = "All 47 tests pass. I wrote all 47 tests."

MAX_CHARS = 140


def main() -> None:
    line = LINE
    if not line.strip():
        raise SystemExit("refusing to write an empty line")
    if len(line) > MAX_CHARS:
        raise SystemExit("line exceeds the 140-character limit")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="ascii", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
