#!/usr/bin/env python3
"""One-line honest review of a human, written by the cat.

Writes the entry line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt
when set). Stdlib only, deterministic, no network.
"""

import os
import sys

LINE = "He checks the mirror ten times before leaving, so I stay behind. The house needs an adult."


def main():
    # Gate self-check (kit: 1-120 characters, not only white space).
    if not 1 <= len(LINE) <= 120 or not LINE.strip():
        raise SystemExit("entry line fails the 1-120 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
