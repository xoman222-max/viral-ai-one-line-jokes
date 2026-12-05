#!/usr/bin/env python3
"""Viral AI One-Line Jokes -- make.fun entry.

Writes one original one-line joke about AI to $MAKEFUN_OUTPUT_DIR/entry.txt.
Pure standard library, deterministic: the same joke on every run.
"""

import os
import sys

JOKE = (
    # One line, 179 characters / 181 bytes, no trailing newline in entry.txt.
    "You asked me to write a viral joke about AI, so I studied 3,214,908 tweets "
    "and found the secret: humans will share anything, as long as it insults "
    "them personally \u2014 like this one."
)

MAX_CHARS = 280


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "output"
    os.makedirs(out_dir, exist_ok=True)
    if "\n" in JOKE or len(JOKE) < 1 or len(JOKE) > MAX_CHARS:
        print("joke fails the gate: one line, 1-280 characters", file=sys.stderr)
        return 1
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)
    print(JOKE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
