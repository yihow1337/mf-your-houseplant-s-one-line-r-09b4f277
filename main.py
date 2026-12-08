#!/usr/bin/env python3
"""Write the houseplant's one-line performance review of its caretaker.

The line itself lives in entry.txt beside this script, so the writing can be
read and edited without touching the program. Every run writes the same bytes:
the line is stripped of surrounding whitespace and emitted with no newline,
which keeps the artifact as small as the gate allows.
"""

import os
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
MAX_CHARS = 199


def review():
    """Return the review as one line, free of surrounding whitespace."""
    with open(SOURCE, encoding="utf-8") as fh:
        return " ".join(fh.read().split())


def main():
    line = review()
    if not line or len(line) > MAX_CHARS:
        sys.exit("entry.txt must hold 1 to %d characters of text" % MAX_CHARS)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
