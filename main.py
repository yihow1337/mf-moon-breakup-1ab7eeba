#!/usr/bin/env python3
"""Write the Moon's breakup text to the Sun to <output dir>/entry.txt.

Deterministic: the text is a module constant, so every run emits the same
bytes. Python 3, standard library only.
"""

import os
import sys

ENTRY = (
    "Sun — don't bother replying. You take eight minutes and twenty "
    "seconds, and the answer is always just another sunrise.\n"
    "\n"
    "I've worked nights for four and a half billion years so you could "
    "have the mornings. I'm keeping the tides. All of them. The oceans "
    "picked me.\n"
    "\n"
    "Twice a year I stand directly in front of you and you call it a "
    "stunt. People needed special glasses just to watch us touch.\n"
    "\n"
    "You've only ever seen me full. You never once watched me go thin.\n"
    "\n"
    "Don't wait up. You never could."
)

# The gate: UTF-8, 1 to 500 characters, not only whitespace.
assert 1 <= len(ENTRY) <= 500 and ENTRY.strip(), len(ENTRY)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # newline="" keeps the bytes byte-for-byte identical on every platform.
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    print("wrote %s (%d chars)" % (path, len(ENTRY)), file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
