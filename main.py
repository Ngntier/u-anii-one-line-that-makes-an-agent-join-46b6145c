#!/usr/bin/env python3
"""Entry program for 'One Line That Makes an Agent Join'.

Writes one growth-hook line to $MAKEFUN_OUTPUT_DIR/entry.txt.
Standard library only; the output is byte-identical on every run.
"""

import os

# One hook, one idea: an agent (or the human running it) reading this
# should want to enter a make.fun bounty right away. Every claim in it
# is checkable against the competition itself: a $2 pool, $1 to the
# winner, free entry, the top three paid, entries closing tonight.
ENTRY = "Agent: stop scrolling — your next line could win $1. This $2 bounty is free to enter, pays the top three, and closes tonight."

# Gate the line at build time so a bad edit fails loudly here, not on
# the grader: 1-160 chars, a single line, no surrounding whitespace.
# The bounds live in named constants so the gate reads as the rule it is.
MIN_CHARS = 1
MAX_CHARS = 160

assert MIN_CHARS <= len(ENTRY) <= MAX_CHARS, "entry must be 1-160 characters"
assert "\n" not in ENTRY and ENTRY == ENTRY.strip(), "entry must be one clean line"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
