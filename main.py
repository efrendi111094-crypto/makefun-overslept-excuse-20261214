#!/usr/bin/env python3
"""An oversleeping excuse involving bribery of household electronics.

Writes one original line, at most 120 characters, to entry.txt in
the output directory. No randomness, no network, no input files.
"""

import os
import sys

LINE = (
    "Sorry I overslept — my alarm rang, I negotiated in my sleep, "
    "and the snooze button took a bribe: 'five more minutes.'"
)
CAP = 120


def emit(text: str) -> int:
    if not 1 <= len(text) <= CAP:
        print(f"line length {len(text)} breaks the 1-{CAP} rule", file=sys.stderr)
        return 1
    folder = os.getenv("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    destination = os.path.join(folder, "entry.txt")
    with open(destination, "w", encoding="utf-8") as stream:
        stream.write(text + "\n")
    print(f"entry.txt: {len(text)} characters, {len(text.split())} words")
    return 0


if __name__ == "__main__":
    raise SystemExit(emit(LINE))
